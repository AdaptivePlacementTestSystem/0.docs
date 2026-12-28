# Bản cam kết sản phẩm cuối cùng & Bộ metric đánh giá (Bước 3 của Quy trình rubric)

> **GATE G1 — BẮT BUỘC:** Văn bản này phải được thống nhất và **ký bởi sinh viên + GVHD** theo quy trình rubric của Khoa.
>
> **Trạng thái hiện tại:** ✅ **Bản cam kết v2.1 chính thức (5 phân hệ, 5 cam kết `C1–C5`, 11 metric `M1–M11`), hai thành viên đã đồng thuận nội dung ngày `12/12/2026`** (Đăng soạn, Phương rà soát và đồng thuận ngày 12/12/2026). ✅ **Bản cam kết v2.1 đã được GVHD TS. Mai Anh Thơ xác nhận & khóa trực tuyến ngày `17/12/2026` trên cổng projects-fit.hcmute.edu.vn (Đề tài 314 — Đủ điều kiện chấm); bản ký giấy Mục 6 lưu kèm hồ sơ đóng cuốn nếu yêu cầu.** Bản **v2.4** (`28/12/2026`) chỉ cập nhật kết quả nghiệm thu cuối (`16/16 PASS`), giữ nguyên tiêu chí v2.1.
>
> - **Bản đầy đủ** (điều kiện đo, runbook R-00…R-12, số đo nghiệm thu kèm SHA): `tracking/20261212_CAM_KET_SAN_PHAM_VA_METRIC.md`.
> - **Bản cũ:** `_ARCHIVE_20261212/COMMITMENT_BASELINE_ban_20261210.md` và bản nháp v2.0 `_ARCHIVE_20261212/20261211_CAM_KET_SAN_PHAM_VA_METRIC_v2.0.md`.
>
> ℹ️ **Văn bản này độc lập với `tracking/AI_USAGE_LOG.md`.** Đây là cam kết về *phạm vi sản phẩm + KPI* cho đồ án Tiểu luận chuyên ngành.

---

## 1. Thông tin đề tài

- **Tên đề tài (theo phiếu đăng ký):** Xây dựng hệ thống chẩn đoán năng lực ngôn ngữ toàn diện cho sinh viên tích hợp trí tuệ nhân tạo tự thích ứng
- **Sinh viên thực hiện:**
  - Huỳnh Hoài Phương — MSSV: `23110289`
  - Phạm Trần Thiên Đăng — MSSV: `23110203`
- **GVHD:** `TS. Mai Anh Thơ`
- **GVPB:** `ThS. Vũ Đình Bảo`
- **Ngày bắt đầu thực hiện:** `2026-09-09` — Đề tài 314 (`15` tuần)
- **Ngày cập nhật đồng bộ bản cam kết:** `2026-12-28` (v2.4 — chỉ cập nhật kết quả nghiệm thu cuối, giữ nguyên tiêu chí v2.1; ngày hai thành viên đồng thuận nội dung v2.1: `2026-12-12`)
- **Ngày xác nhận cam kết:** `2026-12-17` — GVHD `TS. Mai Anh Thơ` đã xác nhận và khóa trực tuyến **bản cam kết v2.1** (5 phân hệ, 5 cam kết `C1–C5`, 11 metric `M1–M11`; hai thành viên đồng thuận ngày `12/12/2026`) trên cổng `projects-fit.hcmute.edu.vn` (Đề tài 314, trạng thái `"Đủ điều kiện chấm"`: Mục tiêu `23:27`, Phạm vi `23:29`, Bản cam kết sản phẩm & metric `23:30`); bản **v2.4** (`28/12/2026`) chỉ cập nhật kết quả nghiệm thu cuối (`16/16 PASS`), không thay đổi tiêu chí v2.1; bản ký giấy Mục 6 lưu kèm hồ sơ đóng cuốn nếu yêu cầu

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

Nghiệm thu cuối kỳ (cập nhật `28/12/2026`): baseline `main` `26–27/12/2026` — `0.docs@a252f2f` (PR `#91` ngày `27/12/2026`), `backend@251ef59`, `frontend@c7d9d25`, `shared-types@9d8c316` (`v3.1.0` tại `02962bd`); cả 4 repo `Public` từ `23/12/2026`. Ghi chú lịch sử: nghiệm thu Staging `12/12/2026` trên `BE@44bd3d3`, `FE@855b4e8` (docs `9e5cab3`), bằng chứng `testing/evidence/20261212-final-acceptance/`.

| Mã | Khía cạnh bàn giao | Tiêu chí nghiệm thu tối thiểu | Kết quả nghiệm thu (cập nhật 28/12/2026; lịch sử 12/12 giữ nguyên) | Trạng thái |
|---|---|---|---|---|
| **C1** | Môi trường vận hành | Staging HTTPS công khai (Docker Compose, Cloudflare Tunnel, PostgreSQL 16, Redis 7); CI tự build, test, đóng gói, deploy | `main` `26/12/2026`: BE `pipeline` `51961492471` ✅ + `CodeQL` `51961492592` ✅, FE `pipeline` `51961447048` ✅ + `CodeQL` `51961447052` ✅; rollback Production `49612369441`/`49612653000` ✅; UptimeRobot Production `73,60h` (`100% Up`, `0` sự cố, `902 ms` TB) & Staging `82,75h` (`100% Up`). Đo lại Production `28/12/2026` (`testing/evidence/20261228-prod-perf/`): `/api/v1/health` 200 (`0,26 s`), `/api/v1/ready` 200 (`0,34 s`, `database: up`, `redis: up`, uptime `~43,4h` khớp deploy `26/12`). Lịch sử `12/12`: CI xanh BE `48930929521`, FE `48931041064`; deploy `48935275284`/`48935278751`; `/health` 200, `/ready` 200 (db up, redis up) | `PASS` |
| **C2** | Mức độ hoàn thiện chức năng | 100% năm phân hệ cho 3 vai trò; luồng đầu–cuối lô AI → C1 → giao A/B → duyệt → C3 → import → kỳ thi → thi CAT → kết quả/báo cáo; 0 Blocker/Critical | Luồng đầu–cuối chạy thật trên lô `M9 Final 1`; UAT Đợt 1 `101/101 PASS` (`12–13/12/2026`, `11` lỗi) + UAT Đợt 2 `114/114 PASS` (`26/12/2026`, `312` tệp minh chứng `testing/evidence/20261226-round2/`, `24` lỗi Đợt 2 `#59..#75, #78, #80..#85`); tổng `35/35` defect `Verified` (`32/32` GitHub Issues + `3` tiền-GitHub `DEF-001..003`); `0` Blocker/Critical mở; `Kỳ thi thử lần 3` (`15` phiên) do `15` sinh viên ngoài nhóm thực hiện | `PASS` |
| **C3** | Ngân hàng câu hỏi | ≥ 250 câu `FINAL_APPROVED` (`b ∈ [-4,+4]`, phủ `PRE_A1`–`C1_PLUS`), mỗi câu có lời giải; CAT chỉ chọn `FINAL_APPROVED`; payload lúc thi không lộ đáp án | Production (`587/587` câu `FINAL_APPROVED` sạch, `0` `OBS-03`, `587/587` có lời giải, đủ 6 mức CEFR, gồm `4 PRE_A1` + `6 C1_PLUS`); Staging lịch sử `611` câu `FINAL_APPROVED`, `611/611` có lời giải; payload thi không lộ đáp án (`STU_027`) | `PASS` |
| **C4** | An toàn dữ liệu & kiểm toán | RBAC + quyền sở hữu ở server, argon2, OTP băm, rate-limit, M2M fail-closed, audit `item_review_events`; 0 secret | R-11 trên `44bd3d3`: 401/403/IDOR 403/404 đồng nhất/EduZ 401/429; `CodeQL` `main` `26/12/2026` (`51961492592`/`51961447052`) `0` alerts; `gitleaks 8.18.4` `0` secret. Ngoại lệ `DG-03`, `Q-04` | `PASS` |
| **C5** | Hồ sơ đồng bộ & minh chứng | Code ↔ SRS ↔ sơ đồ ↔ OpenAPI ↔ test ↔ `AI_USAGE_LOG` ↔ báo cáo tuần; số liệu kèm SHA | Đủ **`7` loại sơ đồ** (Use Case `30` UC, Ngữ cảnh + ERD, Class `47` lớp, `15` Sequence `SD_01–SD_15`, Component, Deployment, Sơ đồ kiến trúc API `88` paths / `97` operations / `18` controllers / `9` routes `src/app/api/`); `15/15` tuần đã duyệt (`Tuan-01` → `Tuan-15`, Tuần 15 duyệt `27/12/2026`); Gate `G1` xác nhận & khóa bản cam kết **v2.1** ngày `17/12/2026` bởi GVHD `TS. Mai Anh Thơ` trên cổng `projects-fit.hcmute.edu.vn` (Đề tài 314; bản **v2.4** `28/12/2026` chỉ cập nhật kết quả nghiệm thu cuối, giữ nguyên tiêu chí v2.1); CI `main` `26/12/2026` (BE `51961492471`/`51961492592`, FE `51961447048`/`51961447052`); `436` phiên AI log (`09/09–28/12/2026`, `100%` xác thực tác giả, `313/436 = 71,8%` gắn mã commit/PR, `33` lỗi AI đã phát hiện & sửa; mốc đóng băng `26/12`: `435` phiên, `312/435 = 71,7%`) | `PASS` |

---

## 4. Bộ 11 chỉ số đo lường định lượng (`M1–M11`)

| Mã | Chỉ số | Ngưỡng cam kết | Số đo nghiệm thu | Trạng thái |
|---|---|---|---|---|
| **M1** | LCP 3 trang chính | p75 `< 2,5 s` (Lighthouse desktop, 1 lần làm nóng + 5 lần đo) | Production `28/12/2026` (Lighthouse Desktop R-01, 1 làm nóng + 5 lần đo, `0` retry; `testing/evidence/20261228-prod-perf/`, `testing/evidence/m1-prod-20261228/`): `/login` p75 `401,62 ms` (Score 100); `/student/dashboard` p75 `1.024,99 ms` (Score 98–99); `/student/exams/<roundId>/take` p75 `811,34 ms` (Score 99–100) (3/3 `< 2,5 s`; Production `19/12/2026`: 550,97 / 1.038,64 / 787,54 ms; lịch sử Staging `11/12`: 400 / 1.159 / 734 ms) | `PASS` |
| **M2** | Độ trễ API CAT & EAP | API p95 `< 300 ms`; EAP `< 50 ms` | Production `28/12/2026` (kỳ thi đo riêng `a0561dd6-f66c-4ca7-9c19-59035114eeeb`, 18 câu, đóng `CLOSED` ngay sau đo; `testing/evidence/20261228-prod-perf/`): `GET /next-item` p95 `126,12 ms` (avg `99,42 ms`); `POST /responses` p95 `141,78 ms` (avg `111,39 ms`); EAP benchmark `backend@251ef59` (`1.000 × 25`): p95 `0,163 ms` (avg `0,105 ms`, p50 `0,093 ms`) (Production `19/12/2026`: 147,23 / 193,97 / 0,148 ms; lịch sử Staging `11/12`: 176,32 / 241,24 ms) | `PASS` |
| **M3** | Test tự động & lỗi tồn đọng | 100% pass CI cuối (`0 skipped` E2E BE); 0 Blocker/Critical; 101 TC đã thực thi; 11/11 defect `Verified` | CI `main` `26/12/2026`: BE `840/840` unit (`129` tệp) + `59/59` E2E (`20` tệp) (`51961492471`); FE `425/425` unit (`54` tệp) + `6/6` Playwright (`51961447048`); `1.330` test tự động; UAT Đợt 1 `101/101 PASS` (`12–13/12`) + Đợt 2 `114/114 PASS` (`26/12`, `312` tệp minh chứng); `35/35` defect `Verified` (`32/32` GitHub Issues + `3` tiền-GitHub `DEF-001..003`); `0` Blocker/Critical mở | `PASS` |
| **M4** | Coverage module lõi BE | Lines `≥ 70%` cho từng module trong 7 module lõi (từ `lcov.info` CI) | CI `main` `26/12/2026`: BE `83,89%` (13 module) / `82,07%` (245 tệp), thấp nhất `item-generation` `74,49%`; 7/7 module lõi `≥ 70%`; FE `73,87%` Lines (`51961492471` / `51961447048`) | `PASS` |
| **M5** | Uptime Staging | `≥ 99%` trong cửa sổ 72 h liên tục, probe 5 phút vào `/api/v1/ready` | UptimeRobot Production (`805044300`): `73,60h`, `100% Up`, `0` sự cố, `902 ms` TB (`m5_uptimerobot_prod_72h_20261219.png`); Staging (`805000908`): `82,75h`, `100% Up`, `959 ms` TB | `PASS` |
| **M6** | Số câu trung bình đến khi dừng | `≤ 20` câu (tối đa 25) | Mô phỏng N=200: 17,91 câu; Staging lịch sử 13,80 câu (5 phiên); Production `35/35` phiên thật: `18,29` câu TB (`Kỳ thi thử lần 3`: `15` phiên do `15` sinh viên ngoài nhóm thực hiện, `18,53` câu) | `PASS` |
| **M7** | Hội tụ `SE < 0.45` & ca SRS 4.3 / Outlier | `≥ 85%` phiên dừng `SE_THRESHOLD`; pass 3/3 ca SRS 4.3 và các ca Outlier | Mô phỏng 98,5%; unit test CI pass; Staging lịch sử 4/5 (`TIMEOUT` DEF-022); Production `35/35` phiên `COMPLETED`: `30/35 = 85,71%` `SE_THRESHOLD` (SE TB `0,4498`), `5/35` `ITEM_BANK_BOUNDARY`, `0` bỏ dở; `Kỳ thi thử lần 3` (`15` phiên, `15` sinh viên ngoài nhóm) `14/15 = 93,33%` | `PASS` |
| **M8** | Phục hồi Redis & khóa `next-item` | 100% khôi phục; không cấp 2 câu khác nhau khi gọi đồng thời | E2E recovery pass CI; 2 request đồng thời trả cùng `itemId` | `PASS` |
| **M9** | Thời gian sinh lô AI | Lô 10 câu, trung vị `≤ 30 s` trên ≥ 3 lô `attempts = 1`; lô retry/`FAILED` do `503` ghi riêng | 4 lô `attempts = 1`, trung vị 7,39 s; lô `attempts > 1`: 2 lô, trung vị 64,99 s | `PASS` |
| **M10** | Kiểm định kỹ thuật tự động tầng `C1` (Cách 3) | `≥ 80%` câu hợp lệ schema + không bị loại cứng T1/T2 + `G5 PASS`, trên ≥ 30 câu từ ≥ 3 lô; `missing_g5 = 0` | 55/60 câu (6 lô) = 91,67%; `missing_g5 = 0` | `PASS` |
| **M11** | Độ phủ lời giải & độ trễ hồ sơ | 100% câu `FINAL_APPROVED` có lời giải; p95 `< 500 ms` | Production `28/12/2026`: `587/587` (`100%`) câu `FINAL_APPROVED` có lời giải (tái xác nhận qua API); `placement-profiles/me` p95 `107,48 ms` (avg `92,71 ms`); `sessions/:id/result` p95 `98,33 ms` (avg `86,59 ms`) (`50` lượt/API; `testing/evidence/20261228-prod-perf/`). Lịch sử Production `19/12/2026`: `placement-profiles/me` p95 `139,19 ms`; `result` p95 `139,66 ms`; Staging `11/12`: 251,46 / 116,99 ms | `PASS` |

**Tổng hợp:** 16 PASS (C1–C5, M1–M11); 0 PARTIAL; 0 BLOCKED; 0 FAIL.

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
| 2026-12-28 | **v2.4 (nghiệm thu cuối — chỉ cập nhật kết quả, giữ nguyên tiêu chí v2.1)** | Điền MSSV, GVHD `TS. Mai Anh Thơ`, GVPB `ThS. Vũ Đình Bảo`, ngày bắt đầu `2026-09-09` (Đề tài 314, 15 tuần); Gate `G1` xác nhận & khóa trực tuyến **bản cam kết v2.1** ngày `17/12/2026` trên `projects-fit.hcmute.edu.vn` (`"Đủ điều kiện chấm"`); `G2` `15/15` tuần đã duyệt (Tuần 15 `27/12/2026`); cập nhật `C5`/`M5` → `PASS` cùng số liệu baseline `main` `26–27/12/2026` (`backend@251ef59`, `frontend@c7d9d25`, `0.docs@a252f2f`, `shared-types@9d8c316` `v3.1.0`), UAT Đợt 2 `114/114 PASS` (`312` tệp minh chứng), `35/35` defect `Verified`; tổng `16 PASS`, `0 PARTIAL`; đo lại Production ngày `28/12/2026` cho `C1` (`/health` 200 `0,26 s`, `/ready` 200 `0,34 s`), `M1` (p75 `401,62 / 1.024,99 / 811,34 ms`), `M2` (`next-item` p95 `126,12 ms`, `responses` p95 `141,78 ms`, EAP p95 `0,163 ms`), `M11` (`placement-profiles/me` p95 `107,48 ms`, `result` p95 `98,33 ms`) và tái xác nhận `C3 = 587` `FINAL_APPROVED` (`testing/evidence/20261228-prod-perf/`, `testing/evidence/m1-prod-20261228/`) | file này + `testing/BAO_CAO_NGHIEM_THU_CAM_KET.md` v2.4 |
