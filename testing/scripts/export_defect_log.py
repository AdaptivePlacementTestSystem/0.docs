#!/usr/bin/env python3
"""Export GitHub Defect Issues (AdaptivePlacementTestSystem/0.docs) to DEFECT_LOG.md (Bảng 6.2).

Usage:
    # Fetch live issues using GitHub CLI (requires `gh auth login`)
    python testing/scripts/export_defect_log.py --repo AdaptivePlacementTestSystem/0.docs

    # Offline mode from exported JSON (for local verification/CI)
    python testing/scripts/export_defect_log.py --input sample_issues.json --output testing/DEFECT_LOG.md
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

import yaml

SECTION_RE = re.compile(r"^###\s+(.+?)\s*$", re.MULTILINE)
BULLET_FIELD_RE = re.compile(r"^\s*-\s*\*\*(.+?):\*\*\s*(.+?)\s*$", re.MULTILINE)

# --- Round-2 comment extraction helpers (keeps Round-1 bullets as primary source) ---
REPO_NAMES = r"(backend|frontend|0\.docs|shared-types)"
PR_REF_RE = re.compile(
    r"(?<![A-Za-z0-9_])" + REPO_NAMES + r"(?:\s+PR\s*|\s*#\s*|/pull/)#?(\d+)",
    re.IGNORECASE,
)
REPO_COMMIT_RE = re.compile(
    r"(?<![A-Za-z0-9_])" + REPO_NAMES + r"@([0-9a-f]{7,40})\b",
    re.IGNORECASE,
)
COMMIT_TOKEN_RE = re.compile(r"`([0-9a-f]{7,40})`")
TC_ID_RE = re.compile(r"`((?:ADM|STU|TCH|AUTH)_\d{3})`")
TEST_FILE_RE = re.compile(
    r"`([^`\n]+?\.(?:spec|test)\.(?:tsx|ts|jsx|js))(?![A-Za-z0-9_])`"
    r"|(?<![A-Za-z0-9_./-])([A-Za-z0-9_./-]+\.(?:spec|test)\.(?:tsx|ts|jsx|js))(?![A-Za-z0-9_])"
)
ACTIONS_RUN_RE = re.compile(
    r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/actions/runs/\d+"
)
TESTER_BULLET_RE = re.compile(r"\*\*Người kiểm thử:\*\*\s*([^\n]+)")
DATE_RE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")
VERIFIER_NAME_MAP = {
    "Hphuong01675": "Phương",
    "dangpham258": "Đăng",
}


def parse_form_sections(body: str) -> dict[str, str]:
    """Parse GitHub Issue Form markdown (`### Label\\n\\nValue`) into a dict."""
    if not body:
        return {}
    matches = list(SECTION_RE.finditer(body))
    sections: dict[str, str] = {}
    for idx, m in enumerate(matches):
        key = m.group(1).strip()
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(body)
        val = body[start:end].strip()
        if val == "_No response_":
            val = ""
        sections[key] = val
    return sections


def _normalize_comment_text(body: str) -> str:
    """Repair control characters from escaped-markdown comments (e.g. \\f -> f, \\t -> t)."""
    text = (body or "").replace("\r\n", "\n").replace("\r", "\n")
    replacements = {
        "\x0c": "f",
        "\t": "t",
        "\x08": "b",
        "\x0b": "v",
        "\x07": "a",
    }
    for ch, repl in replacements.items():
        text = text.replace(ch, repl)
    text = re.sub(r"\\\^(G|H|L|I|K)", lambda m: {"G": "a", "H": "b", "L": "f", "I": "t", "K": "v"}[m.group(1)], text)
    text = "".join(ch for ch in text if ch == "\n" or ord(ch) >= 32)
    return text


def _is_valid_commit(token: str) -> bool:
    # Exclude 8-digit date-like hex tokens (e.g. 20261226)
    return bool(re.fullmatch(r"[0-9a-f]{7,40}", token)) and not re.fullmatch(r"20\d{6}", token)


def _comment_heading(text: str) -> str:
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("#"):
            return stripped.lstrip("#").strip()
        return ""
    return ""


def _is_verification_comment(text: str) -> bool:
    heading = _comment_heading(text).lower()
    if any(k in heading for k in ("verification", "re-test", "retest")):
        return True
    low = text.lower()
    if (
        "người kiểm thử" in low
        or "**tc kiểm chứng:**" in low
        or "**test case:**" in low
        or low.startswith("đã xác minh bản vá")
    ):
        return True
    return False


def _is_resolution_comment(text: str) -> bool:
    heading = _comment_heading(text).lower()
    if "resolution" in heading or "resolution & regression" in text.lower():
        return True
    if _is_verification_comment(text):
        return False
    low = text.lower()
    return (
        "github.com/adaptiveplacementtestsystem/" in low
        and "/pull/" in low
    ) or bool(re.search(r"\bPR\s+(?:BE|FE)\b", text))


def _extract_commits_from_segment(segment: str) -> list[str]:
    commits: list[str] = []
    for m in REPO_COMMIT_RE.finditer(segment):
        sha = m.group(2).lower()
        if _is_valid_commit(sha) and sha not in commits:
            commits.append(sha)
    if commits:
        return commits
    for m in COMMIT_TOKEN_RE.finditer(segment):
        sha = m.group(1).lower()
        if _is_valid_commit(sha) and sha not in commits:
            commits.append(sha)
    return commits


def _relevant_comment_lines(text: str) -> list[str]:
    """Drop lines describing AI-usage-log/tracking-only commits (not fix commits)."""
    ignored_markers = ("nhật ký ai", "ai_usage_log", "**tracking:**", "tracking:")
    return [
        line
        for line in text.splitlines()
        if not any(marker in line.lower() for marker in ignored_markers)
    ]


def _extract_tc_ids(text: str) -> list[str]:
    """Extract TC IDs from verification lines (TC kiểm chứng / Test case / Trạng thái), avoiding stray mentions."""
    lines = _relevant_comment_lines(text)

    def mask_brackets(line: str) -> str:
        # Ignore IDs used as batch names in square brackets, e.g. `[R2-TEST-RT] ADM_018 AI Auto Topic`
        return re.sub(r"\[[^\]]*\]", " ", line)

    def collect(source_lines: list[str]) -> list[str]:
        ids: list[str] = []
        for line in source_lines:
            for tc in TC_ID_RE.findall(mask_brackets(line)):
                if tc not in ids:
                    ids.append(tc)
        return ids

    primary = [
        line
        for line in lines
        if line.strip().startswith("- **")
        and any(k in line.lower() for k in ("tc kiểm chứng", "test case", "trạng thái"))
    ]
    found = collect(primary)
    if found:
        return found
    secondary = [line for line in lines if any(k in line.lower() for k in ("pass", "đạt"))]
    found = collect(secondary)
    if found:
        return found
    return collect(lines)


def _collect_pr_refs(text: str, pr_order: list[tuple[str, int]], pr_commits: dict[tuple[str, int], list[str]]) -> None:
    lines = _relevant_comment_lines(text)
    for line in lines:
        matches = list(PR_REF_RE.finditer(line))
        for idx, m in enumerate(matches):
            repo = m.group(1).lower()
            num = int(m.group(2))
            key = (repo, num)
            if key not in pr_order:
                pr_order.append(key)
            segment_end = matches[idx + 1].start() if idx + 1 < len(matches) else len(line)
            segment = line[m.end():segment_end]
            commits_for_pr = pr_commits.setdefault(key, [])
            for sha in _extract_commits_from_segment(segment)[:1]:
                if sha not in commits_for_pr:
                    commits_for_pr.append(sha)


def parse_resolution_from_comments(comments: list[dict[str, Any]]) -> dict[str, str]:
    """Extract resolution/regression/verification fields from issue comments.

    Round-1 issues (#21..#29) use the structured `### Resolution & Regression` bullets
    (Fix PR / Commit, Root Cause, Regression Test Ref, Verified By & Date, CI Run Link).
    Round-2 issues (#59..#85) use varied comment formats; for those, the missing fields
    are derived from PR URLs/refs, commit SHAs, test file refs, TC IDs and the latest
    Verification/Re-test comment. Explicit Round-1 bullets always keep priority.
    """
    result = {
        "Fix PR / Commit": "",
        "Root Cause": "",
        "Regression Test Ref": "",
        "Verified By & Date": "",
        "CI Run Link": "",
    }

    # 1) Backward-compatible parsing of explicit `Resolution & Regression` bullets
    for comment in comments or []:
        body = _normalize_comment_text(comment.get("body", "") or "")
        if "Resolution & Regression" not in body:
            continue
        for m in BULLET_FIELD_RE.finditer(body):
            k = m.group(1).strip()
            v = m.group(2).strip()
            if k in result:
                result[k] = v

    normalized: list[tuple[dict[str, Any], str]] = [
        (comment, _normalize_comment_text(comment.get("body", "") or ""))
        for comment in (comments or [])
    ]
    resolution_texts = [text for _, text in normalized if _is_resolution_comment(text)]
    verification_entries = [(c, text) for c, text in normalized if _is_verification_comment(text)]

    # 2) Fix PR / Commit from PR URLs/refs + commit SHAs in resolution/verification comments
    if not result["Fix PR / Commit"]:
        pr_order: list[tuple[str, int]] = []
        pr_commits: dict[tuple[str, int], list[str]] = {}
        repo_only_commits: dict[str, list[str]] = {}

        for text in resolution_texts:
            _collect_pr_refs(text, pr_order, pr_commits)
        for _, text in verification_entries:
            _collect_pr_refs(text, pr_order, pr_commits)

        # repo@sha references not tied to a PR number (e.g. `backend@e3a29ee`)
        for _, text in verification_entries + [(None, t) for t in resolution_texts]:
            for line in _relevant_comment_lines(text):
                for m in REPO_COMMIT_RE.finditer(line):
                    repo = m.group(1).lower()
                    sha = m.group(2).lower()
                    if _is_valid_commit(sha) and sha not in repo_only_commits.setdefault(repo, []):
                        repo_only_commits[repo].append(sha)

        segments: list[str] = []
        for repo, num in pr_order:
            commits = pr_commits.get((repo, num), [])[:2]
            seg = f"`{repo}` PR #{num}"
            if commits:
                seg += " (" + ", ".join(f"`{c}`" for c in commits) + ")"
            segments.append(seg)
        used_commits = {c for commits in pr_commits.values() for c in commits}
        for repo, commits in repo_only_commits.items():
            extra = [c for c in commits if c not in used_commits]
            if extra:
                segments.append(f"`{repo}` commit " + ", ".join(f"`{c}`" for c in extra[:2]))

        if not segments:
            # Fallback: commit SHAs mentioned in resolution + verification comments
            fallback_commits: list[str] = []
            for text in resolution_texts + [t for _, t in verification_entries]:
                for line in _relevant_comment_lines(text):
                    for m in COMMIT_TOKEN_RE.finditer(line):
                        sha = m.group(1).lower()
                        if _is_valid_commit(sha) and sha not in fallback_commits:
                            fallback_commits.append(sha)
            if fallback_commits:
                segments.append("commit " + ", ".join(f"`{c}`" for c in fallback_commits[:3]))

        result["Fix PR / Commit"] = " + ".join(segments)

    # 3) Regression Test Ref from explicit bullet or TC IDs + unit test file refs
    if not result["Regression Test Ref"]:
        unit_files: list[str] = []
        for text in resolution_texts + [t for _, t in verification_entries]:
            for line in _relevant_comment_lines(text):
                for m in TEST_FILE_RE.finditer(line):
                    path = (m.group(1) or m.group(2) or "").strip()
                    if path and path not in unit_files:
                        unit_files.append(path)

        tc_ids: list[str] = []
        for _, text in verification_entries:
            for tc in _extract_tc_ids(text):
                if tc not in tc_ids:
                    tc_ids.append(tc)

        parts: list[str] = []
        if unit_files:
            parts.append(" & ".join(f"`{f}`" for f in unit_files))
        if tc_ids:
            parts.append(", ".join(f"`{tc}`" for tc in tc_ids))
        result["Regression Test Ref"] = " + ".join(parts)

    # 4) Verified By & Date from explicit bullet or latest Verification/Re-test comment
    if not result["Verified By & Date"] and verification_entries:
        comment, text = verification_entries[-1]
        author = ((comment.get("author") or {}).get("login") or "").strip()
        tester_match = TESTER_BULLET_RE.search(text)
        tester_name = tester_match.group(1).strip() if tester_match else ""
        if not tester_name:
            tester_name = VERIFIER_NAME_MAP.get(author, author)
        date_match = DATE_RE.search(text)
        verified_date = date_match.group(1) if date_match else str(comment.get("createdAt", ""))[:10]
        if tester_name and verified_date:
            result["Verified By & Date"] = f"{tester_name} — {verified_date}"

    # 5) CI Run Link from explicit bullet or GitHub Actions run URLs in comments
    if not result["CI Run Link"]:
        runs: list[str] = []
        for _, text in normalized:
            for url in ACTIONS_RUN_RE.findall(text):
                if url not in runs:
                    runs.append(url)
        result["CI Run Link"] = ", ".join(runs)

    return result


def extract_label_value(labels: list[dict[str, Any]], prefix: str, default: str = "") -> str:
    for lbl in labels or []:
        name = lbl.get("name", "") if isinstance(lbl, dict) else str(lbl)
        if name.startswith(prefix):
            return name.removeprefix(prefix)
    return default


def normalize_status(issue: dict[str, Any]) -> str:
    lbl_status = extract_label_value(issue.get("labels", []), "status:")
    mapping = {
        "open": "Open",
        "in-progress": "In Progress",
        "fixed": "Fixed",
        "verified": "Verified",
    }
    if lbl_status in mapping:
        return mapping[lbl_status]
    return "Verified" if str(issue.get("state", "")).upper() == "CLOSED" else "Open"


def fetch_issues_via_gh(repo: str, label: str) -> list[dict[str, Any]]:
    cmd = [
        "gh",
        "issue",
        "list",
        "--repo",
        repo,
        "--label",
        label,
        "--state",
        "all",
        "--limit",
        "500",
        "--json",
        "number,title,state,author,assignees,labels,createdAt,closedAt,url,body,comments",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if proc.returncode != 0:
        raise RuntimeError(f"gh issue list failed: {proc.stderr.strip()}")
    return json.loads(proc.stdout or "[]")


def md_escape(text: str) -> str:
    return (text or "").replace("|", "\\|").replace("\r", "").replace("\n", " ").strip()


DEFAULT_HISTORICAL_DEFECTS: list[dict[str, Any]] = [
    {
        "id": "DEF-001",
        "date": "2026-12-12",
        "module": "FE",
        "summary": "Màn hình Ngân hàng câu hỏi (/admin/item-bank) không tải được danh sách câu hỏi dù ngân hàng có sẵn 591 câu Đã vào ngân hàng.",
        "commit": "`frontend` PR `#14` (`72f16ca`, `src/features/admin-item-batches/admin-item-bank.tsx`)",
        "note": "`frontend/tests/unit/admin-item-bank.test.tsx` :: hiển thị dữ liệu và lọc tìm kiếm; Phương — 2026-12-12 (Verified trên Staging `BE@44bd3d3`/`FE@855b4e8`: `/admin/item-bank` hiển thị `Tổng cộng: 611 câu hỏi`, 20 dòng/trang)",
    },
    {
        "id": "DEF-002",
        "date": "2026-12-12",
        "module": "BE",
        "summary": "Màn hình Nhập Excel lô câu hỏi (/admin/item-batches/import) thiếu nút tải file mẫu rõ ràng và file mẫu chỉ có dòng tiêu đề, không có dòng ví dụ hướng dẫn giá trị hợp lệ.",
        "commit": "`backend` PR `#16` (`7f01922`, `parse-question-spreadsheet.use-case.ts`) + `frontend` PR `#14` (`72f16ca`, `import-batch.tsx`)",
        "note": "`backend/src/modules/item-generation/application/question-import.spec.ts` :: tạo mẫu Excel đúng tiêu đề và chứa 2 dòng ví dụ hợp lệ; Phương — 2026-12-12 (Verified trên Staging `BE@44bd3d3`/`FE@855b4e8`: nút `Tải mẫu Excel (.xlsx)`, file mẫu có 2 dòng ví dụ VOCABULARY A2, GRAMMAR B1)",
    },
    {
        "id": "DEF-003",
        "date": "2026-12-12",
        "module": "BE",
        "summary": "Không tạo được lô câu hỏi bằng AI dù môi trường đã cấu hình `GEMINI_API_KEY` và `GEMINI_MODEL` (lỗi 503 'Chưa cấu hình dịch vụ AI cho tạo câu hỏi').",
        "commit": "`backend` PR `#16` (`7f01922`, `openai-compatible-url.ts`, `create-ai-batch.use-case.ts`, `process-ai-batch.use-case.ts`, `deploy/docker-compose.yml`)",
        "note": "`backend/src/modules/item-generation/application/create-ai-batch.use-case.spec.ts` :: falls back to Gemini OpenAI-compatible gateway when only GEMINI_API_KEY is configured (BUG-09); Phương — 2026-12-12 (Verified trên Staging `BE@44bd3d3`/`FE@855b4e8`: tạo lô AI thành công, không lỗi `503`, lô chuyển `Chờ giao việc` sau ~39 s)",
    },
]


def load_historical_defects(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return list(DEFAULT_HISTORICAL_DEFECTS)
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data if isinstance(data, list) else list(DEFAULT_HISTORICAL_DEFECTS)


def render_markdown(
    repo: str,
    issues: list[dict[str, Any]],
    historical: list[dict[str, Any]],
) -> str:
    sorted_issues = sorted(issues, key=lambda x: int(x.get("number", 0)))

    total = len(sorted_issues)
    status_counts = {"Open": 0, "In Progress": 0, "Fixed": 0, "Verified": 0}
    open_critical_blocker = 0

    parsed_rows: list[dict[str, Any]] = []
    for iss in sorted_issues:
        sections = parse_form_sections(iss.get("body", ""))
        resolution = parse_resolution_from_comments(iss.get("comments", []))
        status = normalize_status(iss)
        status_counts[status] = status_counts.get(status, 0) + 1

        severity = (
            sections.get("Severity")
            or extract_label_value(iss.get("labels", []), "severity:", "Major").capitalize()
        )
        priority = (
            sections.get("Priority")
            or extract_label_value(iss.get("labels", []), "priority:", "Medium").capitalize()
        )
        module = extract_label_value(iss.get("labels", []), "module:", "N/A").upper()

        if status in {"Open", "In Progress"} and severity.lower() in {"blocker", "critical"}:
            open_critical_blocker += 1

        author = (iss.get("author") or {}).get("login", "")
        assignees = ", ".join(a.get("login", "") for a in (iss.get("assignees") or [])) or "Chưa gán"
        created_date = str(iss.get("createdAt", ""))[:10]

        parsed_rows.append(
            {
                "number": iss.get("number"),
                "defect_id": f"DEF-{int(iss.get('number', 0)):03d}",
                "title": iss.get("title", ""),
                "url": iss.get("url", ""),
                "testcase_id": sections.get("TestCase ID", "N/A"),
                "summary": sections.get("Summary") or iss.get("title", ""),
                "endpoint": sections.get("URL / Endpoint", "N/A"),
                "platform": sections.get("Platform", "N/A"),
                "os": sections.get("Operating System", "N/A"),
                "browser": sections.get("Browser", "N/A"),
                "severity": severity,
                "priority": priority,
                "module": module,
                "reporter": author,
                "assigned_to": assignees,
                "submit_date": created_date,
                "status": status,
                "description": sections.get("Description", ""),
                "steps": sections.get("Steps to Reproduce", ""),
                "expected": sections.get("Expected Result", ""),
                "actual": sections.get("Actual Result", ""),
                "screenshot": sections.get("Screenshot / Log", "N/A") or "N/A",
                "notes": sections.get("Notes", "N/A") or "N/A",
                "resolution": resolution,
            }
        )

    lines: list[str] = [
        "# Danh sách Defect & Báo cáo lỗi chi tiết (Rubric TC2.5 — Bảng 6.2)",
        "",
        f"- **Nguồn Bug Tracker:** GitHub Issues `{repo}` (label `type:defect`)",
        f"- **Thời điểm tổng hợp:** {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        "",
        "## 1. Tổng hợp trạng thái Defect",
        "",
        "| Tổng số Defect | Open | In Progress | Fixed (chờ verify) | Verified (đã đóng) | Blocker / Critical còn mở |",
        "|---:|---:|---:|---:|---:|---:|",
        f"| **{total}** | {status_counts['Open']} | {status_counts['In Progress']} | {status_counts['Fixed']} | {status_counts['Verified']} | **{open_critical_blocker}** |",
        "",
        "## 2. Bảng theo dõi Defect (Bug Tracker Summary)",
        "",
        "| Defect ID | Issue | TestCase ID | Module | Summary | Severity | Priority | Reporter | Assigned To | Status | Fix PR / Commit | Regression Test Ref | Verified By & Date |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]

    if not parsed_rows:
        lines.append("| *(chưa có Issue nào có nhãn `type:defect`)* | — | — | — | — | — | — | — | — | — | — | — | — |")
    else:
        for r in parsed_rows:
            issue_link = f"[#{r['number']}]({r['url']})" if r["url"] else f"#{r['number']}"
            res = r["resolution"]
            lines.append(
                "| {defect_id} | {issue} | {tc} | {mod} | {summary} | {sev} | {pri} | {rep} | {asg} | {st} | {fix} | {reg} | {ver} |".format(
                    defect_id=r["defect_id"],
                    issue=issue_link,
                    tc=md_escape(r["testcase_id"]),
                    mod=md_escape(r["module"]),
                    summary=md_escape(r["summary"]),
                    sev=md_escape(r["severity"]),
                    pri=md_escape(r["priority"]),
                    rep=md_escape(r["reporter"]),
                    asg=md_escape(r["assigned_to"]),
                    st=md_escape(r["status"]),
                    fix=md_escape(res["Fix PR / Commit"]) or "—",
                    reg=md_escape(res["Regression Test Ref"]) or "—",
                    ver=md_escape(res["Verified By & Date"]) or "—",
                )
            )

    lines.extend(["", "## 3. Phiếu báo cáo lỗi chi tiết (14 trường chuẩn Bảng 6.2)", ""])
    if not parsed_rows:
        lines.append("_Chưa có phiếu lỗi chi tiết._")
    else:
        for r in parsed_rows:
            res = r["resolution"]
            lines.extend(
                [
                    f"### {r['defect_id']} — {r['title']}",
                    "",
                    "| Trường (Bảng 6.2) | Nội dung |",
                    "|---|---|",
                    f"| **TestCase ID** | {md_escape(r['testcase_id'])} |",
                    f"| **Name** | {md_escape(r['title'])} |",
                    f"| **Reporter** | {md_escape(r['reporter'])} |",
                    f"| **Submit Date** | {md_escape(r['submit_date'])} |",
                    f"| **Summary** | {md_escape(r['summary'])} |",
                    f"| **URL** | {md_escape(r['endpoint'])} |",
                    f"| **Screenshot** | {md_escape(r['screenshot'])} |",
                    f"| **Platform** | {md_escape(r['platform'])} |",
                    f"| **Operating System** | {md_escape(r['os'])} |",
                    f"| **Browser** | {md_escape(r['browser'])} |",
                    f"| **Severity** | {md_escape(r['severity'])} |",
                    f"| **Assigned to** | {md_escape(r['assigned_to'])} |",
                    f"| **Priority** | {md_escape(r['priority'])} |",
                    f"| **Status** | **{md_escape(r['status'])}** |",
                    f"| **Fix PR / Commit** | {md_escape(res['Fix PR / Commit']) or '—'} |",
                    f"| **Regression Test Ref** | {md_escape(res['Regression Test Ref']) or '—'} |",
                    f"| **CI Run Link** | {md_escape(res['CI Run Link']) or '—'} |",
                    "",
                    f"**Description:** {r['description'] or '—'}",
                    "",
                    "**Steps to Reproduce:**",
                    r["steps"] or "—",
                    "",
                    f"**Expected Result:** {r['expected'] or '—'}",
                    "",
                    f"**Actual Result:** {r['actual'] or '—'}",
                    "",
                    f"**Notes:** {r['notes'] or '—'}",
                    "",
                    "---",
                    "",
                ]
            )

    if historical:
        lines.extend(
            [
                "## 4. Lịch sử lỗi đã phát hiện & sửa trước khi dùng GitHub Issues (Truy vết Git — không tạo Issue lùi ngày)",
                "",
                "| Mã | Ngày phát hiện | Module | Tóm tắt lỗi | Commit sửa | Ghi chú kiểm chứng |",
                "|---|---|---|---|---|---|",
            ]
        )
        for item in historical:
            lines.append(
                "| {id} | {date} | {mod} | {sum} | {sha} | {note} |".format(
                    id=md_escape(str(item.get("id", ""))),
                    date=md_escape(str(item.get("date", ""))),
                    mod=md_escape(str(item.get("module", ""))),
                    sum=md_escape(str(item.get("summary", ""))),
                    sha=md_escape(str(item.get("commit", ""))),
                    note=md_escape(str(item.get("note", ""))),
                )
            )
        lines.append("")

    return "\n".join(lines)


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    testing_dir = script_dir.parent

    parser = argparse.ArgumentParser(
        description="Export GitHub Defect Issues to DEFECT_LOG.md (Bảng 6.2)."
    )
    parser.add_argument(
        "--repo",
        default="AdaptivePlacementTestSystem/0.docs",
        help="GitHub repository slug (owner/repo).",
    )
    parser.add_argument(
        "--label",
        default="type:defect",
        help="Label filter for defect issues.",
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=None,
        help="Optional local JSON file (same schema as `gh issue list --json`) for offline export.",
    )
    parser.add_argument(
        "--historical",
        type=Path,
        default=testing_dir / "evidence" / "historical_defects.yaml",
        help="Optional YAML file listing pre-28/11 Git-verified defects.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=testing_dir / "DEFECT_LOG.md",
        help="Destination markdown file.",
    )
    args = parser.parse_args()

    try:
        if args.input is not None:
            issues = json.loads(args.input.read_text(encoding="utf-8-sig"))
        else:
            issues = fetch_issues_via_gh(args.repo, args.label)
    except Exception as exc:
        print(f"ERROR fetching issues: {exc}", file=sys.stderr)
        return 1

    historical = load_historical_defects(args.historical)
    md = render_markdown(args.repo, issues, historical)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(md, encoding="utf-8")
    print(f"OK: Exported {len(issues)} defect issue(s) to {args.output}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
