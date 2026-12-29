# Dashboard tracking — cập nhật hàng tuần

> Ngưỡng lấy từ Mục 5 (Bộ metric đo lường) của rubric. Cập nhật cột "Hiện tại" mỗi tuần khi có số liệu mới (thủ công hoặc nhờ Claude Code cập nhật khi được hỏi "cập nhật tracking").

Lần cập nhật gần nhất: 2026-12-28 — đồng bộ nghiệm thu cuối theo baseline `main` `26–27/12/2026` (`0.docs@a252f2f` PR `#91`, `backend@251ef59`, `frontend@c7d9d25`, `shared-types@9d8c316` `v3.1.0`), UAT Đợt 2 `114/114 PASS` (`312` tệp minh chứng `testing/evidence/20261226-round2/`), tổng `35/35` defect `Verified` (`32/32` GitHub Issues + `3` tiền-GitHub `DEF-001..003`), `0` Blocker/Critical mở, `16/16 PASS` (`BAO_CAO_NGHIEM_THU_CAM_KET.md` v2.4), Gate `G1` xác nhận & khóa bản cam kết **v2.1** ngày `17/12/2026` bởi GVHD `TS. Mai Anh Thơ` trên `projects-fit.hcmute.edu.vn` (Đề tài 314; bản **v2.4** `28/12/2026` chỉ cập nhật kết quả nghiệm thu cuối `16/16 PASS`, giữ nguyên tiêu chí v2.1), Gate `G2` `15/15` tuần đã duyệt (Tuần 15 `27/12/2026`), `7` loại sơ đồ (thêm Sơ đồ kiến trúc API), `436` phiên AI log (`09/09–28/12/2026`, `100%` xác thực tác giả, `313/436 = 71,8%` gắn mã commit/PR, `33` lỗi AI; mốc đóng băng `26/12`: `435` phiên, `312/435 = 71,7%`), CI `main` `26/12` (BE `840/840` unit + `59/59` E2E, FE `425/425` unit + `6/6` Playwright, coverage BE `83,89%`/`82,07%`, FE `73,87%`), đo lại Production `28/12/2026` (`C1`/`M1`/`M2`/`M11` + tái xác nhận `C3 = 587`, `testing/evidence/20261228-prod-perf/`, `testing/evidence/m1-prod-20261228/`), `1.330` test tự động (`92,11%` theo Đợt 2 / `86,08%` gộp 2 đợt), `143/144 = 99,3%` PR có review và `13/15 = 86,67%` tuần có commit. Trước đó (2026-12-22) — bổ sung Minh chứng `#11` kiểm tra đạo văn Turnitin (**`9,0%`** ≤ `20%`, `#DLC-SUB-1003`, Paper ID `3744058765`, lưu tại `testing/evidence/plagiarism/phieu_bao_ket_qua_1003_23110203.pdf` và `Phụ lục I — Hình I.1`). Trước đó (2026-12-19, Tuần 14) — hoàn tất làm sạch khảo sát (`N=36`, loại `R05`/`R22`), xác nhận GVHD cho `G1`/`G2`, xuất bằng chứng phân tích tĩnh/bảo mật `#7` (`testing/evidence/static-analysis/`), đồng bộ 4 sơ đồ với mã nguồn `main`, kiểm chứng rollback Production (`49612369441`/`49612653000`), bổ sung 10 câu sạch `PRE_A1`/`C1_PLUS` nâng Production DB lên **`587/587` câu `FINAL_APPROVED`** (tập trung cốt lõi `A1–B2` theo SRS, trải đủ 6 bậc, sạch `0` `OBS-03`), lưu ảnh UptimeRobot Production `805044300` (**`73,60h`**, `100% Up`, `0` sự cố, `902 ms` TB; song song Staging `82,75h`), chạy đo trực tiếp `M1`/`M2`/`M11` trên Production (`testing/evidence/m1-prod/`, `20261219-prod-perf/`), hoàn tất 2 vòng thực nghiệm `TC2.7` (`N=10` ghép cặp, SUS `83,75 → 85,00`, dễ dàng `74,0% → 97,5%`, `20/20` phiên Đợt 1–2) và mở rộng `Kỳ thi thử lần 3` nâng tổng thực tế Production lên **`35/35` phiên `COMPLETED`** (**`30/35 = 85,71%` `SE_THRESHOLD`**, đạt ngưỡng `≥ 85%` của `M7`, chi tiết tại `tracking/user-testing/prod_cat_convergence_20261219.md`). Chỉ ghi số liệu đã có nguồn trong repo; mục chưa đo để `N/A`/"chưa đo" (quy tắc 6 `CLAUDE.md`).

## TC1 — Tính thực tiễn

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| Số bên liên quan đã khảo sát/phỏng vấn | ≥1 | ≥2 | ≥3 (hoặc ≥30 phiếu) | **36** phiếu SV hợp lệ sau làm sạch từ 38 phản hồi thô (loại `R05` bỏ dở & `R22` sai vai trò, ẩn danh `KS-01..KS-36`): `23` SV đã thi thử, `13` SV chưa thi (`tracking/survey/KHAO_SAT_SinhVien_DaLamSach_N36.xlsx`, `khao_sat_sinh_vien_n36_anonymized.csv`) |
| Số giải pháp hiện có đã so sánh | ≥1 | ≥2 | ≥3 | 4 (`requirements/SO_SANH_GIAI_PHAP_HIEN_CO.md`, PR `0.docs#34`) |
| Số KPI định lượng đã chốt (Bước 3) | 1 | ≥3 | ≥5 | 11 KPI `M1–M11` trong bản cam kết **v2.1** chính thức (hai thành viên đồng thuận `12/12/2026`, GVHD xác nhận & khóa `17/12/2026`; `COMMITMENT_BASELINE.md` **v2.4** `28/12/2026` chỉ cập nhật kết quả nghiệm thu cuối, giữ nguyên tiêu chí v2.1); **11/11 KPI `PASS`** (tổng **`16/16 PASS`**; Gate `G1` xác nhận `17/12/2026` bởi GVHD `TS. Mai Anh Thơ` trên cổng `projects-fit.hcmute.edu.vn`, Đề tài 314 — `"Đủ điều kiện chấm"`) |

## TC2.1 — Phân tích & thiết kế

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| Tỉ lệ user story có acceptance criteria | ≥50% | ≥80% | 100% | **100%** (`30/30` đặc tả Use Case có tiền/hậu điều kiện & tiêu chí chấp nhận, ánh xạ `101` test case trong `testing/cases/*.yaml` và `SRS_TLCN_v3.0`) |
| Số loại sơ đồ thiết kế | ≥2 | ≥3 | ≥4 | **7** loại hoàn chỉnh (Use Case `30` UC phạm vi TL, Ngữ cảnh + ERD rút gọn, Class `47` lớp `.puml`/`.mmd`/`.drawio.xml`, `15` Sequence `SD_01–SD_15`, Component, Deployment và Sơ đồ kiến trúc API `88` paths / `97` operations / `18` controllers / `9` routes `src/app/api/` — lưu tại `design/`, đồng bộ `main` `26/12/2026`) |
| Số NFR định lượng | ≥1 | ≥3 | ≥5 | 5+ (đã đủ, xem SRS Mục XV & KPI `M1–M11`) |
| Tỉ lệ sơ đồ khớp mã nguồn (đối chiếu ngẫu nhiên) | ≥60% | ≥80% | 100% | **100%** sau đồng bộ `16/12`: Use Case loại 5 UC `[KL]` giữ 30 UC TL (`design/usecase/draw_usecase.py`); Context bỏ `EduZ` (`design/context-erd/`); Component bỏ `EduZ` & thêm `(exam)`; Deployment đổi `Better Stack` → `UptimeRobot` & bỏ `EduZ` (`design/component-deployment/`) |

## TC2.2 — Hoàn thiện sản phẩm

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| Tỉ lệ chức năng cốt lõi hoạt động | ≥70% | ≥85% | 100% | Luồng đầu–cuối của 5/5 phân hệ chạy thật trên Staging ngày 12/12 (`C2` `PASS`); UAT Đợt 1 `101/101 PASS` (`12–13/12/2026`, `11` lỗi) + UAT Đợt 2 `114/114 PASS` (`26/12/2026`, chạy bù `29/12/2026` cho `STU_028`, `STU_030`, `testing/output/TLCN_TestCases_Round2.xlsx`, `315` tệp minh chứng `testing/evidence/20261226-round2/`, `24` lỗi Đợt 2 `#59..#75, #78, #80..#85`) |
| Số lỗi chặn khi demo | ≤2 | ≤1 | 0 | **0** (Production DB sạch `0` câu `OBS-03`, `35/35` defect `Verified`, `0` Blocker/Critical mở, diễn tập demo không lỗi chặn) |
| Môi trường đang chạy | Local | Staging công khai | Production có người dùng thật | Production (đo lại `28/12/2026`: `main` `26/12/2026` `backend@251ef59`, `frontend@c7d9d25`, `/api/v1/health` 200 `0,26 s`, `/api/v1/ready` 200 `0,34 s`, uptime `~43,4h`; ngân hàng `587/587` sạch `OBS-03`, tái xác nhận `C3 = 587` qua API; UptimeRobot `73,60h` `100% Up`; `M1` p75 `/login` `401,62 ms` / `/student/dashboard` `1.024,99 ms` / `/take` `811,34 ms` Score 98–100, `M2` `next-item` p95 `126,12 ms` / `responses` p95 `141,78 ms` / EAP p95 `0,163 ms`, `M11` hồ sơ `107,48 ms` / kết quả `98,33 ms` — `testing/evidence/20261228-prod-perf/`, `testing/evidence/m1-prod-20261228/`) & Staging công khai (`https://staging.adaptiveplacementtest.id.vn`, Cloudflare Tunnel, `/health` và `/ready` 200, UptimeRobot `82,75h` `100% Up`) |
| Tỉ lệ khối lượng vs cam kết Bước 3 | ≥70% | ≥90% | ≥100% | **16/16** hạng mục cam kết `PASS` (**100%**), 0 `PARTIAL`, 0 `FAIL` (`BAO_CAO_NGHIEM_THU_CAM_KET.md` v2.4, cập nhật `28/12/2026`) |

## TC2.3 — Làm chủ AI

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| AI Usage Log | Có, sơ lược | Đủ các mục | Đủ + đối chiếu commit | **`436` phiên nhật ký chính** (`09/09 – 28/12/2026`, **`100%` xác thực tác giả**; **`313/436 = 71,8%`** dòng gắn mã commit/PR; cập nhật `28/12/2026`; mốc đóng băng `26/12`: `435` phiên, `312/435 = 71,7%`); (Gate `G4` đạt) |
| Tỉ lệ vị trí AI-code giải thích đúng (vấn đáp thử) | ≥60% | ≥80% | 100% | chưa đo (chờ vấn đáp trước hội đồng) |
| Số lỗi AI đã phát hiện & sửa | ≥1 | ≥3 | ≥5 kèm phân tích | **33** lỗi AI đã phát hiện & sửa, kèm phân tích nguyên nhân/cách phát hiện/commit sửa trong `AI_USAGE_LOG.md` |

## TC2.4 — Chất lượng mã nguồn

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| Lỗi lint / 1000 dòng | ≤20 | ≤5 | 0 | **0 error / 0 warning** ở cả 2 repo (`main` `26/12/2026`): BE `oxlint` 0/0 trên `408` tệp (`backend@251ef59` run `51961492471`); FE `eslint` 0/0 (`frontend@c7d9d25` run `51961447048`) |
| Issue Blocker/Critical | ≤5 | ≤2 | 0 | **0** (`CodeQL` `main` `26/12/2026`: BE `51961492592` & FE `51961447052` đạt `0` open alerts; `gitleaks 8.18.4` `0` secret; bằng chứng `testing/evidence/20261226-main-ci/`) |
| Trùng lặp mã | ≤10% | ≤5% | ≤3% | BE: **`2,92%`** (`jscpd`, `backend@251ef59` run `51961492471`); FE: **`2,35%`** (`jscpd`, `frontend@c7d9d25` run `51961447048`) — đều ≤ 3% |
| Tỉ lệ tuần có commit | ≥50% | ≥75% | ≥90% | **`13/15 = 86,67%`** tuần có commit từ tuần 3 đến tuần 15 (`0.docs` commit đầu `02/10/2026`; giữ nguyên lịch sử thật, không viết lại Git) |
| Tỉ lệ PR có review | ≥30% | ≥60% | ≥90% | **`143/144 = 99,3%`** trên 4 repo (`backend` `46/46`, `frontend` `40/40`, `0.docs` `55/55` = **`141/141 = 100%`** trên 3 repo chính; `shared-types` `2/3` vì PR `#2` không có review; `70` Đăng / `74` Phương) |
| Secret lộ | ≤2 | ≤1 | 0 | **0** (`gitleaks 8.18.4` không phát hiện secret trên cả BE & FE `main` `26/12/2026`; lưu log tại `testing/evidence/20261226-main-ci/`) |

## TC2.5 — Kiểm thử

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| Coverage module core | ≥30% | ≥50% | ≥70% | Artifact CI `main` `26/12/2026` run `51961492471` (`backend@251ef59`): BE **`83,89%`** (13 module) / **`82,07%`** (245 tệp), 7/7 module lõi ≥ 70% Lines, thấp nhất `item-generation` **`74,49%`**; FE **`73,87%`** Lines (`frontend@c7d9d25`, run `51961447048`) |
| Tỉ lệ test tự động hóa | ≥20% | ≥50% | ≥70% | **`92,11%`** (`1.330/1.444` theo Đợt 2) hoặc **`86,08%`** (`1.330/1.545` gộp cả 2 đợt); `1.330` test tự động = `840` BE unit + `59` BE E2E + `425` FE unit + `6` Playwright |
| Tỉ lệ test pass (CI cuối) | ≥80% | ≥95% | 100% | **100%** trên CI `main` `26/12/2026`: BE **`129` tệp / `840` unit** + **`59/59` E2E** (`20` tệp, `0 skipped`, run `51961492471`); FE **`54` tệp / `425` unit** + **`6/6` Playwright** (run `51961447048`); UAT Đợt 1 **`101/101 Pass`** + Đợt 2 **`114/114 Pass`** |
| Defect Critical/Blocker còn tồn | ≤3 | ≤1 | 0 | **0** (`testing/DEFECT_LOG.md`: **`35/35` defect `Verified`** = `11` Đợt 1 + `24` Đợt 2; `32/32` GitHub Issues + `3` tiền-GitHub `DEF-001..003`; `0` Blocker/Critical mở; `OBS-03` `0` câu trên Production) |
| Số tầng kiểm thử | ≥1 | ≥2 | ≥4 | **4**: unit (BE/FE), integration/E2E BE trên Postgres + Redis thật trong CI, Playwright E2E FE trong CI, UAT thủ công trên Staging |

## TC2.6 — CI/CD

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| Số chặng pipeline | ≥2 | ≥4 | ≥6 | **5–6** chặng: `security`, `build-test`, `package`, `deploy-staging` (`workflow_dispatch`), `deploy-production` (auto on `main`) + `rollback.yml` (đã diễn tập chạy thật trên Production `49612369441`/`49612653000`) |
| Build xanh | ≥60% | ≥80% | ≥90% | Tỉ lệ pass gộp **`221/259 = 85,3%`** trên toàn bộ lượt `pipeline.yml` đến `26/12/2026` (`backend` `117/143 = 81,8%`, `frontend` `104/116 = 89,7%`), phân tách: nhánh tích hợp `develop` **`73/74 = 98,6%`** (`backend` `38/39 = 97,4%`, `frontend` `35/35 = 100%` — đều `≥ 90%`); nhánh `main` **`11/13 = 84,6%`** (`backend` `6/7`, trung vị `5,5 phút`; `frontend` `5/6`, trung vị `5,1 phút`; lượt phát hành cuối `26/12` xanh `100%`); nhánh PR **`111/142 = 78,2%`** (`backend` `60/82`, `frontend` `51/60` — phản ánh vai trò chặn lỗi trước merge) |
| Số lần deploy tự động | ≥1 | ≥5 | ≥10 | Staging deploy qua `workflow_dispatch` (do VPS 2 GB RAM, tránh nghẽn đồng thời) + Production auto-deploy on `main` (3 lượt `1 BE + 2 FE`); kết hợp tổng lượt deploy CI > 10 |
| Thời gian commit→staging | ≤60' | ≤30' | ≤15' | `< 10'` cho chu kỳ build + đóng gói GHCR + deploy (`48935275284`/`48935278751`), đo UptimeRobot 5 phút/lần: Production **`73,60 giờ` (`100% Up`, `0` sự cố, `m5_uptimerobot_prod_72h_20261219.png`)**, Staging **`82,75 giờ` (`100% Up`, `m5_uptimerobot_staging_72h_20261216.png`)**; Prod trung vị `5,5 phút` (BE) / `5,1 phút` (FE) |

## Quy trình thực hiện (điều kiện dự bảo vệ — không phải TC nhưng là gate)

> Chi tiết cách viết/xác nhận báo cáo tuần: xem `tracking/HUONG_DAN_BAO_CAO_TUAN.md`.

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| Tần suất báo cáo tiến độ (số lần báo cáo có xác nhận GVHD ÷ số tuần) | ≥0,5 lần/tuần | ≥0,8 lần/tuần | ≥1,0 lần/tuần | Có `weekly-log/Tuan-01` → `Tuan-15` (**`15/15` tuần** đã đạt trạng thái `"Đã duyệt"` trên cổng `projects-fit.hcmute.edu.vn`, Tuần 15 duyệt `27/12/2026`; Gate `G2` đạt ✅) |
| Chốt sản phẩm cuối + metric trước mốc 50% thời gian | — | — | Điều kiện bắt buộc (gate G1) | ✅ Bản cam kết **v2.1** (5 phân hệ, 5 cam kết `C1–C5`, 11 metric `M1–M11`; hai thành viên đồng thuận `12/12/2026`) đã được GVHD `TS. Mai Anh Thơ` xác nhận & khóa trực tuyến ngày `17/12/2026` trên cổng `projects-fit.hcmute.edu.vn` (Đề tài 314 — `"Đủ điều kiện chấm"`); bản **v2.4** (`28/12/2026`, `COMMITMENT_BASELINE.md`) chỉ cập nhật kết quả nghiệm thu cuối (`16/16 PASS`), giữ nguyên tiêu chí v2.1 |

## TC2.7 — Thực nghiệm người dùng

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| Số người dùng thật | ≥3 | ≥5 | ≥10 | **10** sinh viên thật ngoài nhóm, đa ngành ghép cặp đủ cả 2 vòng (`SV-01..SV-10`: `[TC2.7 - Vòng 1] Phiếu đánh giá trải nghiệm Hệ thống kiểm tra tiếng Anh thích ứng (APT) (Câu trả lời).xlsx`, `[TC2.7 - Vòng 2] Phiếu đánh giá sau cải tiến — Hệ thống kiểm tra tiếng Anh thích ứng (APT) (Câu trả lời).xlsx`) |
| Task success rate | ≥60% | ≥80% | ≥90% | Vòng 1: **100,0%** (`50/50`; dễ dàng `74,0%`); Vòng 2: **100,0%** (`40/40`; dễ dàng tăng lên **`97,5%`**, `+23,5 điểm %` — thất bại `0%`) |
| SUS score | ≥55 | ≥68 | ≥80 | Vòng 1: **`83,75 ± 6,26`**; Vòng 2: **`85,00 ± 5,00`** (`+1,25`, trung vị `85,00`, `7/10` tăng điểm); cảm nhận cải tiến `4,50/5` |
| Vòng cải tiến có đo lại trước-sau | 0 | ≥1 (chưa đo lại) | ≥1 có so sánh | **Đã đo lại xong (PA-1, `16/12/2026`)**: Vòng 1 → 5 cải tiến `I1–I5` (`frontend#29`, `#30`) → Vòng 2 (`BAO_CAO_THUC_NGHIEM_TC27.md`) & đối chiếu `20/20` phiên ghép cặp Đợt 1–2 (`tc27_prod_query_20261217.md`, TB `18,10` câu, thời gian `5,68 → 4,23` phút; Gate `G7` đạt ✅). Sau khi bổ sung 10 câu biên sạch `PRE_A1`/`C1_PLUS` (`4 PRE_A1`, `6 C1_PLUS`) lên `587/587` câu và chạy thêm `Kỳ thi thử lần 3` (`15` phiên, `18–19/12/2026`, `14/15 = 93,33%` `SE_THRESHOLD`) do **`15` sinh viên ngoài nhóm** thực hiện, tổng Production đạt **`35/35` phiên `COMPLETED`** với **`30/35 = 85,71%` dừng `SE_THRESHOLD`** (TB `18,29` câu, SE TB `0,4498`; `tracking/user-testing/prod_cat_convergence_20261219.md`). `Kỳ thi thử lần 3` tách biệt với `20` phiên ghép cặp TC2.7 UX (`N = 10`, Vòng 1–2) |

## TC4 — Báo cáo & trình bày

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| Tỉ lệ tương đồng / đạo văn (Turnitin) | — | — | ≤20% | **`9,0%`** (`22/12/2026`, mã `#DLC-SUB-1003`, Paper ID `3744058765`, tệp `Nhom06_BaoCao_TLCN.pdf`, lưu tại `testing/evidence/plagiarism/phieu_bao_ket_qua_1003_23110203.pdf` và `Phụ lục I — Hình I.1`) |
| Tài liệu tham khảo ngoại ngữ | — | — | ≥50% | **`22/24` (`91,7%`)** có gắn nhãn `[Ngoại ngữ]` trong báo cáo |


### Kết quả kiểm thử local 28/11/2026

BE nhánh `feat/admin-ai-review` `9c9f59d`: 411/411 unit, E2E tuần tự 58/58; Lines/Branch theo module: cat-engine 86,02/61,67%; test-session 56,88/34,56%; exam-round 41,15/36,87%; item-generation 59,87/54,61%; auth 52,40/37,24%; user-admin 98,16/91,89%; user-import 89,54/75,76%; reporting 62,18/41,67%. FE `3b8f667`: 292/292 unit; Lines 65,25%, Branch 59,06%. Đây là số đo local, không thay cho CI; FE kiểm tra kiểu API chưa đạt.

### Kết quả kiểm thử local 02/12/2026 (sau W1 & W3 Admin)

BE nhánh `fix/admin-gemini-model` (chưa commit sau `@976038a`): **94/94 file, 497/497 unit tests PASS**; tổng Lines **69,13%** / Statements **67,92%** / Branches **56,31%** (`lint` 0 lỗi, `typecheck` 0 lỗi). Lines theo module: `user-admin` **98,2%**, `reporting` **91,9%**, `mail` **91,2%**, `user-import` **89,0%**, `cat-engine` **86,0%**, `llm-gateway` **83,0%**, `exam-round` **77,7%** (tăng từ 40,2%), `item-generation` **73,0%** (tăng từ 63,9%), `item-bank` 66,9%, `test-session` 59,4%, `auth` 50,3%. Số đo local, chờ chạy CI sau khi commit/PR.

### Bộ test case và defect (cập nhật 13/12/2026)

`testing/cases/*.yaml`: **101 TC** (Admin 35, Auth 13, Student 28, Teacher 25) → `testing/output/TLCN_TestCases.xlsx` (đã điền đầy đủ `tester`/`date_tested` cho 101/101 TC). Kết quả 12–13/12: **101/101 `Pass`, 0 `Suspended`** (`AUTH_013` bước 3–4, `STU_028` bước 1 và `TCH_025` bước 4 kiểm chứng Playwright local `13/12`, bằng chứng `testing/evidence/20261213-local-verify/`). `testing/DEFECT_LOG.md`: 11 defect `DEF-001..003`, `DEF-021..026`, `DEF-028`, `DEF-029` đều `Verified` trên Staging (`DEF-023..025` do Đăng, 8 defect còn lại do Phương ngày 12/12); 5 quan sát mới `OBS-01..05` ở Mục 4 của `DEFECT_LOG.md`.

### Tổng hợp Đợt 2 & nghiệm thu cuối (cập nhật 2026-12-28)

- **UAT Đợt 2 (`26/12/2026`, chạy bù `29/12/2026` cho `STU_028`, `STU_030`):** `114/114 PASS` trong `testing/cases-round2/*.yaml` → `testing/output/TLCN_TestCases_Round2.xlsx`, `315` tệp minh chứng tại `testing/evidence/20261226-round2/`; `24` lỗi Đợt 2 `#59..#75, #78, #80..#85` đều `Verified` (`DEF-059..DEF-075, DEF-078, DEF-080..DEF-085`). Tổng defect **`35/35` `Verified`** (`32/32` GitHub Issues + `3` tiền-GitHub `DEF-001..003`), `0` Blocker/Critical mở.
- **CI baseline `main` (`26–27/12/2026`):** `backend@251ef59` — `pipeline` `51961492471` ✅, `CodeQL` `51961492592` ✅, `840/840` unit (`129` tệp) + `59/59` E2E (`20` tệp), coverage `83,89%` (13 module) / `82,07%` (245 tệp), `item-generation` `74,49%`, `oxlint` 0/0 (`408` tệp), `jscpd` `2,92%`, `gitleaks 8.18.4` 0 secret; `frontend@c7d9d25` — `pipeline` `51961447048` ✅, `CodeQL` `51961447052` ✅, `425/425` unit (`54` tệp) + `6/6` Playwright, coverage `73,87%` Lines, `eslint` 0/0, `jscpd` `2,35%`. `0.docs@a252f2f` (PR `#91` ngày `27/12/2026`), `shared-types@9d8c316` (`v3.1.0` tại `02962bd`); cả 4 repo `Public` từ `23/12/2026`.
- **Tự động hóa & quality gates:** `1.330` test tự động (`840 + 59 + 425 + 6`) = `92,11%` (`1.330/1.444` theo Đợt 2) hoặc `86,08%` (`1.330/1.545` gộp 2 đợt); `13/15 = 86,67%` tuần có commit (tuần 3–15; `0.docs` commit đầu `02/10/2026`); `143/144 = 99,3%` PR có review (`backend` `46/46`, `frontend` `40/40`, `0.docs` `55/55`; `shared-types` `2/3`; `70` Đăng / `74` Phương); build xanh gộp **`221/259 = 85,3%`** trên toàn bộ lượt `pipeline.yml` đến `26/12/2026` (`backend` `117/143 = 81,8%`, `frontend` `104/116 = 89,7%`): nhánh `develop` **`73/74 = 98,6%`** (`backend` `38/39 = 97,4%`, `frontend` `35/35 = 100%`, đều `≥ 90%`), nhánh `main` **`11/13 = 84,6%`** (`backend` `6/7` trung vị `5,5 phút`, `frontend` `5/6` trung vị `5,1 phút`; lượt phát hành cuối `26/12` xanh `100%`), nhánh PR **`111/142 = 78,2%`** (`backend` `60/82`, `frontend` `51/60` — phản ánh vai trò chặn lỗi trước merge).
- **Cổng & minh chứng:** Gate `G1` xác nhận & khóa bản cam kết **v2.1** ngày `17/12/2026` bởi GVHD `TS. Mai Anh Thơ` trên `projects-fit.hcmute.edu.vn` (Đề tài 314 — `"Đủ điều kiện chấm"`: Mục tiêu `23:27`, Phạm vi `23:29`, Bản cam kết sản phẩm & metric `23:30`; bản **v2.4** `28/12/2026` chỉ cập nhật kết quả nghiệm thu cuối, giữ nguyên tiêu chí v2.1); Gate `G2` `15/15` tuần (`Tuan-01` → `Tuan-15`) đã duyệt (Tuần 15 `27/12/2026`); `7` loại sơ đồ (thêm Sơ đồ kiến trúc API `88` paths / `97` operations / `18` controllers / `9` routes `src/app/api/`); `436` phiên AI log (`09/09–28/12/2026`, `100%` xác thực tác giả, `313/436 = 71,8%` gắn mã commit/PR, `33` lỗi AI; mốc đóng băng `26/12`: `435` phiên, `312/435 = 71,7%`); UptimeRobot Production `73,60h` (`100% Up`, `0` sự cố, `902 ms` TB) & Staging `82,75h` (`100% Up`); Production `587/587` câu sạch `0 OBS-03`; `35/35` phiên `COMPLETED` (`30/35 = 85,71%` `SE_THRESHOLD`, TB `18,29` câu, SE TB `0,4498`), trong đó `Kỳ thi thử lần 3` (`15` phiên, `14/15 = 93,33%`) do `15` sinh viên ngoài nhóm thực hiện (`18–19/12/2026`). Đo lại Production `28/12/2026`: `C1` `/api/v1/health` 200 `0,26 s` & `/api/v1/ready` 200 `0,34 s` (`database: up`, `redis: up`, uptime `~43,4h`); `M1` (Lighthouse Desktop R-01, 1 warm-up + 5 lần, `0` retry, Score 98–100) p75 `/login` `401,62 ms`, `/student/dashboard` `1.024,99 ms`, `/take` `811,34 ms`; `M2` (kỳ đo riêng `a0561dd6-f66c-4ca7-9c19-59035114eeeb`, `18` câu, đóng `CLOSED` ngay sau đo) `GET /next-item` p95 `126,12 ms`, `POST /responses` p95 `141,78 ms`, EAP benchmark `backend@251ef59` (`1.000 × 25`) p95 `0,163 ms`; `M11` (`50` lượt/API) `placement-profiles/me` p95 `107,48 ms`, `sessions/:id/result` p95 `98,33 ms`; `C3 = 587` `FINAL_APPROVED` tái xác nhận qua API, giữ nguyên `35` phiên thật (`testing/evidence/20261228-prod-perf/`, `testing/evidence/m1-prod-20261228/`).
