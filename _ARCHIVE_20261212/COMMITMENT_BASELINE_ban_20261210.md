# Bản cam kết sản phẩm cuối cùng & Bộ metric đánh giá (Bước 3 của Quy trình rubric)

> **GATE G1 — BẮT BUỘC:** Văn bản này phải được thống nhất và **ký bởi sinh viên + GVHD** theo quy trình rubric của Khoa.
>
> Trạng thái hiện tại: ⬜ **CHƯA KÝ** — đã đồng bộ toàn bộ nội dung kỹ thuật với `04_CAM_KET_SAN_PHAM_VA_METRIC_THEO_DOI_KIEM_CHUNG.docx`, `SRS_TLCN_v3.0.md`, `DC-46` (`SE < 0.45`), các quyết định `C-1..C-5` / `DG-01..DG-05` (`2026-12-09`) và bộ chốt `Q-01..Q-06` (`2026-12-10`); chờ điền thông tin hành chính và hoàn tất xác nhận/ký với GVHD.
>
> ℹ️ **Văn bản này độc lập với `0.docs/tracking/AI_USAGE_LOG.md`.** Đây là cam kết về *phạm vi sản phẩm + KPI* cho đồ án Tiểu luận chuyên ngành.

---

## 1. Thông tin đề tài

- **Tên đề tài:** Kiến trúc hệ thống chẩn đoán năng lực ngôn ngữ toàn diện (Placement Test) tích hợp AI tự thích ứng
- **Sinh viên thực hiện:**
  - Huỳnh Hoài Phương — MSSV: *(điền)*
  - Phạm Trần Thiên Đăng — MSSV: *(điền)*
- **GVHD:** *(điền họ tên đầy đủ)*
- **Ngày bắt đầu thực hiện:** *(điền)*
- **Ngày cập nhật đồng bộ bản cam kết:** `2026-12-10`
- **Ngày ký cam kết:** *(chưa ký — điền khi GVHD xác nhận)*

---

## 2. Mục tiêu & Phạm vi Tiểu luận (SRS v3.0 + Các quyết định đã chốt)

Xây dựng hệ thống kiểm tra xếp lớp tiếng Anh thích ứng **CAT–Rasch (1PL)** kết hợp **AI sinh/kiểm định đề & giải thích đáp án**, chẩn đoán năng lực tiếng Anh trong tối đa 25 câu (trung bình $\le 20$ câu) và xuất **Language Competency Profile JSON v1** theo thang **CEFR** (`PRE_A1`, `A1`, `A2`, `B1`, `B2`, `C1_PLUS`).

- **Trong phạm vi Tiểu luận:** 2 kỹ năng `Vocabulary` và `Grammar`; hệ thống **đơn trường** (`DC-19`); 3 vai trò `STUDENT`, `TEACHER`, `ADMIN`; Auth JWT + argon2 + đổi mật khẩu bắt buộc lần đầu + quên mật khẩu OTP 6 số (`F-01`, `F-21`); Quản lý tài khoản & import lưới tạm Redis (`F-18`, `F-22`); Kỳ thi `ExamRound` & roster (`F-19`, `F-20`); Item Bank & quy trình sinh/duyệt 2 vòng GV A → GV B → Admin C3 (`F-02`, `F-23..F-28`); CAT Engine Rasch 1PL (`F-03`, `DC-46` ngưỡng dừng `SE < 0.45`); Test Session Dual-Write (`F-04`); AI Explainer dùng chung theo câu (`F-05`, `DG-02`); Language Profile, Student Dashboard & Teacher Class Report (`F-06..F-09`).
- **Ngoài phạm vi Tiểu luận (chuyển Khóa luận `[KL]`):** Kỹ năng `Writing`, EduZ SSO, Multi-tenant (`Institution`), Sympson-Hetter Exposure Control, IRT 2PL (bảo toàn mục tiêu `SE < 0.35` cho Khóa luận), hàng đợi `BullMQ` (`DG-05` — Tiểu luận dùng `InProcessMailQueue` + `ItemBatchJobStore` + polling nhắc hạn), bảng audit riêng cho `UCADM09` (`DG-03`), `POST /auth/refresh` & `POST /auth/logout` phía server (`Q-04` PA-A — Tiểu luận dùng JWT `httpOnly` cookie + vô hiệu khi đổi MK/khóa tài khoản), và 4 mục mở rộng Admin (`Q-06`: checkbox chọn dòng xuất Excel `P18-1`, sinh dư `overRate=25%`/vòng bù `G6`/`PARTIAL`, import Excel bỏ trống lời giải để AI viết bù, bảng lịch sử `ItemReviewEvent` & màn `S10`/`S32` mở rộng).

---

## 3. Năm cam kết trạng thái sản phẩm cuối kỳ (`C1–C5`)

| Mã | Khía cạnh bàn giao | Trạng thái cam kết cuối kỳ | Tiêu chí nghiệm thu tối thiểu |
|---|---|---|---|
| **C1** | Môi trường vận hành | Triển khai công khai trên Staging (`Docker Compose`, **Cloudflare Tunnel `cloudflared` HTTPS**, `PostgreSQL 16`, `Redis 7`), sẵn sàng cho GV và SV truy cập qua trình duyệt. | Truy cập ổn định qua tên miền công khai HTTPS; tự động build & kiểm thử qua GitHub Actions CI (`backend` & `frontend`). |
| **C2** | Mức độ hoàn thiện chức năng | Hoàn thiện 100% sáu phân hệ cốt lõi theo phạm vi Tiểu luận cho 3 vai trò (`STUDENT`, `TEACHER`, `ADMIN`). | Thông suốt luồng đầu–cuối: tạo lô AI/import → duyệt 2 vòng → mở kỳ thi → thi CAT thích ứng → trả kết quả & báo cáo; **0 lỗi Blocker/Critical** còn mở. |
| **C3** | Ngân hàng câu hỏi & dữ liệu vận hành | Tối thiểu **250 câu** `Vocabulary` + `Grammar` ở trạng thái `FINAL_APPROVED` (phủ dải $b \in [-4, +4]$ theo thang CEFR `PRE_A1`–`C1_PLUS`) kèm giải thích dùng chung. | Chỉ đưa câu `FINAL_APPROVED` vào CAT; không lộ `correctAnswer`, `irtB` hay giải thích trong payload khi đang thi (xóa endpoint giải thích rời `GET /explanations/items/:itemId` theo `Q-01`). |
| **C4** | An toàn dữ liệu & kiểm toán | Cưỡng chế RBAC và quyền sở hữu ở tầng máy chủ, băm mật khẩu `argon2`, OTP băm trong Redis, rate-limit, M2M EduZ fail-closed không dùng secret mặc định (`Q-02`), và lưu nhật ký kiểm toán bất biến cho quy trình duyệt câu hỏi (`item_review_events`; audit `UCADM09` hoãn `[KL]` theo `DG-03`, refresh/logout server-side hoãn `[KL]` theo `Q-04`). | **0 secret lộ** trong mã nguồn/Git (Gitleaks/CodeQL); các ca truy cập trái quyền (`401`/`403`, IDOR) và sửa câu sau duyệt đều bị chặn có kiểm thử. |
| **C5** | Hồ sơ đồng bộ & minh chứng | Đồng bộ mã nguồn với `SRS_TLCN_v3.0`, sơ đồ thiết kế, hợp đồng OpenAPI, hồ sơ kiểm thử (`DEFECT_LOG`, `TLCN_TestCases.xlsx`, Coverage), `AI_USAGE_LOG` và báo cáo tuần trên kho Git chung `0.docs/`. | Đầy đủ báo cáo tuần & nhật ký AI trên `0.docs/tracking/`; toàn bộ số liệu nghiệm thu cuối kỳ trích xuất từ log chạy thật và Commit SHA thống nhất. |

---

## 4. Bộ 11 chỉ số đo lường định lượng cam kết (`M1–M11`)

| Mã | Nhóm | Chỉ số đo lường (Metric) | Ngưỡng cam kết cuối kỳ | Cách đo & bằng chứng nghiệm thu |
|---|---|---|---|---|
| **M1** | A. Web & Hạ tầng | Thời gian tải trang chính (LCP) | **`< 2,5 giây` (p75)** | Đo bằng Lighthouse / Chrome DevTools trên 3 trang chính (`/login`, `/student/dashboard`, `/take`) tại Staging. |
| **M2** | A. Web & Hạ tầng | Độ trễ API lõi thi CAT & tính EAP | **API `< 300 ms` (p95); EAP `< 50 ms`** | Benchmark `POST /responses` + `GET /next-item` và đo hàm `ComputeEapUseCase` trong tiến trình. |
| **M3** | A. Web & Hạ tầng | Tỷ lệ test tự động pass trên CI cuối & lỗi tồn đọng | **100% pass CI cuối; 0 Blocker/Critical** | Kết quả GitHub Actions (`Unit`, `Integration Postgres/Redis`, `OpenAPI Contract`) và `0.docs/testing/DEFECT_LOG.md`. |
| **M4** | A. Web & Hạ tầng | Độ phủ mã nguồn (Code Coverage) các module lõi | **`≥ 70%` (Statements / Lines)** | `npm run test:cov` (`@vitest/coverage-v8`) trên 7 module lõi BE: `cat-engine`, `test-session`, `exam-round`, `item-generation`, `auth`, `user-admin`, `user-import`. |
| **M5** | A. Web & Hạ tầng | Thời gian hoạt động môi trường demo/staging | **`≥ 99%`** trong giờ thi thử và bảo vệ | Giám sát `/api/v1/health` + `/api/v1/ready` (UptimeRobot/BetterStack cửa sổ 24–72h). |
| **M6** | B. Lõi CAT–Rasch | Số câu hỏi trung bình đến khi dừng bài thi | **`≤ 20 câu`** (tối đa `25` câu) | Thống kê `test_metadata->>'itemsAdministered'` trên mô phỏng ($N = 200$) và phiên thi thực nghiệm. |
| **M7** | B. Lõi CAT–Rasch | Tỷ lệ phiên đạt chuẩn dừng sớm & đúng 3 ca SRS 4.3 | **`≥ 85%` đạt `SE(θ) < 0,45`** (`DC-46`, Rasch 1PL); **pass 3/3 ca SRS 4.3** + Outlier Early Stop (`ΔSE < 0.01`, 3 câu liên tiếp) | Thống kê `stopping_reason` kết hợp unit test SRS 4.3 (toàn đúng, toàn sai, xen kẽ, Outlier Early Stop). *(Ngưỡng `SE < 0,35` bảo toàn cho Khóa luận IRT 2PL).* |
| **M8** | B. Lõi CAT–Rasch | Khả năng phục hồi phiên thi khi gián đoạn / mất Redis | **`100%` khôi phục đúng trạng thái** trong TTL (`7200s`) | Integration/E2E mô phỏng mất Redis (`test-session-redis-recovery.e2e-spec.ts`), reconstruct từ PostgreSQL bảo toàn cả `theta`, `se`, `lastSkillPicked`. |
| **M9** | C. Tích hợp AI | Thời gian phản hồi sinh lô câu hỏi AI kèm giải thích | **`≤ 30 giây / lô`** (10–20 câu/lô) | Đo thời gian xử lý job qua LLM Gateway (kiến trúc lai Gemini + Groq, có trần ngân sách gọi AI). |
| **M10** | C. Tích hợp AI | Độ chính xác AI trên bộ câu hỏi mẫu (C1/C2/C3 + duyệt 2 vòng) | **`≥ 80%`** đạt duyệt trên mẫu **`≥ 30 câu`** | Tỷ lệ câu vượt qua AI check 3 giai đoạn và được 2 thành viên đóng vai GV A / GV B duyệt chéo không bị loại. |
| **M11** | C. Tích hợp AI | Độ phủ giải thích AI & độ trễ trả hồ sơ năng lực | **100% câu `FINAL_APPROVED` có giải thích (không fallback tĩnh); trả kết quả `< 500 ms` (p95)** | Truy vấn bảng `explanations` trên Staging và benchmark API xem kết quả sau nộp bài. |

---

## 5. Phân công phụ trách chính

| Thành viên | Module / Phạm vi phụ trách chính | % khối lượng dự kiến |
|---|---|---|
| **Huỳnh Hoài Phương** | Phân hệ Admin (`user-admin`, `user-import`, `exam-round`, `item-generation`, `llm-gateway`, `ai-explainer`), CI/CD & VPS Staging, UAT Auth/Admin, hồ sơ cam kết & tracking | 50% |
| **Phạm Trần Thiên Đăng** | Phân hệ Student & Teacher (`auth`, `cat-engine`, `test-session`, `language-profile`, `reporting`, `item-bank` duyệt 2 vòng), tối ưu thuật toán CAT (`DC-46`), UAT Student/Teacher & kiểm thử phục hồi Redis | 50% |

---

## 6. Xác nhận

- Sinh viên 1 (Huỳnh Hoài Phương): _________________________ Ngày: __________
- Sinh viên 2 (Phạm Trần Thiên Đăng): _________________________ Ngày: __________
- GVHD: _________________________ Ngày: __________ *(email/chữ ký xác nhận là hợp lệ)*
