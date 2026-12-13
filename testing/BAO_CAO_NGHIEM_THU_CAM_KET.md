# BÁO CÁO KẾT QUẢ KIỂM CHỨNG & ĐỐI CHIẾU CAM KẾT SẢN PHẨM (METRIC) — v2.0 (nghiệm thu cuối)

- **Ngày cập nhật:** `2026-12-13` *(đồng bộ Phương án 1B trước merge `main`: sửa `M1` `SESSION_ITEM_MISMATCH`, `B1` allowlist, kiểm chứng local `AUTH_013` bước 3–4 và đồng bộ hồ sơ; nghiệm thu cuối trên Staging: `2026-12-12` v2.0. Bản v1.2: `_ARCHIVE_20261212/BAO_CAO_NGHIEM_THU_CAM_KET_v1.2.md`)*
- **Tài liệu cam kết đối chiếu:** bản v2.1 chính thức `0.docs/tracking/20261212_CAM_KET_SAN_PHAM_VA_METRIC.md`, `0.docs/tracking/COMMITMENT_BASELINE.md` và bản Word `04_CAM_KET_SAN_PHAM_VA_METRIC_THEO_DOI_KIEM_CHUNG.docx`. *Gate G1: nhóm đã đồng thuận nội dung; ⬜ chưa có xác nhận của GVHD.*
- **Tên đề tài (theo phiếu đăng ký):** Xây dựng hệ thống chẩn đoán năng lực ngôn ngữ toàn diện cho sinh viên tích hợp trí tuệ nhân tạo tự thích ứng.
- **Baseline `develop` cuối (đang chạy Staging):**
  - `AdaptivePlacementTestSystem/0.docs`: `develop@0e7a50e` (nghiệm thu cuối) + nhánh `docs/sync-pre-main-release` (đợt đồng bộ Phương án 1B `2026-12-13`).
  - `AdaptivePlacementTestSystem/backend`: `develop@44bd3d3` (merge `backend#31`). CI `pipeline` `48930929521` ✅, `codeql` `48930929553` ✅, deploy `48935275284` ✅.
  - `AdaptivePlacementTestSystem/frontend`: `develop@855b4e8` (merge `frontend#26`). CI `pipeline` `48931041064` ✅, `codeql` `48931041096` ✅, deploy `48935278751` ✅.
- **Quyết định điều chỉnh đã chốt:**
  - Các quyết định trước: `DC-46`, `DG-01..DG-05`, `C-1..C-5`, `Q-01..Q-06`.
  - Bổ sung ngày 12/12 (Đăng chốt, Phương đồng thuận): `M9` tách nhóm `attempts = 1` và `M10` Cách 3 (kiểm định kỹ thuật tự động tầng `C1`).
- **Bằng chứng:** `0.docs/testing/evidence/20261212-final-acceptance/`, gồm `README.md`, các file SQL chỉ đọc và kết quả, ảnh Playwright, JSON R-11. Thêm bằng chứng của Đăng: `0.docs/testing/evidence/20261212-staging-verify/`.
- **Bảo mật hồ sơ:** không có mật khẩu, token, cookie, API key hay IP máy chủ trong báo cáo và bằng chứng; email trong CSV đã che. Mọi truy vấn DB Staging bọc trong `BEGIN TRANSACTION READ ONLY; ... ROLLBACK;`.

---

## 1. TỔNG HỢP TRẠNG THÁI 16 HẠNG MỤC (`5 CAM KẾT` & `11 METRIC`)

- **Đạt hoàn toàn (`PASS` — 13/16):** `C1`, `C2`, `C3`, `C4`, `M1`, `M2`, `M4`, `M6`, `M7`, `M8`, `M9`, `M10`, `M11`.
- **Đạt một phần (`PARTIAL` — 3/16):**
  - `C5`: chưa có xác nhận GVHD cho G1/G2.
  - `M3`: CI 100% và 11/11 defect `Verified`, nhưng UAT còn 2 TC `Suspended` (`99 Pass`, `2 Suspended` trên `101` TC; `AUTH_013` bước 3–4 đã kiểm chứng `Pass` trên local `13/12`).
  - `M5`: chưa bật monitor 72 h, nên chưa có số đo.
- **Không đạt (`FAIL`) / Bị chặn (`BLOCKED`):** 0/16.

---

## 2. BẢNG ĐỐI CHIẾU 5 CAM KẾT SẢN PHẨM (`C1–C5`)

| Mã | Hạng mục | Tiêu chí nghiệm thu | Trạng thái (`12/12`) | Kết quả thực tế & Bằng chứng |
|---|---|---|---|---|
| **C1** | Môi trường vận hành | Staging HTTPS ổn định; CI tự build, test, đóng gói, deploy | `PASS` | Staging chạy `backend:sha-44bd3d3`, `frontend:sha-855b4e8` (healthy); `/api/v1/health` 200 (0,43 s), `/api/v1/ready` 200 (0,25 s, db up, redis up). `c1_deploy_staging.txt` |
| **C2** | Hoàn thiện chức năng | 100% năm phân hệ / 3 vai trò; luồng đầu–cuối; 0 Blocker/Critical | `PASS` | Lô AI `M9 Final 1` → giao GV A/GV B (A = B bị chặn `409`) → GV A duyệt 10/10 → GV B xác nhận tất cả (chỉ đọc) → C3 → import (611 câu) → kỳ thi Đang mở → SV thi 15 câu (C1+, `SE_THRESHOLD`) → S05/S06 → S12 + CSV. 11/11 defect `Verified`. Ảnh `C2_*.png` |
| **C3** | Ngân hàng câu hỏi | `≥ 250` câu `FINAL_APPROVED`, đủ lời giải, không lộ đáp án khi thi | `PASS` | R-03 ngày 12/12: 611 câu (VOCABULARY 347, GRAMMAR 264), `b` từ −4 đến 3,905, đủ 6 mức CEFR, 611/611 có lời giải. STU_027: payload thi không lộ đáp án. Lưu ý `OBS-03`: 34 câu dữ liệu giả có phương án lộ đáp án |
| **C4** | An toàn dữ liệu & kiểm toán | RBAC/IDOR ở server, argon2, OTP băm, rate-limit, audit, 0 secret | `PASS` | R-11 trên `44bd3d3`: 401 / 403 / IDOR 403 / 404 đồng nhất / EduZ 401 / endpoint lời giải rời 404 / 429 ở lần đăng nhập sai thứ 6. `r11_c4_security_44bd3d3.json`. Ngoại lệ `DG-03`, `Q-04` |
| **C5** | Hồ sơ đồng bộ & minh chứng | Code ↔ SRS ↔ sơ đồ ↔ OpenAPI ↔ test ↔ AI log ↔ báo cáo tuần | `PARTIAL` | Đã đồng bộ tracking, kiểm thử, cam kết, SRS `.md`/`.docx` và AI log (G4); đợt 13/12 Phương án 1B sửa `M1` (`SESSION_ITEM_MISMATCH`), `B1` allowlist và đồng bộ tài liệu trước merge `main`. Còn thiếu: xác nhận GVHD (G1, G2) |

---

## 3. BẢNG ĐỐI CHIẾU 11 CHỈ SỐ ĐỊNH LƯỢNG (`M1–M11`)

| Mã | Chỉ số | Ngưỡng cam kết | Trạng thái (`12/12`) | Kết quả thực tế |
|---|---|---|---|---|
| **M1** | LCP 3 trang chính | `< 2,5 s` (p75) | `PASS` | Đo 11/12 (1 lần làm nóng + 5 lần đo): `/login` 400 ms, `/student/dashboard` 1159 ms, trang làm bài 734 ms (`testing/evidence/m1/`) |
| **M2** | Độ trễ API CAT & EAP | API `< 300 ms` (p95); EAP `< 50 ms` | `PASS` | `next-item` p95 176,32 ms; `responses` p95 241,24 ms (11/12); EAP p95 0,148 ms (benchmark trong repo) |
| **M3** | CI cuối & lỗi tồn đọng | 100% pass CI; 0 Blocker/Critical; 101 TC đã thực thi; 11/11 `Verified` | `PARTIAL` | CI `develop`: BE 771/771 unit + 59/59 E2E (`0 skipped`), FE 380/380 unit + 6/6 Playwright. 11/11 defect `Verified`. UAT (101 TC): 99 `Pass` (gồm `AUTH_013` bước 1–2 Staging + bước 3–4 local `13/12`), 2 `Suspended` (`STU_028` bước 1, `TCH_025` bước 4: thiếu SV chỉ có phiên bỏ dở) |
| **M4** | Coverage 7 module lõi BE | Lines `≥ 70%` từng module | `PASS` | Artifact `48930929521` (`44bd3d3`): tổng 80,11%; thấp nhất `item-generation` 74,11% |
| **M5** | Uptime Staging | `≥ 99%` trong cửa sổ 72 h | `PARTIAL` | Chưa bật monitor 72 h. Đợt 30/11 chỉ có 22,17 h |
| **M6** | Số câu TB đến khi dừng | `≤ 20` câu | `PASS` | Mô phỏng N=200: 17,91 câu; 5 phiên thật trên Staging: 13,80 câu, tối đa 17 |
| **M7** | Tỉ lệ dừng `SE` & ca SRS 4.3 | `≥ 85%` `SE_THRESHOLD`; 3/3 ca + Outlier | `PASS` | Mô phỏng 98,5%; unit test CI pass. Phiên thật 4/5 (phiên còn lại là phiên `TIMEOUT` cố ý tạo cho DEF-022). DEF-026 kiểm trên Staging: không dừng sớm sai, ngưỡng 0,45 |
| **M8** | Phục hồi phiên & khóa `next-item` | 100% khôi phục; không cấp 2 câu | `PASS` | E2E recovery pass CI; 2 request đồng thời trả cùng `itemId` (11/12) |
| **M9** | Thời gian sinh lô AI | Trung vị `≤ 30 s` trên ≥ 3 lô `attempts = 1` | `PASS` | 4 lô `attempts = 1`: 7,88 / 4,65 / 6,90 / 21,97 s, trung vị 7,39 s. Ghi riêng: 2 lô retry (trung vị 64,99 s); 1 lô `FAILED` treo trạng thái `GENERATING` (`OBS-02`) |
| **M10** | Kiểm định kỹ thuật tầng `C1` (Cách 3) | `≥ 80%` trên ≥ 30 câu, ≥ 3 lô; `missing_g5 = 0` | `PASS` | 55/60 câu (6 lô) = 91,67%; `missing_g5 = 0`; 4 HARD `DUPLICATE_NEAR`, 1 G5 mismatch soft |
| **M11** | Độ phủ lời giải & độ trễ hồ sơ | 100%; p95 `< 500 ms` | `PASS` | 611/611; `placement-profiles/me` p95 251,46 ms; `result` p95 116,99 ms |

---

## 4. VIỆC CÒN LẠI (CON NGƯỜI PHẢI LÀM)

1. **`M5`:** bật UptimeRobot (hoặc BetterStack) probe 5 phút vào `https://staging.adaptiveplacementtest.id.vn/api/v1/ready`. Chờ đủ 72 h liên tục bao trùm buổi thi thử hoặc bảo vệ, rồi xuất báo cáo. Trước khi có số đo, không ghi `PASS`.
2. **Gate G1/G2:** điền MSSV, họ tên GVHD, ngày bắt đầu. Xin GVHD xác nhận bản cam kết v2.1 và các báo cáo tuần (chữ ký, email trả lời hoặc comment trên tài liệu).
3. **`M3`:** chạy `STU_028` bước 1 và `TCH_025` bước 4. Cách làm: dùng tài khoản `student2`/`student3@example.test` (cần mật khẩu) hoặc một tài khoản SV mới, chỉ làm một phiên bỏ dở.
4. **Quan sát mới `OBS-01..05`** (`testing/DEFECT_LOG.md` Mục 4): nhóm quyết định có mở defect không. Riêng `OBS-03` (gỡ 34 câu dữ liệu giả) là thao tác ghi DB, cần đồng ý rõ.
