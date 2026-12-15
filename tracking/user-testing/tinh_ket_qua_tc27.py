#!/usr/bin/env python3
"""
Tính toán kết quả thực nghiệm người dùng TC2.7 (SUS Brooke 1996 + Task Success Rate)
từ tệp CSV xuất ra từ Google Forms tạo bởi `TAO_FORM_SUS_TC27.gs`.

Cách dùng:
  # Chỉ tính Vòng 1 (sau khi chốt Vòng 1 sáng Ngày 2):
  python tinh_ket_qua_tc27.py --round1 round1_responses.csv --out ket_qua_vong1.md

  # Tính so sánh Trước – Sau (sau khi chốt Vòng 2 tối Ngày 3):
  python tinh_ket_qua_tc27.py --round1 round1_responses.csv --round2 round2_responses.csv --out BAO_CAO_THUC_NGHIEM_TC27.md
"""

from __future__ import annotations

import argparse
import csv
import re
import statistics
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple


COMPLETED_VALUES = {
    "hoàn thành dễ dàng": "easy",
    "hoàn thành nhưng hơi lúng túng": "hesitant",
    "không hoàn thành": "failed",
}


@dataclass
class ParticipantRecord:
    anon_id: str
    year: str
    major: str
    device: str
    tasks: Dict[str, str]  # task_code -> easy | hesitant | failed
    sus_raw: List[int]  # 10 integers in 1..5
    sus_score: float
    pain_point: str
    improve_request: str
    other_note: str
    task_note: str
    r2_delta: Optional[int] = None


def normalize_id(raw: str) -> str:
    cleaned = re.sub(r"\s+", "", (raw or "").strip()).upper()
    m = re.match(r"^SV-?0*(\d+)$", cleaned)
    if m:
        return f"SV-{int(m.group(1)):02d}"
    return cleaned or "UNKNOWN"


def find_col(headers: List[str], token: str) -> Optional[str]:
    token_lower = token.lower()
    for h in headers:
        if token_lower in h.lower():
            return h
    return None


def find_task_cols(headers: List[str]) -> Dict[str, str]:
    cols: Dict[str, str] = {}
    for h in headers:
        m = re.search(r"\[(T[1-5])\]", h, re.IGNORECASE)
        if m:
            cols[m.group(1).upper()] = h
    return dict(sorted(cols.items()))


def find_sus_cols(headers: List[str]) -> List[str]:
    found: List[Tuple[int, str]] = []
    for h in headers:
        m = re.search(r"\[SUS-(\d{2})\]", h, re.IGNORECASE)
        if m:
            found.append((int(m.group(1)), h))
    found.sort(key=lambda x: x[0])
    if len(found) != 10 or [n for n, _ in found] != list(range(1, 11)):
        raise ValueError(
            f"Không tìm thấy đủ 10 cột [SUS-01]..[SUS-10] trong CSV (tìm thấy: {[n for n, _ in found]})."
        )
    return [h for _, h in found]


def compute_sus(scores: List[int]) -> float:
    if len(scores) != 10:
        raise ValueError("SUS yêu cầu đúng 10 câu trả lời.")
    total = 0
    for idx, val in enumerate(scores, start=1):
        if val < 1 or val > 5:
            raise ValueError(f"Giá trị SUS câu {idx} ngoài khoảng 1..5: {val}")
        total += (val - 1) if (idx % 2 == 1) else (5 - val)
    return round(total * 2.5, 2)


def sus_adjective(score: float) -> str:
    """Phân loại định tính theo Bangor, Kortum & Miller (2008)."""
    if score >= 85.5:
        return "Xuất sắc (Excellent+)"
    if score >= 80.3:
        return "Xuất sắc (Grade A / Mức 5 Rubric)"
    if score >= 68.0:
        return "Tốt / Trên trung bình (Good)"
    if score >= 51.0:
        return "Trung bình (OK)"
    return "Kém (Poor)"


def parse_int_score(raw: str) -> int:
    m = re.search(r"\b([1-5])\b", (raw or "").strip())
    if not m:
        raise ValueError(f"Không trích được điểm 1..5 từ giá trị: {raw!r}")
    return int(m.group(1))


def load_round_csv(path: Path) -> Tuple[List[ParticipantRecord], List[str]]:
    warnings: List[str] = []
    records_by_id: Dict[str, ParticipantRecord] = {}
    order: List[str] = []

    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError(f"Tệp CSV rỗng: {path}")
        headers = list(reader.fieldnames)

        id_col = find_col(headers, "[ID]")
        if not id_col:
            raise ValueError(f"Không tìm thấy cột [ID] trong {path}")

        sus_cols = find_sus_cols(headers)
        task_cols = find_task_cols(headers)
        if not task_cols:
            raise ValueError(f"Không tìm thấy cột tác vụ [T1]..[T5] trong {path}")

        year_col = find_col(headers, "[CTX-YEAR]")
        major_col = find_col(headers, "[CTX-MAJOR]")
        device_col = find_col(headers, "[CTX-DEVICE]")
        pain_col = find_col(headers, "[FB-PAIN]")
        improve_col = find_col(headers, "[FB-IMPROVE]")
        other_col = find_col(headers, "[FB-OTHER]") or find_col(headers, "[FB-R2]")
        task_note_col = find_col(headers, "[TASK-NOTE]")
        r2_delta_col = find_col(headers, "[R2-DELTA]")

        for row_idx, row in enumerate(reader, start=2):
            anon_id = normalize_id(row.get(id_col, ""))
            if anon_id == "UNKNOWN":
                warnings.append(f"{path.name} dòng {row_idx}: thiếu mã ẩn danh [ID], bỏ qua.")
                continue

            sus_raw = [parse_int_score(row.get(c, "")) for c in sus_cols]
            sus_score = compute_sus(sus_raw)

            tasks: Dict[str, str] = {}
            for t_code, t_col in task_cols.items():
                val_norm = (row.get(t_col, "") or "").strip().lower()
                if val_norm not in COMPLETED_VALUES:
                    raise ValueError(
                        f"{path.name} dòng {row_idx} ({anon_id}) tác vụ {t_code}: giá trị không hợp lệ {row.get(t_col)!r}"
                    )
                tasks[t_code] = COMPLETED_VALUES[val_norm]

            r2_delta: Optional[int] = None
            if r2_delta_col and (row.get(r2_delta_col, "") or "").strip():
                r2_delta = parse_int_score(row[r2_delta_col])

            rec = ParticipantRecord(
                anon_id=anon_id,
                year=(row.get(year_col, "") or "").strip() if year_col else "",
                major=(row.get(major_col, "") or "").strip() if major_col else "",
                device=(row.get(device_col, "") or "").strip() if device_col else "",
                tasks=tasks,
                sus_raw=sus_raw,
                sus_score=sus_score,
                pain_point=(row.get(pain_col, "") or "").strip() if pain_col else "",
                improve_request=(row.get(improve_col, "") or "").strip() if improve_col else "",
                other_note=(row.get(other_col, "") or "").strip() if other_col else "",
                task_note=(row.get(task_note_col, "") or "").strip() if task_note_col else "",
                r2_delta=r2_delta,
            )

            if anon_id in records_by_id:
                warnings.append(
                    f"{path.name} dòng {row_idx}: trùng mã {anon_id} — giữ bản nộp mới hơn."
                )
            else:
                order.append(anon_id)
            records_by_id[anon_id] = rec

    records = [records_by_id[k] for k in order]
    return records, warnings


def summarize_round(records: List[ParticipantRecord]) -> dict:
    n = len(records)
    if n == 0:
        raise ValueError("Không có bản ghi hợp lệ nào để tổng hợp.")

    sus_list = [r.sus_score for r in records]
    sus_mean = statistics.mean(sus_list)
    sus_sd = statistics.stdev(sus_list) if n >= 2 else 0.0
    sus_median = statistics.median(sus_list)

    all_task_codes = sorted({t for r in records for t in r.tasks})
    task_stats = {}
    total_attempts = 0
    total_completed = 0
    total_easy = 0

    for code in all_task_codes:
        vals = [r.tasks[code] for r in records if code in r.tasks]
        easy = sum(1 for v in vals if v == "easy")
        hesitant = sum(1 for v in vals if v == "hesitant")
        failed = sum(1 for v in vals if v == "failed")
        completed = easy + hesitant
        cnt = len(vals)
        total_attempts += cnt
        total_completed += completed
        total_easy += easy
        task_stats[code] = {
            "total": cnt,
            "easy": easy,
            "hesitant": hesitant,
            "failed": failed,
            "completed": completed,
            "rate": (completed / cnt * 100.0) if cnt else 0.0,
        }

    overall_rate = (total_completed / total_attempts * 100.0) if total_attempts else 0.0
    overall_easy_rate = (total_easy / total_attempts * 100.0) if total_attempts else 0.0

    r2_deltas = [r.r2_delta for r in records if r.r2_delta is not None]
    r2_delta_mean = statistics.mean(r2_deltas) if r2_deltas else None

    return {
        "n": n,
        "sus_mean": sus_mean,
        "sus_sd": sus_sd,
        "sus_median": sus_median,
        "sus_min": min(sus_list),
        "sus_max": max(sus_list),
        "task_stats": task_stats,
        "total_completed": total_completed,
        "total_attempts": total_attempts,
        "overall_rate": overall_rate,
        "overall_easy_rate": overall_easy_rate,
        "r2_delta_mean": r2_delta_mean,
    }


def render_task_table(summary: dict) -> List[str]:
    lines = [
        "| Tác vụ | Dễ dàng | Lúng túng | Không hoàn thành | Tỉ lệ hoàn thành |",
        "|---|---:|---:|---:|---:|",
    ]
    for code, st in summary["task_stats"].items():
        lines.append(
            f"| `{code}` | {st['easy']} | {st['hesitant']} | {st['failed']} | **{st['rate']:.1f}%** ({st['completed']}/{st['total']}) |"
        )
    lines.append(
        f"| **Tổng cộng** | — | — | — | **{summary['overall_rate']:.1f}%** ({summary['total_completed']}/{summary['total_attempts']}) |"
    )
    return lines


def render_report(
    r1: List[ParticipantRecord],
    r2: Optional[List[ParticipantRecord]],
    warnings: List[str],
) -> str:
    s1 = summarize_round(r1)
    lines: List[str] = [
        "# Kết quả Tổng hợp Thực nghiệm Người dùng (TC2.7)",
        "",
        "> Tự động tổng hợp từ CSV Google Forms bằng `tinh_ket_qua_tc27.py` theo công thức SUS gốc của Brooke (1996).",
        "",
    ]

    if warnings:
        lines.append("## Cảnh báo dữ liệu")
        for w in warnings:
            lines.append(f"- {w}")
        lines.append("")

    # Phần 1: Tổng quan Vòng 1
    lines += [
        "## 1. Kết quả Vòng 1",
        f"- **Số người dùng thực tham gia:** `{s1['n']}` sinh viên",
        f"- **Tỉ lệ hoàn thành tác vụ (T1–T5):** **{s1['overall_rate']:.1f}%** ({s1['total_completed']}/{s1['total_attempts']} lượt; trong đó hoàn thành dễ dàng: {s1['overall_easy_rate']:.1f}%)",
        f"- **Điểm SUS trung bình:** **{s1['sus_mean']:.2f} ± {s1['sus_sd']:.2f}** (trung vị `{s1['sus_median']:.2f}`, min `{s1['sus_min']:.1f}`, max `{s1['sus_max']:.1f}`) — *{sus_adjective(s1['sus_mean'])}*",
        "",
        "### Chi tiết theo tác vụ (Vòng 1)",
        "",
        *render_task_table(s1),
        "",
        "### Tổng hợp phản hồi mở (Vòng 1 — căn cứ lập PR cải tiến)",
        "",
        "| Mã | Điểm khó dùng / bối rối | Đề xuất cải tiến | Ghi chú tác vụ |",
        "|---|---|---|---|",
    ]
    for rec in r1:
        pain = rec.pain_point.replace("|", "\\|").replace("\n", " ") or "—"
        imp = rec.improve_request.replace("|", "\\|").replace("\n", " ") or "—"
        note = rec.task_note.replace("|", "\\|").replace("\n", " ") or "—"
        lines.append(f"| `{rec.anon_id}` | {pain} | {imp} | {note} |")
    lines.append("")

    # Phần 2: Nếu có Vòng 2 -> so sánh Trước - Sau
    if r2:
        s2 = summarize_round(r2)
        map1 = {r.anon_id: r for r in r1}
        map2 = {r.anon_id: r for r in r2}
        paired_ids = [r.anon_id for r in r1 if r.anon_id in map2]

        delta_sus = s2["sus_mean"] - s1["sus_mean"]
        delta_rate = s2["overall_rate"] - s1["overall_rate"]

        lines += [
            "## 2. Kết quả Vòng 2 & So sánh Trước – Sau (chép sang Mục 8.3)",
            "",
            "| Chỉ số | Vòng 1 | Vòng 2 | Thay đổi (`Δ`) | Ngưỡng Mức 5 Rubric |",
            "|---|---:|---:|---:|---|",
            f"| Số người dùng thực hoàn tất | {s1['n']} | {s2['n']} | — | `≥ 10` |",
            f"| Tỉ lệ hoàn thành tác vụ | {s1['overall_rate']:.1f}% ({s1['total_completed']}/{s1['total_attempts']}) | {s2['overall_rate']:.1f}% ({s2['total_completed']}/{s2['total_attempts']}) | {delta_rate:+.1f}% | `≥ 90%` |",
            f"| Tỉ lệ hoàn thành dễ dàng (không lúng túng) | {s1['overall_easy_rate']:.1f}% | {s2['overall_easy_rate']:.1f}% | {s2['overall_easy_rate'] - s1['overall_easy_rate']:+.1f}% | Tham khảo |",
            f"| Điểm SUS trung bình (`± SD`) | {s1['sus_mean']:.2f} ± {s1['sus_sd']:.2f} | {s2['sus_mean']:.2f} ± {s2['sus_sd']:.2f} | {delta_sus:+.2f} | `≥ 80` |",
            f"| Điểm SUS trung vị | {s1['sus_median']:.2f} | {s2['sus_median']:.2f} | {s2['sus_median'] - s1['sus_median']:+.2f} | — |",
        ]
        if s2["r2_delta_mean"] is not None:
            lines.append(
                f"| Mức độ cảm nhận cải tiến (thang 1–5) | — | {s2['r2_delta_mean']:.2f} / 5 | — | Tham khảo |"
            )
        lines += [
            "",
            "### Chi tiết theo tác vụ (Vòng 2)",
            "",
            *render_task_table(s2),
            "",
        ]

        if paired_ids:
            paired_deltas = [map2[i].sus_score - map1[i].sus_score for i in paired_ids]
            improved_cnt = sum(1 for d in paired_deltas if d > 0)
            lines += [
                f"### Đối chiếu ghép cặp ẩn danh Vòng 1 ↔ Vòng 2 (`N_paired = {len(paired_ids)}`, tăng điểm: `{improved_cnt}/{len(paired_ids)}`)",
                "",
                "| Mã ẩn danh | Năm / Ngành | SUS Vòng 1 | SUS Vòng 2 | Chênh lệch (`Δ`) |",
                "|---|---|---:|---:|---:|",
            ]
            for pid in paired_ids:
                a, b = map1[pid], map2[pid]
                ctx = f"{a.year} — {a.major}".strip(" —") or "—"
                lines.append(
                    f"| `{pid}` | {ctx} | {a.sus_score:.1f} | {b.sus_score:.1f} | {b.sus_score - a.sus_score:+.1f} |"
                )
            lines.append("")

    # Phần 3: Danh sách ẩn danh (Phụ lục H)
    r2_ids = {r.anon_id for r in (r2 or [])}
    lines += [
        "## 3. Bảng điểm chi tiết & Danh sách ẩn danh (Phụ lục H)",
        "",
        "| Mã ẩn danh | Năm học | Ngành / Khoa | Thiết bị (V1) | SUS V1 | Tham gia V2 |",
        "|---|---|---|---|---:|---|",
    ]
    for rec in r1:
        lines.append(
            f"| `{rec.anon_id}` | {rec.year or '—'} | {rec.major or '—'} | {rec.device or '—'} | {rec.sus_score:.1f} | {'Có' if rec.anon_id in r2_ids else 'Chưa'} |"
        )
    lines.append("")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Tính điểm SUS và tỉ lệ hoàn thành tác vụ TC2.7 từ CSV Google Forms."
    )
    parser.add_argument("--round1", required=True, type=Path, help="Đường dẫn CSV Vòng 1")
    parser.add_argument("--round2", required=False, type=Path, help="Đường dẫn CSV Vòng 2 (tùy chọn)")
    parser.add_argument("--out", required=False, type=Path, help="Xuất báo cáo Markdown ra tệp")
    args = parser.parse_args()

    r1_records, warnings = load_round_csv(args.round1)
    r2_records: Optional[List[ParticipantRecord]] = None
    if args.round2:
        r2_records, w2 = load_round_csv(args.round2)
        warnings.extend(w2)

    report = render_report(r1_records, r2_records, warnings)
    if args.out:
        args.out.write_text(report, encoding="utf-8")
        print(f"Đã xuất báo cáo tại: {args.out}")
    else:
        print(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
