# BÁO CÁO KẾT QUẢ KIỂM CHỨNG & ĐỐI CHIẾU CAM KẾT SẢN PHẨM (METRIC) — v2.1 (nghiệm thu cuối)

- **Ngày cập nhật:** `2026-12-16` *(cập nhật v2.1: hoàn tất xác nhận GVHD cho Gate `G1`/`G2`; bổ sung bằng chứng UptimeRobot `82,75h` (`100%` uptime) cho `M5`; kiểm chứng Production DB sạch 0 câu `OBS-03`; diễn tập rollback trên `main` chạy `49612369441`/`49612653000`; đồng bộ 4 sơ đồ kiến trúc/Use Case, khảo sát `N=36`, và log phân tích tĩnh `#7`. Nghiệm thu Staging trước đó: `2026-12-12` v2.0; bản v1.2: `_ARCHIVE_20261212/BAO_CAO_NGHIEM_THU_CAM_KET_v1.2.md`)*
- **Tài liệu cam kết đối chiếu:** bản v2.1 chính thức `0.docs/tracking/20261212_CAM_KET_SAN_PHAM_VA_METRIC.md`, `0.docs/tracking/COMMITMENT_BASELINE.md` và bản Word `04_CAM_KET_SAN_PHAM_VA_METRIC_THEO_DOI_KIEM_CHUNG.docx`. *Gate G1/G2: đã có xác nhận của GVHD.*
- **Tên đề tài (theo phiếu đăng ký):** Xây dựng hệ thống chẩn đoán năng lực ngôn ngữ toàn diện cho sinh viên tích hợp trí tuệ nhân tạo tự thích ứng.
- **Baseline `main` & nhánh hoàn thiện (`16/12/2026`):**
  - `AdaptivePlacementTestSystem/0.docs`: `main@691cc00` (nhánh đang hoàn thiện hồ sơ: `docs/rubric-polish-20261216`).
  - `AdaptivePlacementTestSystem/backend`: `main@1138825` (CI `pipeline` `49069681150` ✅, `codeql` `49364821432` ✅, `rollback` run `49612369441`/`49612653000` ✅).
  - `AdaptivePlacementTestSystem/frontend`: `main@906c062` (CI `pipeline` `49535314345` ✅, `codeql` `49535314404` ✅; nhánh `fix/eslint-font-warnings@19932a6` dọn sạch 2 cảnh báo font ESLint → `0 error / 0 warning`, `384/384` unit tests).
  - `AdaptivePlacementTestSystem/shared-types`: `main@9d8c316` (`v3.1.0`).
  - Bản Staging nghiệm thu cuối `12/12`: `backend@44bd3d3` (`48930929521` / deploy `48935275284`), `frontend@855b4e8` (`48931041064` / deploy `48935278751`).
- **Quyết định điều chỉnh đã chốt:**
  - Các quyết định trước: `DC-46`, `DG-01..DG-05`, `C-1..C-5`, `Q-01..Q-06`.
  - Bổ sung ngày 12/12 (Đăng chốt, Phương đồng thuận): `M9` tách nhóm `attempts = 1` và `M10` Cách 3 (kiểm định kỹ thuật tự động tầng `C1`).
- **Bằng chứng:** `0.docs/testing/evidence/20261212-final-acceptance/`, gồm `README.md`, các file SQL chỉ đọc và kết quả, ảnh Playwright, JSON R-11. Thêm bằng chứng của Đăng: `0.docs/testing/evidence/20261212-staging-verify/`.
- **Bảo mật hồ sơ:** không có mật khẩu, token, cookie, API key hay IP máy chủ trong báo cáo và bằng chứng; email trong CSV đã che. Mọi truy vấn DB Staging bọc trong `BEGIN TRANSACTION READ ONLY; ... ROLLBACK;`.

---

## 1. TỔNG HỢP TRẠNG THÁI 16 HẠNG MỤC (`5 CAM KẾT` & `11 METRIC`)

- **Đạt hoàn toàn (`PASS` — 16/16, 100%):** `C1`, `C2`, `C3`, `C4`, `C5`, `M1`, `M2`, `M3`, `M4`, `M5`, `M6`, `M7`, `M8`, `M9`, `M10`, `M11`.
- **Đạt một phần (`PARTIAL` — 0/16):** 0.
- **Không đạt (`FAIL`) / Bị chặn (`BLOCKED`):** 0/16.

---

## 2. BẢNG ĐỐI CHIẾU 5 CAM KẾT SẢN PHẨM (`C1–C5`)

| Mã | Hạng mục | Tiêu chí nghiệm thu | Trạng thái (`16/12`) | Kết quả thực tế & Bằng chứng |
|---|---|---|---|---|
| **C1** | Môi trường vận hành | Staging/Production HTTPS ổn định; CI tự build, test, đóng gói, deploy | `PASS` | Staging chạy `backend:sha-44bd3d3`, `frontend:sha-855b4e8` (healthy); `/api/v1/health` 200 (0,43 s), `/api/v1/ready` 200 (0,25 s, db up, redis up); Production chạy `backend@1138825`, `frontend@906c062` & kiểm chứng rollback `49612369441`/`49612653000`. `c1_deploy_staging.txt` |
| **C2** | Hoàn thiện chức năng | 100% năm phân hệ / 3 vai trò; luồng đầu–cuối; 0 Blocker/Critical | `PASS` | Lô AI `M9 Final 1` → giao GV A/GV B (A = B bị chặn `409`) → GV A duyệt 10/10 → GV B xác nhận tất cả (chỉ đọc) → C3 → import (611 câu) → kỳ thi Đang mở → SV thi 15 câu (C1+, `SE_THRESHOLD`) → S05/S06 → S12 + CSV. 11/11 defect `Verified`. Ảnh `C2_*.png` |
| **C3** | Ngân hàng câu hỏi | `≥ 250` câu `FINAL_APPROVED`, đủ lời giải, không lộ đáp án khi thi | `PASS` | R-03 ngày 12/12: 611 câu (VOCABULARY 347, GRAMMAR 264), `b` từ −4 đến 3,905, đủ 6 mức CEFR, 611/611 có lời giải. STU_027: payload thi không lộ đáp án. Trên Production đã kiểm chứng sạch 0 câu `OBS-03` |
| **C4** | An toàn dữ liệu & kiểm toán | RBAC/IDOR ở server, argon2, OTP băm, rate-limit, audit, 0 secret | `PASS` | R-11 trên `44bd3d3`: 401 / 403 / IDOR 403 / 404 đồng nhất / EduZ 401 / endpoint lời giải rời 404 / 429 ở lần đăng nhập sai thứ 6. `r11_c4_security_44bd3d3.json`; `gitleaks 8.18.4` & `CodeQL` 0 cảnh báo (`testing/evidence/static-analysis/`). Ngoại lệ `DG-03`, `Q-04` |
| **C5** | Hồ sơ đồng bộ & minh chứng | Code ↔ SRS ↔ sơ đồ ↔ OpenAPI ↔ test ↔ AI log ↔ báo cáo tuần | `PASS` | Đã có xác nhận GVHD (Gate `G1`, `G2`); đồng bộ 4 sơ đồ (`AdaptivePlacementTest`, `h4_1_context`, `TLCN_ComponentDiagram`, `TLCN_DeploymentDiagram`) với `main`; lưu khảo sát làm sạch `N=36`, log phân tích tĩnh `#7` (`testing/evidence/static-analysis/`) và cập nhật `AI_USAGE_LOG.md` đối chiếu commit |

---

## 3. BẢNG ĐỐI CHIẾU 11 CHỈ SỐ ĐỊNH LƯỢNG (`M1–M11`)

| Mã | Chỉ số | Ngưỡng cam kết | Trạng thái (`16/12`) | Kết quả thực tế |
|---|---|---|---|---|
| **M1** | LCP 3 trang chính | `< 2,5 s` (p75) | `PASS` | Đo 11/12 (1 lần làm nóng + 5 lần đo): `/login` 400 ms, `/student/dashboard` 1159 ms, trang làm bài 734 ms (`testing/evidence/m1/`) |
| **M2** | Độ trễ API CAT & EAP | API `< 300 ms` (p95); EAP `< 50 ms` | `PASS` | `next-item` p95 176,32 ms; `responses` p95 241,24 ms (11/12); EAP p95 0,148 ms (benchmark trong repo) |
| **M3** | CI cuối & lỗi tồn đọng | 100% pass CI; 0 Blocker/Critical; 101 TC đã thực thi; 11/11 `Verified` | `PASS` | CI `main` xanh: BE 771/771 unit + 59/59 E2E (`0 skipped`, run `49069681150`), FE 384/384 unit + 6/6 Playwright (`main` run `49535314345`, `fix/eslint-font-warnings@19932a6` 0 cảnh báo lint). 11/11 defect `Verified`. UAT (101 TC): **101/101 `Pass`** |
| **M4** | Coverage 7 module lõi BE | Lines `≥ 70%` từng module | `PASS` | Artifact `48930929521` (`44bd3d3`): tổng 80,11%; thấp nhất `item-generation` 74,11% |
| **M5** | Uptime đo liên tục 72 h | `≥ 99%` trong cửa sổ ≥ 72 h | `PASS` | UptimeRobot kiểm `https://staging.adaptiveplacementtest.id.vn/api/v1/ready` mỗi 5 phút: liên tục **82,75 giờ** (`3 ngày 10 giờ 45 phút`), **100% Up**, `0` sự cố, phản hồi TB `959 ms` (`testing/evidence/20261212-final-acceptance/m5_uptimerobot_staging_72h_20261216.png`) |
| **M6** | Số câu TB đến khi dừng | `≤ 20` câu | `PASS` | Mô phỏng N=200: 17,91 câu; 5 phiên thật Staging: 13,80 câu; **20 phiên thật Production (`14–16/12`): 18,10 câu** (`Kỳ thi thử lần 1`: 17,80; `Kỳ thi thử lần 2`: 18,40; min 15 – max 21) |
| **M7** | Tỉ lệ dừng `SE` & ca SRS 4.3 | `≥ 85%` `SE_THRESHOLD`; 3/3 ca + Outlier | `PASS` | Mô phỏng 98,5%; unit test CI pass; Staging 4/5 (`TIMEOUT` DEF-022). Production (`14–16/12`, 20 phiên thật): **16/20 (`80,0%`) dừng `SE_THRESHOLD`** (SE TB 0,452), **4/20 dừng an toàn `ITEM_BANK_BOUNDARY`** (do B2 Ngữ pháp có 7 câu, chưa có C1–C2; 0 phiên bỏ dở/lỗi) |
| **M8** | Phục hồi phiên & khóa `next-item` | 100% khôi phục; không cấp 2 câu | `PASS` | E2E recovery pass CI; 2 request đồng thời trả cùng `itemId` (11/12) |
| **M9** | Thời gian sinh lô AI | Trung vị `≤ 30 s` trên ≥ 3 lô `attempts = 1` | `PASS` | 4 lô `attempts = 1`: 7,88 / 4,65 / 6,90 / 21,97 s, trung vị 7,39 s. Ghi riêng: 2 lô retry (trung vị 64,99 s); 1 lô `FAILED` treo trạng thái `GENERATING` (`OBS-02`) |
| **M10** | Kiểm định kỹ thuật tầng `C1` (Cách 3) | `≥ 80%` trên ≥ 30 câu, ≥ 3 lô; `missing_g5 = 0` | `PASS` | 55/60 câu (6 lô) = 91,67%; `missing_g5 = 0`; 4 HARD `DUPLICATE_NEAR`, 1 G5 mismatch soft |
| **M11** | Độ phủ lời giải & độ trễ hồ sơ | 100%; p95 `< 500 ms` | `PASS` | 611/611; `placement-profiles/me` p95 251,46 ms; `result` p95 116,99 ms |

---

## 4. ĐỐI CHIẾU SNAPSHOT CSDL PRODUCTION (`17/12/2026`) & VIỆC CÒN LẠI

- **Snapshot Production (`apt-production-postgres-1`, giao dịch `BEGIN READ ONLY; ... ROLLBACK;`):**
  - Ngân hàng câu hỏi: **`577` câu `FINAL_APPROVED`** (`567` `CLOTH Gold Pool (Seed)` + `10` `M9 Final 1 (Vocab A2)`), **`577/577` (`100%`) có lời giải**, **`0` câu dữ liệu giả `OBS-03`**.
  - Phiên thi thực nghiệm người dùng thật: **`20 / 20` phiên `COMPLETED` (`100%`)** của `10` sinh viên ghép cặp qua `Kỳ thi thử lần 1` (`10` phiên, TB `17,80` câu, TB `5,68` phút) và `Kỳ thi thử lần 2` (`10` phiên, TB `18,40` câu, TB `4,23` phút). Tổng hợp chi tiết lưu tại `tracking/user-testing/tc27_prod_query_20261217.md`.
- **Thực nghiệm người dùng `TC2.7` (đã hoàn tất Vòng 1 + cải tiến `I1–I5` + Vòng 2, đã đồng bộ Google Docs `17/12/2026`):** `N = 10` ghép cặp (`SV-01..SV-10`), hoàn thành `100%`, tỉ lệ dễ dàng tăng **`74,0% → 97,5%`**, điểm SUS tăng **`83,75 ± 6,26 → 85,00 ± 5,00`**, cảm nhận cải tiến **`4,50 / 5,00`**, thời gian làm bài trên DB giảm **`5,68 → 4,23` phút** (`tracking/user-testing/[TC2.7 - Vòng 1] Phiếu đánh giá trải nghiệm Hệ thống kiểm tra tiếng Anh thích ứng (APT) (Câu trả lời).xlsx`, `[TC2.7 - Vòng 2] Phiếu đánh giá sau cải tiến — Hệ thống kiểm tra tiếng Anh thích ứng (APT) (Câu trả lời).xlsx`, `BAO_CAO_THUC_NGHIEM_TC27.md`, `tc27_prod_query_20261217.md`).
- **Việc còn lại duy nhất (ngoài 16 hạng mục cam kết):**
  1. **Báo cáo kiểm tra trùng lặp luận văn (Minh chứng `#11`):** Bổ sung kết quả quét đạo văn sau khi xuất bản in cuối từ Google Docs.
