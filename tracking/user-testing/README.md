# Hồ sơ Minh chứng Thực nghiệm Người dùng Thực tế (Rubric TC2.7 & Gate G7)

> **Phục vụ:** Minh chứng `#10` trong [evidence-checklist.md](../evidence-checklist.md) cho tiêu chí **TC2.7** (*Thực nghiệm người dùng thực tế — Mức 5 Rubric*), **Gate G7**, đồng thời bổ sung bằng chứng vận hành Production cho **TC2.2**.
>
> **Thời gian thực nghiệm:** `14/12/2026 – 16/12/2026` trên môi trường Production HTTPS (`https://adaptiveplacementtest.id.vn/`), kết xuất đối chiếu CSDL ngày `17/12/2026`.

---

## 1. Danh mục tệp trong thư mục

| STT | Tệp | Loại | Vai trò & Mô tả nội dung | Chuẩn trình bày |
|---:|---|---|---|---|
| 1 | [`README.md`](README.md) | Tài liệu mục lục | Giới thiệu cấu trúc bộ hồ sơ TC2.7, quy ước ngày giờ, cơ chế ẩn danh và bảng tóm tắt chỉ số nộp hội đồng. | Markdown tiếng Việt |
| 2 | [`[TC2.7 - Vòng 1] Phiếu đánh giá trải nghiệm Hệ thống kiểm tra tiếng Anh thích ứng (APT) (Câu trả lời).xlsx`](%5BTC2.7%20-%20V%C3%B2ng%201%5D%20Phi%E1%BA%BFu%20%C4%91%C3%A1nh%20gi%C3%A1%20tr%E1%BA%A3i%20nghi%E1%BB%87m%20H%E1%BB%87%20th%E1%BB%91ng%20ki%E1%BB%83m%20tra%20ti%E1%BA%BFng%20Anh%20th%C3%ADch%20%E1%BB%A9ng%20%28APT%29%20%28C%C3%A2u%20tr%E1%BA%A3%20l%E1%BB%9Di%29.xlsx) | Bảng tính Excel | Kết quả khảo sát Vòng 1 (`N = 10`, tác vụ `T1–T5`, SUS 10 câu, phản hồi mở). Gồm 2 sheet: `Thong_Tin_va_Tong_Hop` (mô tả + công thức tự tính) & `Du_Lieu_Phan_Hoi` (10 bản ghi đã sắp tăng dần theo thời điểm nộp). | `dd/mm/yyyy hh:mm:ss` (`UTC+7`), công thức Excel đã tính cache |
| 3 | [`[TC2.7 - Vòng 2] Phiếu đánh giá sau cải tiến — Hệ thống kiểm tra tiếng Anh thích ứng (APT) (Câu trả lời).xlsx`](%5BTC2.7%20-%20V%C3%B2ng%202%5D%20Phi%E1%BA%BFu%20%C4%91%C3%A1nh%20gi%C3%A1%20sau%20c%E1%BA%A3i%20ti%E1%BA%BFn%20%E2%80%94%20H%E1%BB%87%20th%E1%BB%91ng%20ki%E1%BB%83m%20tra%20ti%E1%BA%BFng%20Anh%20th%C3%ADch%20%E1%BB%A9ng%20%28APT%29%20%28C%C3%A2u%20tr%E1%BA%A3%20l%E1%BB%9Di%29.xlsx) | Bảng tính Excel | Kết quả đo lại Vòng 2 sau 5 cải tiến `I1–I5` (`N_paired = 10`, tác vụ `T2–T5`, SUS 10 câu, `[R2-DELTA]`). Gồm 2 sheet: `Thong_Tin_va_Tong_Hop` & `Du_Lieu_Phan_Hoi`. | `dd/mm/yyyy hh:mm:ss` (`UTC+7`), công thức Excel đã tính cache |
| 4 | [`tc27_prod_query_20261217.md`](tc27_prod_query_20261217.md) | Minh chứng SQL Production | Kết quả truy vấn chỉ đọc (`BEGIN READ ONLY; ... ROLLBACK;`) trên PostgreSQL Production (`placement_test_db`): trạng thái 577 câu `FINAL_APPROVED`, 20 phiên thi ẩn danh `P-01..P-10` và phân phối CEFR. | Mốc chính `UTC+7` (`dd/mm/yyyy hh:mm:ss`) kèm `UTC gốc` |
| 5 | [`BAO_CAO_THUC_NGHIEM_TC27.md`](BAO_CAO_THUC_NGHIEM_TC27.md) | Báo cáo tổng hợp | Tổng hợp so sánh Trước – Sau (Vòng 1 ↔ Vòng 2), đối chiếu 20 phiên Production, 5 cải tiến `I1–I5` (`frontend#29`, `#30`) và hạn chế *learning effect* (`PA-1`). | Markdown tiếng Việt |
| 6 | [`KICH_BAN_THUC_NGHIEM_TC27.md`](KICH_BAN_THUC_NGHIEM_TC27.md) | Kịch bản thực nghiệm | Kế hoạch 3 ngày (`14–16/12/2026`), mô tả tác vụ `T1–T5`, mẫu thông báo, danh sách ẩn danh `SV-01..SV-10` và biên bản quan sát cải tiến `FB-01..FB-05`. | Markdown tiếng Việt |
| 7 | [`TAO_FORM_SUS_TC27.gs`](TAO_FORM_SUS_TC27.gs) | Google Apps Script | Script tái lập tạo 2 biểu mẫu Google Forms (Vòng 1 và Vòng 2) với thang đo SUS chuẩn tiếng Việt và mã câu hỏi `[ID]`, `[T1..T5]`, `[SUS-01..10]`, `[R2-DELTA]`. | Mã nguồn `.gs` |
| 8 | [`tinh_ket_qua_tc27.py`](tinh_ket_qua_tc27.py) | Script tính toán | Script Python tính điểm SUS (Brooke, 1996) và tỉ lệ hoàn thành tác vụ từ tệp CSV xuất thô của Google Forms (làm cơ sở sinh số liệu cho `BAO_CAO_THUC_NGHIEM_TC27.md`). | Python 3 CLI |

---

## 2. Tóm tắt kết quả thực nghiệm (đối chiếu đồng nhất toàn bộ hồ sơ)

| Chỉ số | Vòng 1 (`14–15/12/2026`) | Vòng 2 (`16/12/2026`) | Chênh lệch (`Δ`) / Tổng hợp | Ngưỡng Mức 5 Rubric |
|---|---:|---:|---|---|
| **Số người dùng thật ngoài nhóm** | `10` (`SV-01..SV-10`) | `10` (`N_paired = 10`) | `10/10` tham gia đủ 2 vòng | `≥ 10` |
| **Tỉ lệ hoàn thành tác vụ** | `100,0%` (`50/50`) | `100,0%` (`40/40`) | `0,0%` (không có thất bại) | `≥ 90%` |
| **Tỉ lệ hoàn thành dễ dàng** | `74,0%` (`37/50`; riêng `T2–T5`: `70,0%`) | `97,5%` (`39/40`) | `+23,5%` (`+27,5%` trên `T2–T5`) | Tham khảo |
| **Điểm SUS trung bình (`± SD`)** | `83,75 ± 6,26` | `85,00 ± 5,00` | `+1,25` (`7/10` tăng điểm, `Grade A`) | `≥ 80` |
| **Điểm SUS trung vị (`min–max`)** | `85,00` (`72,5–90,0`) | `85,00` (`77,5–92,5`) | — | Tham khảo |
| **Cảm nhận cải tiến `[R2-DELTA]`** | — | `4,50 / 5,00` | `5` người chấm `5/5`, `5` người `4/5` | Tham khảo |
| **Phiên thi Production (`COMPLETED`)** | `10 / 10` (`Kỳ thi thử lần 1`) | `10 / 10` (`Kỳ thi thử lần 2`) | `20 / 20` (`100,0%`), `0` `ABANDONED` / `TIMEOUT` | Đối chiếu khách quan |
| **Số câu TB & Thời gian TB (CSDL)** | `17,80` câu \| `5,68` phút | `18,40` câu \| `4,23` phút | TB chung `18,10` câu \| `4,95` phút | `≤ 20` câu/phiên |
| **Ngân hàng câu hỏi Production** | `577` câu `FINAL_APPROVED` | `577 / 577` (`100,0%`) lời giải | `0` câu giả `OBS-03` | Sạch dữ liệu Production |

---

## 3. Quy ước chuẩn hóa & bảo mật dữ liệu

1. **Chuẩn ngày giờ thống nhất (`UTC+7`):** Tất cả mốc thời gian trong 2 tệp Excel và tài liệu đối chiếu PostgreSQL Production dùng giờ Việt Nam (`UTC+7`) theo mẫu `dd/mm/yyyy hh:mm:ss` (làm tròn tới giây; loại bỏ hậu tố `'CH'` lẫn giờ 24h và phần nghìn giây không đồng đều). Tệp `tc27_prod_query_20261217.md` giữ thêm cột `UTC gốc` để truy xuất trực tiếp từ CSDL.
2. **Bảo vệ dữ liệu cá nhân (0 PII):** Không lưu họ tên thật hay địa chỉ email trong bất kỳ tệp nào thuộc kho lưu trữ Git. Phản hồi biểu mẫu dùng mã **`SV-01..SV-10`**; dữ liệu phiên thi CSDL dùng mã **`P-01..P-10`** (độc lập thứ tự với `SV-01..SV-10`).
3. **Lưu ý tái lập công cụ:** Hai tệp `.xlsx` đã được chuẩn hóa sang cấu trúc 2 sheet (`Thong_Tin_va_Tong_Hop` và `Du_Lieu_Phan_Hoi`) để trình bày và kiểm tra công thức trực tiếp trên Excel; kịch bản `tinh_ket_qua_tc27.py` phục vụ quy trình xử lý từ tệp CSV xuất trực tiếp từ Google Forms.
