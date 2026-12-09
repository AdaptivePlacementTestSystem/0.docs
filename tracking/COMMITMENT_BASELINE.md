# Bản cam kết sản phẩm cuối cùng & Bộ metric đánh giá (Bước 3 của Quy trình rubric)

> **GATE G1 — BẮT BUỘC:** Văn bản này phải được thống nhất và **ký bởi sinh viên + GVHD trước khi qua 50% thời gian thực hiện đồ án** (với lộ trình 12 tuần TL → trước khi kết thúc Tuần 6). Nếu bộ môn đánh giá đề tài "chưa rõ ràng về mục tiêu, sản phẩm hoặc metric" tại thời điểm này → **đồ án không được thực hiện tiếp và bị đánh giá Không đạt**. Không có cơ chế bổ sung sau đó.
>
> Trạng thái hiện tại: ⬜ **CHƯA KÝ** — cần hoàn tất trước Tuần 6.
>
> ℹ️ **Văn bản này KHÔNG liên quan đến việc dùng AI hay không.** Đây là cam kết về *phạm vi sản phẩm + KPI*, bắt buộc cho mọi đồ án theo quy trình rubric. Việc ghi nhận sử dụng AI (Claude Code) nằm ở `tracking/AI_USAGE_LOG.md` — hai việc độc lập, không thay thế nhau.

## 1. Thông tin đề tài

- Tên đề tài: Kiến trúc hệ thống chẩn đoán năng lực ngôn ngữ toàn diện (Placement Test) tích hợp AI tự thích ứng
- Sinh viên thực hiện: (họ tên, MSSV) — điền 2 thành viên
- GVHD: (điền)
- Ngày bắt đầu thực hiện: (điền)
- Ngày ký cam kết này: (điền — phải ≤ Tuần 6)

## 2. Mục tiêu đề tài (tóm tắt từ SRS Mục I–II)

Xây dựng microservice chẩn đoán năng lực ngôn ngữ bằng CAT (Rasch 1PL) + AI Explainer, chẩn đoán trong 20–25 câu, xuất Language Competency Profile JSON chuẩn hóa cho hệ sinh thái EduZ. Phạm vi Tiểu luận: Vocabulary + Grammar CAT; không bao gồm Writing, Multi-tenant (hệ thống đơn trường, DC-19), đăng nhập SSO, Sympson-Hetter Exposure Control (thuộc Khóa luận — xem bảng "Must-Have TL vs Spec KL", SRS Mục XIV). **Cập nhật 16/10/2026 (SRS v3.0):** phạm vi Tiểu luận tăng so với bản ban đầu — thêm quản lý tài khoản SV/GV và import, kỳ thi, đổi/quên mật khẩu, và quy trình sinh + duyệt câu hỏi hai chặng bằng AI (F-18 đến F-28). Mục 3 dưới đây đã thêm các dòng tương ứng; **phạm vi tăng cần GVHD xác nhận trước khi ký (Q-11).**

## 3. Sản phẩm đầu ra cam kết (Must-Have Tiểu luận — theo SRS Mục XIV & IX)

| # | Tính năng | Nguồn đặc tả | Trạng thái tại thời điểm ký |
|---|---|---|---|
| 1 | Auth JWT (đăng nhập email + mật khẩu argon2, đổi mật khẩu bắt buộc lần đầu; SSO EduZ thuộc Khóa luận) | F-01, F-21 | ⬜ |
| 2 | Item Bank + vòng đời câu hỏi một chiều (DRAFT → FIRST_APPROVED → SECOND_APPROVED → FINAL_APPROVED; câu chỉ vào ngân hàng qua lô) | F-02 | ⬜ |
| 3 | CAT Engine: Rasch 1PL, EAP 41-quadrature, Randomized Top-5 b-matching | F-03 | ⬜ |
| 4 | Test Session Dual-Write (Redis + PostgreSQL) + Redis State Machine | F-04 | ⬜ |
| 5 | Outlier Early Stop (chống ceiling/floor deadlock) | SRS Mục 4.5 | ⬜ |
| 6 | AI Tutor Explainer (Gemini) | F-05 | ⬜ |
| 7 | Language Profile JSON v1 | F-06, F-07 | ⬜ |
| 8 | Student Result Dashboard | F-08 | ⬜ |
| 9 | Teacher Class Report | F-09 | ⬜ |
| 10 | BullMQ Async Write (và email/nhắc việc/sinh lô chạy nền) | Recommended (TL nếu đủ thời gian) | ⬜ |
| 11 | Quản lý tài khoản SV/GV: tạo lẻ, import file (lưới tạm), khóa/mở khóa, nâng/thu hồi Admin; quên mật khẩu OTP | F-18, F-22 (UCADM08, UCADM09, UCSV08, UCSV09) — **mới v3.0, chờ GVHD xác nhận** | ⬜ |
| 12 | Kỳ thi (ExamRound) + import danh sách thi + theo dõi dự thi | F-19, F-20 (UCADM15–17) — **mới v3.0, chờ GVHD xác nhận** | ⬜ |
| 13 | Tạo lô câu hỏi bằng AI hoặc import file, AI kiểm 3 điểm (C1/C2/C3), giao việc, GV A duyệt và gửi gói, GV B xác nhận, Admin kiểm tra và import cuối | F-23 đến F-28 (UCADM11–14, UCGV14, UCGV15) — **mới v3.0, chờ GVHD xác nhận** | ⬜ |

*(Điều chỉnh bảng này nếu phạm vi thực tế của nhóm khác SRS — nhưng phải ghi rõ lý do và có xác nhận GVHD.)*

## 4. Bộ KPI/metric định lượng cam kết (≥5 theo yêu cầu TC1 Mức 5 — điền số liệu mục tiêu cụ thể)

| # | KPI | Cách đo | Mục tiêu cam kết | Ngưỡng đối chiếu rubric (Mục 5) |
|---|---|---|---|---|
| 1 | Số câu trung bình đến khi dừng (stopping criterion) | Log `test_metadata.items_administered` | ≤ ___ câu (so với 40–50 câu cố định) | — |
| 2 | Thời gian hoàn thành bài thi trung bình | `test_duration_seconds` | ≤ ___ phút (so với timeout 45') | — |
| 3 | Tỉ lệ phiên đạt SE(θ) < 0.35 trước hard-stop | Thống kê `stopping_reason` | ≥ ___% | — |
| 4 | API latency p95 (submit + next-item) | Đo qua APM/log | < 300ms (NFR SRS 15.1) | — |
| 5 | Coverage module `cat-engine` | Coverage report | ≥ ___% | Mức 3: ≥30% · Mức 4: ≥50% · Mức 5: ≥70% |
| 6 | (tuỳ chọn) Exposure rate câu phổ biến nhất sau N phiên | Query `items.exposure_rate` | ≤ ___% | Baseline SRS 4.4: ~60–70% |

## 5. Khối lượng công việc & phân công theo thành viên

| Thành viên | Module phụ trách chính | % khối lượng dự kiến |
|---|---|---|
| Thành viên 1 | | |
| Thành viên 2 | | |

## 6. Xác nhận

- Sinh viên 1: _________________________ Ngày: __________
- Sinh viên 2: _________________________ Ngày: __________
- GVHD: _________________________ Ngày: __________ (email/chữ ký xác nhận là hợp lệ)
