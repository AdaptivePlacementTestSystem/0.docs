# BÁO CÁO KẾT QUẢ KIỂM CHỨNG & ĐỐI CHIẾU CAM KẾT SẢN PHẨM (METRIC) — v2.3 (nghiệm thu cuối)

- **Ngày cập nhật:** `2026-12-19` *(cập nhật v2.3 từ v2.2: hoàn tất xác nhận GVHD cho Gate `G1`/`G2`; bổ sung 10 câu sạch `PRE_A1`/`C1_PLUS` từ Staging lên **`587/587` câu `FINAL_APPROVED`** sạch dữ liệu mẫu `OBS-03` trên Production; chạy mở rộng `Kỳ thi thử lần 3` nâng tổng thực tế Production lên **`35/35` phiên `COMPLETED`**, đạt **`30/35 = 85,71%` `SE_THRESHOLD`** [vượt ngưỡng `≥ 85%` của `M7`], giữ nguyên số liệu khảo sát SUS ghép cặp `TC2.7` `N = 10` tại `20` phiên Đợt 1–2; đồng thời **chạy đo bổ sung toàn bộ các chỉ số phi chức năng `C1`, `M1`, `M2`, `M5`, `M11` trực tiếp trên Production** (`testing/evidence/m1-prod/`, `testing/evidence/20261219-prod-perf/`, UptimeRobot `805044300` đạt **`73,60 giờ`**, `100% Up`), song song với baseline Staging `82,75h`, rollback `49612369441`/`49612653000`, 4 sơ đồ đồng bộ, khảo sát `N=36`, và log phân tích tĩnh `#7`)*
- **Tài liệu cam kết đối chiếu:** bản v2.1 chính thức `0.docs/tracking/20261212_CAM_KET_SAN_PHAM_VA_METRIC.md`, `0.docs/tracking/COMMITMENT_BASELINE.md` và bản Word `04_CAM_KET_SAN_PHAM_VA_METRIC_THEO_DOI_KIEM_CHUNG.docx`. *Gate G1/G2: đã có xác nhận của GVHD.*
- **Tên đề tài (theo phiếu đăng ký):** Xây dựng hệ thống chẩn đoán năng lực ngôn ngữ toàn diện cho sinh viên tích hợp trí tuệ nhân tạo tự thích ứng.
- **Baseline `main` (`19/12/2026`):**
  - `AdaptivePlacementTestSystem/0.docs`: `main@9b68aff` (nhánh đang đồng bộ rà soát & số đo Production: `docs/sync-review-comments-prod-perf`).
  - `AdaptivePlacementTestSystem/backend`: `main@e8c8b53` (CI `pipeline` `50256854995` ✅, `codeql` `50256855231` ✅, `777/777` unit + `59/59` E2E, `rollback` run `49612369441`/`49612653000` ✅).
  - `AdaptivePlacementTestSystem/frontend`: `main@e928112` (CI `pipeline` `50256998199` ✅, `codeql` `50256998089` ✅, `393/393` unit + `6/6` Playwright, `0 error / 0 warning`).
  - `AdaptivePlacementTestSystem/shared-types`: `main@9d8c316` (`v3.1.0`).
  - Bản Staging nghiệm thu trước đó `12/12`: `backend@44bd3d3` (`48930929521` / deploy `48935275284`), `frontend@855b4e8` (`48931041064` / deploy `48935278751`).
- **Quyết định điều chỉnh đã chốt:**
  - Các quyết định trước: `DC-46`, `DG-01..DG-05`, `C-1..C-5`, `Q-01..Q-06`, `M9`/`M10` (`12/12`), `A1`/`A2` (`16/12`), chuẩn hóa thuật ngữ (`16/12`), và `A1`–`A9` (`19/12`).
- **Bằng chứng:** `0.docs/testing/evidence/20261219-prod-perf/` + `testing/evidence/m1-prod/` (Production `M1`, `M2`, `M5`, `M11`, `C1`), `0.docs/testing/evidence/20261212-final-acceptance/` & `testing/evidence/20261212-staging-verify/` (UAT & đối chiếu Staging), và `tracking/user-testing/prod_cat_convergence_20261219.md`.
- **Bảo mật hồ sơ:** không có mật khẩu, token, cookie, API key hay IP máy chủ trong báo cáo và bằng chứng; email trong CSV đã che; toàn bộ tệp Lighthouse JSON trong `m1-prod/` đã lọc bỏ hoàn toàn header/cookie xác thực. Mọi truy vấn DB chạy trong `BEGIN TRANSACTION READ ONLY; ... ROLLBACK;`.

---

## 1. TỔNG HỢP TRẠNG THÁI 16 HẠNG MỤC (`5 CAM KẾT` & `11 METRIC`)

- **Đạt hoàn toàn (`PASS` — 16/16, 100%):** `C1`, `C2`, `C3`, `C4`, `C5`, `M1`, `M2`, `M3`, `M4`, `M5`, `M6`, `M7`, `M8`, `M9`, `M10`, `M11`.
- **Đạt một phần (`PARTIAL` — 0/16):** 0.
- **Không đạt (`FAIL`) / Bị chặn (`BLOCKED`):** 0/16.

---

## 2. BẢNG ĐỐI CHIẾU 5 CAM KẾT SẢN PHẨM (`C1–C5`)

| Mã | Hạng mục | Tiêu chí nghiệm thu | Trạng thái (`16/12`) | Kết quả thực tế & Bằng chứng |
|---|---|---|---|---|
| **C1** | Môi trường vận hành | Staging/Production HTTPS ổn định; CI tự build, test, đóng gói, deploy | `PASS` | Production chạy `backend@e8c8b53`, `frontend@e928112` (`/api/v1/health` 200 `0,30 s`, `/api/v1/ready` 200 `0,25 s`, `database: up`, `redis: up` tại `c1_prod_health_ready.txt`; kiểm chứng rollback `49612369441`/`49612653000`); Staging chạy `c1_deploy_staging.txt` (`/health` `0,43 s`, `/ready` `0,25 s`) |
| **C2** | Hoàn thiện chức năng | 100% năm phân hệ / 3 vai trò; luồng đầu–cuối; 0 Blocker/Critical | `PASS` | Lô AI `M9 Final 1` → giao GV A/GV B (A = B bị chặn `409`) → GV A duyệt 10/10 → GV B xác nhận tất cả (chỉ đọc) → C3 → import (611 câu) → kỳ thi Đang mở → SV thi 15 câu (C1+, `SE_THRESHOLD`) → S05/S06 → S12 + CSV. 11/11 defect `Verified`. Ảnh `C2_*.png` |
| **C3** | Ngân hàng câu hỏi | `≥ 250` câu `FINAL_APPROVED`, đủ lời giải, không lộ đáp án khi thi | `PASS` | Trên **Production** (`19/12/2026`): **`587/587` câu `FINAL_APPROVED`** sạch dữ liệu mẫu kiểm thử lộ đáp án (tập trung cốt lõi dải `A1–B2` theo SRS 4.6–4.7, kèm `4 PRE_A1` và `6 C1_PLUS` để trải đủ 6 bậc `Pre-A1`–`C1+`, `100%` có lời giải). Staging `12/12`: 611/611 câu; payload thi không lộ đáp án (`STU_027`) |
| **C4** | An toàn dữ liệu & kiểm toán | RBAC/IDOR ở server, argon2, OTP băm, rate-limit, audit, 0 secret | `PASS` | R-11 trên `44bd3d3`: 401 / 403 / IDOR 403 / 404 đồng nhất / EduZ 401 / endpoint lời giải rời 404 / 429 ở lần đăng nhập sai thứ 6. `r11_c4_security_44bd3d3.json`; `gitleaks 8.18.4` & `CodeQL` 0 cảnh báo (`testing/evidence/static-analysis/`). Ngoại lệ `DG-03`, `Q-04` |
| **C5** | Hồ sơ đồng bộ & minh chứng | Code ↔ SRS ↔ sơ đồ ↔ OpenAPI ↔ test ↔ AI log ↔ báo cáo tuần | `PASS` | Đã có xác nhận GVHD (Gate `G1`, `G2`); đồng bộ 4 sơ đồ (`AdaptivePlacementTest`, `h4_1_context`, `TLCN_ComponentDiagram`, `TLCN_DeploymentDiagram`) với `main`; lưu khảo sát làm sạch `N=36`, log phân tích tĩnh `#7` (`testing/evidence/static-analysis/`) và đối chiếu `AI_USAGE_LOG.md` đạt `408/408` (`100%`) xác thực tác giả & công cụ |

---

## 3. BẢNG ĐỐI CHIẾU 11 CHỈ SỐ ĐỊNH LƯỢNG (`M1–M11`)

| Mã | Chỉ số | Ngưỡng cam kết | Trạng thái (`19/12`) | Kết quả thực tế |
|---|---|---|---|---|
| **M1** | LCP 3 trang chính | `< 2,5 s` (p75) | `PASS` | **Đo trực tiếp trên Production (`19/12/2026`, `testing/evidence/m1-prod/`):** `/login` **`550,97 ms`**, `/student/dashboard` **`1.038,64 ms`**, trang làm bài `/take` **`787,54 ms`** (`3/3 < 2,5 s`; trước đó trên Staging `11/12`: `400` / `1.159` / `734 ms`) |
| **M2** | Độ trễ API CAT & EAP | API `< 300 ms` (p95); EAP `< 50 ms` | `PASS` | **Đo trực tiếp trên Production (`19/12/2026`, `20` lượt trong kỳ đo hiệu năng riêng đã đóng `CLOSED`):** `GET /next-item` **`p95 = 147,23 ms`** (avg `138,68 ms`); `POST /responses` **`p95 = 193,97 ms`** (avg `147,94 ms`); EAP `p95 = 0,148 ms` (benchmark trong repo; trước đó trên Staging `11/12`: `176,32` / `241,24 ms`) |
| **M3** | CI cuối & lỗi tồn đọng | 100% pass CI; 0 Blocker/Critical; 101 TC đã thực thi; 11/11 `Verified` | `PASS` | CI `main` xanh (`18/12`): BE **777/777** unit + **59/59** E2E (`0 skipped`, run `50256854995`), FE **393/393** unit + **6/6** Playwright (run `50256998199`, `0 error / 0 warning`). 11/11 defect `Verified`. UAT (101 TC): **101/101 `Pass`** |
| **M4** | Coverage 7 module lõi BE | Lines `≥ 70%` từng module | `PASS` | Artifact `50256854995` (`backend@e8c8b53`): tổng **80,33%**; thấp nhất `item-generation` **74,11%** (`48930929521` trên `44bd3d3`: `80,11%`) |
| **M5** | Uptime đo liên tục 72 h | `≥ 99%` trong cửa sổ ≥ 72 h | `PASS` | **UptimeRobot Production (`monitor ID 805044300` → `https://adaptiveplacementtest.id.vn/api/v1/ready`, mỗi 5 phút):** liên tục **`73,60 giờ`** (`3 ngày 1 giờ 36 phút`), **`100% Up`**, `0` sự cố, phản hồi TB `902 ms` (`testing/evidence/20261219-prod-perf/m5_uptimerobot_prod_72h_20261219.png`). Song song Staging (`805000908`): **`82,75 giờ`**, **`100% Up`**, TB `959 ms` |
| **M6** | Số câu TB đến khi dừng | `≤ 20` câu | `PASS` | Mô phỏng N=200: 17,91 câu; 5 phiên thật Staging: 13,80 câu; **35 phiên thật Production (`14–19/12`): 18,29 câu** (`Kỳ thi thử lần 1`: 17,80; `Kỳ thi thử lần 2`: 18,40; `Kỳ thi thử lần 3`: 18,53; min 15 – max 21; 20 phiên ghép cặp `TC2.7`: 18,10 câu) |
| **M7** | Tỉ lệ dừng `SE` & ca SRS 4.3 | `≥ 85%` `SE_THRESHOLD`; 3/3 ca + Outlier | `PASS` | Mô phỏng 98,5%; unit test CI pass; Staging 4/5 (`TIMEOUT` DEF-022). Production (`14–19/12`, **35 phiên thật qua 3 kỳ**): **`30/35` (`85,71%`, vượt ngưỡng `≥ 85%`) dừng `SE_THRESHOLD`** (SE cuối TB `0,4498`; riêng `Kỳ thi thử lần 3` đạt `14/15 = 93,33%`), **`5/35` dừng an toàn `ITEM_BANK_BOUNDARY`** (`0` phiên bỏ dở/lỗi) |
| **M8** | Phục hồi phiên & khóa `next-item` | 100% khôi phục; không cấp 2 câu | `PASS` | E2E recovery pass CI; 2 request đồng thời trả cùng `itemId` (11/12) |
| **M9** | Thời gian sinh lô AI | Trung vị `≤ 30 s` trên ≥ 3 lô `attempts = 1` | `PASS` | 4 lô `attempts = 1`: 7,88 / 4,65 / 6,90 / 21,97 s, trung vị 7,39 s. Ghi riêng: 2 lô retry (trung vị 64,99 s); 1 lô `FAILED` treo trạng thái `GENERATING` (`OBS-02`) |
| **M10** | Kiểm định kỹ thuật tầng `C1` (Cách 3) | `≥ 80%` trên ≥ 30 câu, ≥ 3 lô; `missing_g5 = 0` | `PASS` | 55/60 câu (6 lô) = 91,67%; `missing_g5 = 0`; 4 HARD `DUPLICATE_NEAR`, 1 G5 mismatch soft |
| **M11** | Độ phủ lời giải & độ trễ hồ sơ | 100%; p95 `< 500 ms` | `PASS` | Production **587/587 (`100%`)** lời giải (Staging 611/611); **đo trên Production (`19/12`, `50` lượt/API):** `placement-profiles/me` **`p95 = 139,19 ms`** (avg `110,05 ms`), `sessions/:id/result` **`p95 = 139,66 ms`** (avg `96,76 ms`) (Staging `11/12`: `251,46` / `116,99 ms`) |

---

## 4. ĐỐI CHIẾU SNAPSHOT CSDL PRODUCTION (`19/12/2026`) & VIỆC CÒN LẠI

- **Snapshot Production (`apt-production-postgres-1`, giao dịch `BEGIN READ ONLY; ... ROLLBACK;`, cập nhật `19/12/2026 00:15 UTC+7`):**
  - Ngân hàng câu hỏi: **`587` câu `FINAL_APPROVED`** (`567` `CLOTH Gold Pool (Seed)` + `10` `M9 Final 1 (Vocab A2)` + `10` `Seed bổ sung PRE_A1 & C1_PLUS (từ Staging)` gồm `4 PRE_A1`, `6 C1_PLUS` nạp ngày `18/12`), **`587/587` (`100%`) có lời giải**, **`0` câu dữ liệu giả `OBS-03`**.
  - Phiên thi thực tế trên Production: **`35 / 35` phiên `COMPLETED` (`100%`)** qua 3 kỳ: `Kỳ thi thử lần 1` (`10` phiên, `8/10` `SE_THRESHOLD`, TB `17,80` câu, TB `5,68` phút), `Kỳ thi thử lần 2` (`10` phiên, `8/10` `SE_THRESHOLD`, TB `18,40` câu, TB `4,23` phút), và `Kỳ thi thử lần 3` (`15` phiên ngày `18–19/12`, `14/15 = 93,33%` `SE_THRESHOLD`, TB `18,53` câu, TB `3,36` phút) — tổng đạt **`30/35` (`85,71%`) `SE_THRESHOLD`**, TB `18,29` câu, SE cuối TB `0,4498`. Chi tiết lưu tại `tracking/user-testing/prod_cat_convergence_20261219.md` (hồ sơ ghép cặp `N = 10` Đợt 1–2 giữ nguyên tại `tracking/user-testing/tc27_prod_query_20261217.md`).
- **Thực nghiệm người dùng `TC2.7` (đã hoàn tất Vòng 1 + cải tiến `I1–I5` + Vòng 2, đã đồng bộ Google Docs `17/12/2026`):** `N = 10` ghép cặp (`SV-01..SV-10`), hoàn thành `100%`, tỉ lệ dễ dàng tăng **`74,0% → 97,5%`**, điểm SUS tăng **`83,75 ± 6,26 → 85,00 ± 5,00`**, cảm nhận cải tiến **`4,50 / 5,00`**, thời gian làm bài trên DB giảm **`5,68 → 4,23` phút** (`tracking/user-testing/[TC2.7 - Vòng 1] Phiếu đánh giá trải nghiệm Hệ thống kiểm tra tiếng Anh thích ứng (APT) (Câu trả lời).xlsx`, `[TC2.7 - Vòng 2] Phiếu đánh giá sau cải tiến — Hệ thống kiểm tra tiếng Anh thích ứng (APT) (Câu trả lời).xlsx`, `BAO_CAO_THUC_NGHIEM_TC27.md`, `tc27_prod_query_20261217.md`).
- **Minh chứng kiểm tra trùng lặp luận văn (Minh chứng `#11` — đã hoàn tất ngày `22/12/2026`):** Phiếu báo kết quả kiểm tra đạo văn Turnitin qua Trung tâm Học liệu và Dạy học số HCM-UTE (mã `#DLC-SUB-1003`, Paper ID `3744058765`, tệp `Nhom06_BaoCao_TLCN.pdf`, tỷ lệ tương đồng toàn văn **`9,0%`** ≤ `20%` theo Mức 5 TC4). Đã chèn tại **Phụ lục I (`Hình I.1`)** của báo cáo Word/PDF và lưu bản gốc tại `testing/evidence/plagiarism/phieu_bao_ket_qua_1003_23110203.pdf`.
