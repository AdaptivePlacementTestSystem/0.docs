# Bản cam kết sản phẩm cuối cùng & Bộ metric đánh giá (Bước 3 của Quy trình rubric)

> **GATE G1 — BẮT BUỘC:** Văn bản này phải được thống nhất và **ký bởi sinh viên + GVHD** theo quy trình rubric của Khoa.
>
> **Trạng thái hiện tại (12/12/2026):** ✅ **Bản v2.1 chính thức, hai thành viên đã đồng thuận nội dung** (Đăng soạn, Phương rà soát và đồng thuận ngày 12/12/2026). ⬜ **Chưa có xác nhận của GVHD; chưa ký tên ở Mục 6.** Không suy ra rằng G1 đã được ký.
>
> - **Bản đầy đủ** (điều kiện đo, runbook R-00…R-12, số đo nghiệm thu kèm SHA): `tracking/20261212_CAM_KET_SAN_PHAM_VA_METRIC.md`.
> - **Bản cũ:** `_ARCHIVE_20261212/COMMITMENT_BASELINE_ban_20261210.md` và bản nháp v2.0 `_ARCHIVE_20261212/20261211_CAM_KET_SAN_PHAM_VA_METRIC_v2.0.md`.
>
> ℹ️ **Văn bản này độc lập với `tracking/AI_USAGE_LOG.md`.** Đây là cam kết về *phạm vi sản phẩm + KPI* cho đồ án Tiểu luận chuyên ngành.

---

## 1. Thông tin đề tài

- **Tên đề tài (theo phiếu đăng ký):** Xây dựng hệ thống chẩn đoán năng lực ngôn ngữ toàn diện cho sinh viên tích hợp trí tuệ nhân tạo tự thích ứng
- **Sinh viên thực hiện:**
  - Huỳnh Hoài Phương — MSSV: *(điền)*
  - Phạm Trần Thiên Đăng — MSSV: *(điền)*
- **GVHD:** *(điền họ tên đầy đủ)*
- **Ngày bắt đầu thực hiện:** *(điền)*
- **Ngày cập nhật đồng bộ bản cam kết:** `2026-12-12` (v2.1 chính thức)
- **Ngày ký cam kết:** *(chưa ký — điền khi GVHD xác nhận)*

---

## 2. Mục tiêu & Phạm vi Tiểu luận

Xây dựng hệ thống kiểm tra xếp lớp tiếng Anh thích ứng **CAT–Rasch (1PL)**, kết hợp **AI sinh và kiểm định câu hỏi kèm lời giải**, để chẩn đoán năng lực tiếng Anh trong tối đa 25 câu và ánh xạ sang CEFR (`Pre-A1` → `C1+`).

- **Năm phân hệ trong phạm vi cam kết 100%:**
  1. Xác thực và tài khoản.
  2. Kỳ thi và danh sách thi.
  3. Ngân hàng câu hỏi và quy trình sinh/duyệt AI, gồm F-10 (AI gán `topicTag`).
  4. CAT Engine và phiên thi.
  5. Kết quả, hồ sơ năng lực và báo cáo.
- **Ràng buộc chung:** 2 kỹ năng `Vocabulary`/`Grammar`; hệ thống đơn trường (`DC-19`); 3 vai trò `STUDENT`, `TEACHER`, `ADMIN`.
- **EduZ:** chỉ là điểm mở rộng: có endpoint `exportForEduZ` và guard API Key fail-closed, **chưa tích hợp EduZ thật**, không tính vào cam kết 100%.
- **Ngoài phạm vi (`[KL]`):** `Writing`, EduZ SSO, multi-tenant, IRT 2PL/`SE < 0.35`, calibration, Sympson–Hetter, MLE fallback, `BullMQ`, refresh/logout phía server, thẩm định sư phạm hàng loạt bởi giảng viên Ngôn ngữ Anh. Danh sách đầy đủ kèm mã quyết định: bản đầy đủ Mục 2.3.

---

## 3. Năm cam kết trạng thái sản phẩm cuối kỳ (`C1–C5`)

Nghiệm thu cuối ngày 12/12/2026 trên Staging `BE@44bd3d3`, `FE@855b4e8` (docs `9e5cab3`). Bằng chứng: `testing/evidence/20261212-final-acceptance/`.

| Mã | Khía cạnh bàn giao | Tiêu chí nghiệm thu tối thiểu | Kết quả nghiệm thu (12/12) | Trạng thái |
|---|---|---|---|---|
| **C1** | Môi trường vận hành | Staging HTTPS công khai (Docker Compose, Cloudflare Tunnel, PostgreSQL 16, Redis 7); CI tự build, test, đóng gói, deploy | CI xanh (BE `48930929521`, FE `48931041064`); deploy `48935275284`/`48935278751`; `/health` 200, `/ready` 200 (db up, redis up) | `PASS` |
| **C2** | Mức độ hoàn thiện chức năng | 100% năm phân hệ cho 3 vai trò; luồng đầu–cuối lô AI → C1 → giao A/B → duyệt → C3 → import → kỳ thi → thi CAT → kết quả/báo cáo; 0 Blocker/Critical | Luồng đầu–cuối chạy thật trên lô `M9 Final 1`; 11/11 defect `Verified`; 0 Blocker/Critical | `PASS` |
| **C3** | Ngân hàng câu hỏi | ≥ 250 câu `FINAL_APPROVED` (`b ∈ [-4,+4]`, phủ `PRE_A1`–`C1_PLUS`), mỗi câu có lời giải; CAT chỉ chọn `FINAL_APPROVED`; payload lúc thi không lộ đáp án | 611 câu `FINAL_APPROVED`, 611/611 có lời giải, đủ 6 mức CEFR; payload thi không lộ đáp án (STU_027). Lưu ý: 34 câu dữ liệu giả có phương án lộ đáp án (`OBS-03`) | `PASS` |
| **C4** | An toàn dữ liệu & kiểm toán | RBAC + quyền sở hữu ở server, argon2, OTP băm, rate-limit, M2M fail-closed, audit `item_review_events`; 0 secret | R-11 trên `44bd3d3`: 401/403/IDOR 403/404 đồng nhất/EduZ 401/429; gitleaks và CodeQL xanh. Ngoại lệ `DG-03`, `Q-04` | `PASS` |
| **C5** | Hồ sơ đồng bộ & minh chứng | Code ↔ SRS ↔ sơ đồ ↔ OpenAPI ↔ test ↔ `AI_USAGE_LOG` ↔ báo cáo tuần; số liệu kèm SHA | Đồng bộ tracking, kiểm thử, SRS và tài liệu trước merge `main` (đợt Phương án 1B `13/12`: sửa `M1` `SESSION_ITEM_MISMATCH`, `B1` allowlist, kiểm chứng local `AUTH_013` bước 3–4); còn thiếu xác nhận GVHD cho G1/G2 | `PARTIAL` |

---

## 4. Bộ 11 chỉ số đo lường định lượng (`M1–M11`)

| Mã | Chỉ số | Ngưỡng cam kết | Số đo nghiệm thu | Trạng thái |
|---|---|---|---|---|
| **M1** | LCP 3 trang chính | p75 `< 2,5 s` (Lighthouse desktop, 1 lần làm nóng + 5 lần đo) | `/login` 400 ms; `/student/dashboard` 1159 ms; trang làm bài 734 ms (11/12) | `PASS` |
| **M2** | Độ trễ API CAT & EAP | API p95 `< 300 ms`; EAP `< 50 ms` | `next-item` p95 176,32 ms; `responses` p95 241,24 ms; EAP p95 0,148 ms | `PASS` |
| **M3** | Test tự động & lỗi tồn đọng | 100% pass CI cuối (`0 skipped` E2E BE); 0 Blocker/Critical; 101 TC đã thực thi; 11/11 defect `Verified` | CI `develop`/`main`: BE 771/771 unit + 59/59 E2E (`main` `49069681150`); FE 380/380 + 6/6 Playwright (`main` `49070268622`); 11/11 `Verified`; UAT 101 TC: **101/101 `Pass`** (Staging `12/12` + Playwright local `13/12` cho `AUTH_013` bước 3–4, `STU_028` bước 1, `TCH_025` bước 4) | `PASS` |
| **M4** | Coverage module lõi BE | Lines `≥ 70%` cho từng module trong 7 module lõi (từ `lcov.info` CI) | Tổng 80,11%; thấp nhất `item-generation` 74,11%; 7/7 đạt (`48930929521`) | `PASS` |
| **M5** | Uptime Staging | `≥ 99%` trong cửa sổ 72 h liên tục, probe 5 phút vào `/api/v1/ready` | Chưa bật monitor 72 h; chưa có số đo theo đúng điều kiện | `PARTIAL` |
| **M6** | Số câu trung bình đến khi dừng | `≤ 20` câu (tối đa 25) | Mô phỏng N=200: 17,91 câu; phiên thật Staging: 13,80 câu (5 phiên) | `PASS` |
| **M7** | Hội tụ `SE < 0.45` & ca SRS 4.3 / Outlier | `≥ 85%` phiên dừng `SE_THRESHOLD`; pass 3/3 ca SRS 4.3 và các ca Outlier | Mô phỏng 98,5%; unit test CI pass; phiên thật 4/5 (phiên còn lại là phiên `TIMEOUT` cố ý tạo cho DEF-022) | `PASS` |
| **M8** | Phục hồi Redis & khóa `next-item` | 100% khôi phục; không cấp 2 câu khác nhau khi gọi đồng thời | E2E recovery pass CI; 2 request đồng thời trả cùng `itemId` | `PASS` |
| **M9** | Thời gian sinh lô AI | Lô 10 câu, trung vị `≤ 30 s` trên ≥ 3 lô `attempts = 1`; lô retry/`FAILED` do `503` ghi riêng | 4 lô `attempts = 1`, trung vị 7,39 s; lô `attempts > 1`: 2 lô, trung vị 64,99 s | `PASS` |
| **M10** | Kiểm định kỹ thuật tự động tầng `C1` (Cách 3) | `≥ 80%` câu hợp lệ schema + không bị loại cứng T1/T2 + `G5 PASS`, trên ≥ 30 câu từ ≥ 3 lô; `missing_g5 = 0` | 55/60 câu (6 lô) = 91,67%; `missing_g5 = 0` | `PASS` |
| **M11** | Độ phủ lời giải & độ trễ hồ sơ | 100% câu `FINAL_APPROVED` có lời giải; p95 `< 500 ms` | 611/611; `placement-profiles/me` p95 251,46 ms; `result` p95 116,99 ms | `PASS` |

**Tổng hợp:** 14 `PASS` (C1–C4, M1–M4, M6–M11); 2 `PARTIAL` (C5, M5); 0 `BLOCKED`; 0 `FAIL`.

---

## 5. Phân công phụ trách chính

| Thành viên | Module / Phạm vi phụ trách chính | Metric chịu trách nhiệm đo | % khối lượng |
|---|---|---|---|
| **Huỳnh Hoài Phương** | Phân hệ Admin (`user-admin`, `user-import`, `exam-round`, `item-generation`, `llm-gateway`, `ai-explainer`), CI/CD & VPS Staging, UAT Auth/Admin, hồ sơ cam kết & tracking | `C1`, `C3`, `M1`, `M5`, `M9`, `M10` (chạy SQL `R-08`), `M11` (độ phủ) | 50% |
| **Phạm Trần Thiên Đăng** | Phân hệ Student & Teacher (`auth`, `cat-engine`, `test-session`, `language-profile`, `reporting`, `item-bank` duyệt 2 vòng), thuật toán CAT (`DC-46`), UAT Student/Teacher, kiểm thử phục hồi Redis | `C2`, `M2`, `M3`, `M4`, `M6`, `M7`, `M8`, `M10` (đối chiếu), `M11` (độ trễ) | 50% |

---

## 6. Xác nhận

- Sinh viên 1 (Huỳnh Hoài Phương): _________________________ Ngày: __________
- Sinh viên 2 (Phạm Trần Thiên Đăng): _________________________ Ngày: __________
- GVHD: _________________________ Ngày: __________ *(email/chữ ký xác nhận là hợp lệ)*

---

## Lịch sử phiên bản

| Ngày | Phiên bản | Nội dung | Bản lưu |
|---|---|---|---|
| 2026-12-10 | v1.x (đồng bộ `04_CAM_KET_...docx`) | Sáu phân hệ; `M10` duyệt chéo bởi 2 thành viên | `_ARCHIVE_20261212/COMMITMENT_BASELINE_ban_20261210.md` |
| 2026-12-11 | v2.0 (bản nháp) | Năm phân hệ; khóa điều kiện đo `M1`, `M4`, `M5`; model AI theo mã | `_ARCHIVE_20261212/20261211_CAM_KET_SAN_PHAM_VA_METRIC_v2.0.md` |
| 2026-12-12 | **v2.1 chính thức** | `M9` tách `attempts = 1`; `M10` Cách 3; tên đề tài theo phiếu đăng ký; số đo nghiệm thu cuối trên `44bd3d3`/`855b4e8` | file này + `tracking/20261212_CAM_KET_SAN_PHAM_VA_METRIC.md` |
| 2026-12-13 | v2.1 (đồng bộ Phương án 1B & 101/101 TC) | Đồng bộ Phương án 1B, merge `develop → main` 4 repo, kiểm chứng Playwright local `AUTH_013` bước 3–4, `STU_028` bước 1, `TCH_025` bước 4 (`101/101 Pass`, `M3` → `PASS`; tổng `14 PASS`, `2 PARTIAL`), bỏ ghi chú lỗi thời ở `C5` | file này + `tracking/DECISIONS_LOG.md` |
