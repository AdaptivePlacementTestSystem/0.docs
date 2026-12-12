# Tuần 13 (07/12 – 13/12/2026)

## Thành viên tham gia & vai trò tuần này
- **Đăng:** Lập kế hoạch chuẩn hóa Rubric, chốt 5/7 quyết định kỹ thuật & phạm vi Student/Teacher (`Q-01..Q-03`, `Q-05`, `Q-06` Student/Teacher), đồng thuận `Q-04` PA-A & hướng thực dụng Admin; lập Feature Plan `p0-critical-fixes-hardening.md` và `wave3-student-teacher-and-eduz.md`; triển khai và merge Wave 2 (`P0-1..P0-6`), Wave 3 (`EduZ v1`, `ProfileAccessGuard`, reporting `distinct`, T2 edit check, Student/Teacher UX), Gate `G4` + `TC1` + `DEFECT_LOG` + 7 TC hồi quy + zero-lint warnings BE (`738/738` tests) và Wave 4 đồng bộ bộ tài liệu text/sơ đồ/UI/skill/feature-plans.
- **Phương:** Đồng thuận `Q-04` PA-A và phạm vi Admin; review/merge PR Wave 2–3 (`0.docs #32..#34`, `backend #24..#25`, `frontend #20..#21`); triển khai và merge phần Admin `DEF-029` (`frontend #19`) và `DEF-028` thêm lẻ thí sinh theo `studentCode` (`backend #26`, `frontend #22`); tiếp tục phụ trách `T-W1-04` (`Tuan-11.md`), `T-W4-04` (`TRACKING.md`, `evidence-checklist.md`), xuất lại ảnh `.drawio`/`.png` và điều phối Gate `G1`/`G7`.

## Công việc đã hoàn thành
- [x] **Chốt quyết định & lập kế hoạch (Đăng):**
  - Chốt 5/7 quyết định ngày `2026-12-10`, ghi nguyên văn vào `tracking/DECISIONS_LOG.md`: `Q-01` = PA-B, `Q-02` = PA-A, `Q-03` = PA-A, `Q-05` = PA-A, `Q-06` = PA-A phần **Student & Teacher**.
  - Lập Feature Plan `tracking/feature-plans/p0-critical-fixes-hardening.md` (truy vết SRS Mục 4.5/9b.11/15.1–15.4/IV, thiết kế OOP, kế hoạch test, rủi ro bảo trì) — `0.docs@cce3873`.
- [x] **Vá lỗi Backend (nhánh `fix/p0-critical-security-and-cat-fixes`):**
  - `P0-1` — `EduzApiKeyGuard`: xóa secret fallback `'eduz-secret-key-change-in-prod'`, fail-closed `503` khi chưa cấu hình `EDUZ_API_KEY` / `401` khi header sai (`dcfa92f`).
  - `P0-2` — Gỡ hẳn endpoint `GET /api/v1/explanations/items/:itemId` và bỏ sinh lời giải AI lazy; giữ `AiExplainerModule` + export `GeminiFlashProvider` cho `item-bank`, regen `openapi.json` (`99223b6`).
  - `P0-3` — Luật K5: `TIMEOUT` khi số câu `< cat.boundaryMinItems` → `sessionRepository.abandon(...)`, không tạo `LanguageProfile`, trả `sessionStatus: 'ABANDONED'`; thêm `sessionStatus` vào DTO nộp bài và `FinishedSessionDto` (`73ddea6`).
  - `P0-4` — Siết State Machine CAT: chỉ nhận `WAITING_FOR_ANSWER`, chặn `READY_FOR_NEXT`, chống nộp trùng bằng `session.responses` khi Redis miss, chỉ nhận item `FINAL_APPROVED` (`ede798e`).
  - **Sửa sau Deep Audit** — chặn nộp bài vào phiên đã `ABANDONED`, siết guard và bổ sung test controller (`f9ec94b`).
- [x] **Vá lỗi Frontend (nhánh `fix/p0-exam-timeout-and-password-guard`):**
  - Đồng bộ OpenAPI + tái sinh `schema.d.ts` theo contract BE (`b6057ca`).
  - `P0-3` FE — `ExamRunner` đọc `sessionStatus` ở cả 3 điểm (`submitResponse`, `getNextItem` finished, `onExpired`) → đưa SV về `/student/dashboard` kèm thông báo bỏ dở thay vì vào trang kết quả (`9f460fb`).
  - `P0-6` — `toCurrentUser` map `mustChangePassword`; `requireUser` và `src/app/page.tsx` redirect sớm về `/change-password?first=1` (`466da0a`).
  - **Sửa sau Deep Audit** — chống "bounce" 60s grace period khi phiên hết giờ và gia cố unit test (`7d941a2`).
  - Chuẩn hóa Prettier `scripts/merge-admin-exam-spec.cjs` + thêm `.gitattributes` `*.cjs text eol=lf`, `format:check` xanh (`5004c50`).
- [x] **Kiểm thử & Deep Audit:**
  - Backend: **`114/114` file test, `662/662` tests pass**; coverage `auth` **92.81% lines** (87.95% branches), `test-session` **96.71% lines** (80.27% branches) — đều vượt ngưỡng `≥ 70%`.
  - Frontend: **`51/51` file test, `361/361` tests pass**.
  - `format:check`, `lint` (0 error), `typecheck`, `build` **PASS** ở cả BE và FE.
  - Deep Audit (Neon) phát hiện 2 lỗi chặn (nộp bài vào phiên `ABANDONED`; FE bounce sau 60s grace period) → đã sửa dứt điểm và bổ sung test.

- [x] **Merge Wave 2 (đợt vá P0) vào `develop`:**
  - `0.docs #32` (`126132b`), `backend #24` (`59f5e41`), `frontend #20` (`5ef7a2e`) — Phương review & approve.
- [x] **Wave 3 — Student, Teacher, EduZ & đồng thuận `Q-04` PA-A (Đăng):**
  - Đồng thuận `Q-04` PA-A với Phương: chuyển `POST /auth/refresh` và `POST /auth/logout` sang `[KL]`, dọn biến `JWT_REFRESH_EXPIRES_IN`.
  - Lập Feature Plan `tracking/feature-plans/wave3-student-teacher-and-eduz.md` và triển khai: `ExportForEduZUseCase` khớp 100% SRS VII (`$schema`, `ability_estimate`, `skill_profiles` với `cefr_estimate: null`, `PRE_A1` → `'Pre-A1'`, `test_metadata`), `ProfileAccessGuard` chống dò MSSV `404` (QĐ `#32`) + `'me'` chỉ `STUDENT` (`403`), báo cáo `distinct: ['studentId']`, T2 edit/approve check (`BR-27`, `≥ 0,85` `422 DUPLICATE_AFTER_EDIT`, `0,65..<0,85` `SOFT`), và sửa toàn bộ UX Student/Teacher (bảng lịch sử khi `latest === null`, bỏ fallback giả, tab `"Chỉ câu sai"`, khóa nút tư vấn thiếu email, `PRE_A1`/`C1_PLUS`, bỏ mã nội bộ).
  - Đã merge vào `develop`: `0.docs #33` (`cb2d4b8`), `backend #25` (`1d8ece4`), `frontend #21` (`bf92f2f`).
- [x] **Phần Admin của Phương (`DEF-028`, `DEF-029`):**
  - Đã merge vào `develop`: `DEF-029` chuẩn hóa popup/tiếng Việt batch (`frontend #19`, `ff5f312`) và `DEF-028` cho phép Admin thêm lẻ thí sinh theo `studentCode` (`POST /api/v1/exam-rounds/:id/participants`, `backend #26` `0a801de`, `frontend #22` `ef59715`).
- [x] **Gate `G4`, `TC1`, dọn `DEFECT_LOG`, 7 TC hồi quy & Zero-lint BE:**
  - Bổ sung tài liệu so sánh 4 giải pháp hiện có `requirements/SO_SANH_GIAI_PHAP_HIEN_CO.md` (`TC1`), sửa cấu trúc bảng `tracking/AI_USAGE_LOG.md` (`G4`), dọn `testing/DEFECT_LOG.md`, bổ sung 7 TC hồi quy Wave 2–3 nâng tổng lên **101 TC** (35 Admin, 13 Auth, 28 Student, 25 Teacher) và tái sinh `testing/output/TLCN_TestCases.xlsx` → merge `0.docs #34` (`9f61f03`).
  - Dọn sạch cảnh báo lint BE và đồng bộ `TECH_DEBT.md` trên `develop`: `backend #27` (`9b22cfe` — **`0` oxlint error, `0` warning, `738/738` unit tests pass**) + `0d1316d`, `frontend` `c77785d`.
- [x] **Wave 4 — Đồng bộ toàn bộ tài liệu text, sơ đồ, UI, skill & Feature Plans (`2026-12-11`):**
  - Đồng bộ `requirements/SRS_TLCN_v3.0.md` theo `Q-01..Q-06` và `DEF-028`.
  - Đồng bộ `design/class/schema.prisma` (khớp 100% `backend/prisma/schema.prisma`, `0` dòng lệch), `ClassDiagram.puml`, `ClassDiagram.mmd`, `Mo_ta_So_do_Lop_ClassDiagram.md` (`RosterImportEvent`), `MO_TA_COMPONENT_VA_DEPLOYMENT_DIAGRAM.md` (`Cloudflare Tunnel`, bỏ `BullMQ` theo `DG-05`, bỏ `/explanations/items/:itemId`), và `Luong_Hoat_Dong_CATEngine.md` (`FINAL_APPROVED`, Dual-Write, `CEFRConfidence`, K5 `ABANDONED`, Redis recovery); thư mục `design/sequence/` được giữ nguyên bản `develop` để nhường Phương cập nhật đồng bộ `.xml` + `.png` không bị xung đột.
  - Giải quyết `ISS-005`: tích hợp `.agents/skills/rubric-tracker/SKILL.md` vào `0.docs` và chuẩn hóa tham chiếu (`SRS_TLCN_v3.0.docx`, `20261016_MoHinhHoaYeuCau.docx`, lưới đều 41 điểm `DC-26`, `backend/prisma/schema.prisma`); đồng bộ `CLAUDE.md` và 2 tài liệu UI (`design/ui/*`).
  - Đối chiếu bao phủ `F-01..F-10` và bổ sung 4 Feature Plan còn thiếu: `f04-test-session-dual-write.md`, `f05-ai-tutor-explainer.md`, `f06-f07-language-profile-api.md`, `f10-ai-question-tagging.md`.
- [x] **Wave 5 — Phương nhận bàn giao `20261211_CAC_MUC_CAN_TRIEN_KHAI_TIEP.md` (`2026-12-11`, nhánh `docs/wave5-sequence-and-gates`, chưa push):**
  - `T-W4-02` Sequence Diagram: cập nhật `SD_02`, `SD_03`, `SD_04`, `SD_05`, `SD_07`, `SD_08`, `SD_09` (`.xml` + `.png`) theo checklist Mục 1, đối chiếu mã `backend@develop` `679d70f` (guard nộp bài `WAITING_FOR_ANSWER`/`currentItemId`, K5 `ABANDONED`, Redis miss `C-4`, dừng `SE < 0.45`/Outlier, `cefrConfidence`; Periodic Timer 08:00 + T2 3 nhánh `BR-27`; review `404/403/400` + EduZ fail-closed; `distinct studentId` + `sanitizeCsv`; `RosterImportEvent`/`operationId` + thêm lẻ thí sinh `DEF-028`; `item_batch_jobs`). Kèm các sửa `SD_01`, `SD_06`, `SD_10` từ phiên kiểm toán sáng `11/12`. Rà `SD_10`/`SD_12`: không còn lifeline/nhãn `BullMQ` cũ. Mở rộng `_tools/sd_build.py` hỗ trợ nhiều Actor (kiểm vòng tròn 15/15 SD), thêm `_tools/build_sd_20261211.py`.
  - **Lệch so với checklist (theo mã thật):** `SD_08` OTP quên mật khẩu gửi **trực tiếp qua `MailPort` trong request** (`ForgotPasswordUseCase`), **không** qua `InProcessMailQueue` (hàng đợi này chỉ dùng cho email mật khẩu tạm) → bỏ lifeline `InProcessMailQueue` khỏi `SD_08`. `SD_09`: sinh dư `overRate 25%`, vòng bù `G6`, `PARTIAL` ghi `[KL]` (mã chưa có).
  - `T-W4-02` ảnh `.drawio`: `TLCN.drawio.xml` thêm `RosterImportEvent` (trang 1–2) + `SkillProfile.cefrEstimate {nullable}`; `TLCN_Component_Deployment.drawio` đổi `Nginx` → `cloudflared` (Staging), bỏ `BullMQ`; xuất lại `TLCN-Trang-1/2.png`, `TLCN_ComponentDiagram.png`, `TLCN_DeploymentDiagram.png` bằng draw.io desktop CLI.
  - `G4`/`ISS-006`: hợp nhất `AI_USAGE_LOG.md` với `origin/develop` và với log máy Phương (`d:\TLCN\0.docs\tracking\AI_USAGE_LOG.md`) — thêm 4 dòng `14/11` còn thiếu; tổng 379 dòng nhật ký. **Còn mở:** điền tên thành viên/Commit SHA cho các dòng `Chưa xác định`/`Thành viên nhóm`.
  - `G2`/`ISS-003`: xóa mục quyết định `2026-11-28 — S23` dán lạc cuối `Tuan-11.md` (đã có trong `DECISIONS_LOG.md`).
  - `G8`/`T-W4-04`: cập nhật `TRACKING.md` (dòng "chưa `git init`", `101` TC, coverage, defect) và `evidence-checklist.md` (trạng thái 🟡 có minh chứng một phần).
  - `ISS-010`: `BAO_CAO_NGHIEM_THU_CAM_KET.md` (bản ngoài repo) lên v1.2 — `M4` lấy từ artifact CI `coverage-backend` run `48723722223` (`auth` 92,82%, `test-session` 97,15%, tổng 79,70% Lines; 7/7 module lõi ≥ 70%). **Không** đổi `M9` sang `gemini-2.5-flash`: mã và quyết định `04/12` dùng `gemini-3.5-flash-lite`.
  - `T-W3-03`/`T-W3-08`: 6 mục Admin P1 tùy chọn ghi `[KL]`/`TECH_DEBT` (xem mục "Thay đổi thiết kế").
- [x] **Phụ lục B Mục 2–3 — Tái lập số liệu CAT (`R-02b`/`R-09`) & Mở khóa E2E CI (`M3`, `2026-12-12`, Đăng):**
  - Lập Feature Plan `tracking/feature-plans/appendix-b-repro-and-ci-e2e.md`.
  - Backend (`test/repro-cat-benchmark-and-ci-e2e` `2c480dd`): bổ sung `compute-eap.benchmark.spec.ts` (`avg ≈ 0,094–0,096 ms`, `p95 ≈ 0,148 ms < 50 ms`), `scripts/simulate-cat.ts` (`seed=20261211`, `N=200`, `avgItems=17,91 ≤ 20`, `SE_THRESHOLD=98,5% ≥ 85%`, `RMSE=0,4524`, `CEFR ±1=99,5%`, tất định tuyệt đối), và helper `test/support/{isolated-test-env.ts,stub-ai-provider-env.ts}` mở khóa 11 file E2E backend cho DB/Redis CI (`apt_admin_test`/`6379`). Đạt **122 files / 771 unit tests**, `lint` 0 lỗi/0 cảnh báo, `dup` 2,98%, `typecheck`/`format:check`/`build` PASS sau khi vá sạch 2 Major + 6 Minor từ Deep Audit.
  - Frontend (`chore/ci-playwright-e2e` `d6509c9`): bổ sung job `e2e` chạy Playwright `tests/e2e/flows.spec.ts` (`MOCK_API=1`, `6/6` pass cả local lẫn mô phỏng `CI=true`) vào `.github/workflows/pipeline.yml`, chặn `package` nếu E2E fail; `380/380` unit tests, `lint`/`dup`/`typecheck`/`format:check`/`build` PASS.

- [x] **Nghiệm thu cuối trên Staging & chốt cam kết v2.1 (`2026-12-12`, Phương, có Claude Code hỗ trợ):**
  - Merge squash 3 PR vào `develop`: `backend#31` → `44bd3d3`, `frontend#26` → `855b4e8`, `0.docs#38` → `9e5cab3`. CI `develop` xanh: BE `48930929521` (771/771 unit, 59/59 E2E `0 skipped`), FE `48931041064` (380/380 unit, 6/6 Playwright). Deploy Staging bằng `workflow_dispatch` (BE `48935275284`, FE `48935278751`); `/health` và `/ready` 200.
  - Đo chốt: `M4` 80,11% Lines (7/7 module ≥ 70%); `M9` 4 lô `attempts = 1`, trung vị 7,39 s; `M10` Cách 3 55/60 = 91,67%, `missing_g5 = 0`; `C3`/`M11` 611/611 câu có lời giải; `R-10` 5 phiên thật, trung bình 13,80 câu; `C4` R-11 đủ 401/403/IDOR/404/429.
  - Luồng đầu–cuối `C2` trên lô AI `M9 Final 1`: giao GV A/GV B → duyệt 10/10 → xác nhận tất cả → C3 → import → kỳ thi Đang mở → SV thi → S05/S06/S12.
  - Verify 8 defect (`DEF-001..003`, `DEF-021`, `DEF-022`, `DEF-026`, `DEF-028`, `DEF-029`) → **11/11 `Verified`**. Chạy 6 TC: `TCH_024`, `STU_026`, `STU_027`, `TCH_023` `Pass`; `STU_028`, `TCH_025` `Suspended` (thiếu SV chỉ có phiên bỏ dở). Xuất lại `TLCN_TestCases.xlsx` (99 `Pass`, 2 `Suspended`).
  - Chốt bản cam kết v2.1 chính thức: `COMMITMENT_BASELINE.md`, `tracking/20261212_CAM_KET_SAN_PHAM_VA_METRIC.md`, Word `04_CAM_KET_...docx`, `testing/BAO_CAO_NGHIEM_THU_CAM_KET.md` v2.0; bản cũ ở `_ARCHIVE_20261212/`. Tổng hợp: 13 `PASS`, 3 `PARTIAL` (`C5`, `M3`, `M5`), 0 `FAIL`.
  - Bằng chứng: `testing/evidence/20261212-final-acceptance/` (SQL chỉ đọc `READ ONLY ... ROLLBACK`, ảnh, JSON; không có mật khẩu/token/IP).

## Đối chiếu với khối lượng cam kết (Bước 3 / `tracking/COMMITMENT_BASELINE.md`)
- % hoàn thành so với cam kết v2.1 (nghiệm thu 12/12): **13/16 hạng mục `PASS`** (≈ 81%), 3 `PARTIAL` (`C5` chờ GVHD, `M3` còn 2 bước UAT, `M5` chưa bật monitor 72 h), 0 `FAIL`. Cam kết đã được hai thành viên đồng thuận nhưng chưa có xác nhận GVHD (`G1`).
- Lệch kế hoạch (nếu có) & lý do: Toàn bộ mã nguồn Wave 2, Wave 3, `DEF-028`/`DEF-029`, BE zero-lint (`738/738` unit tests) và Wave 4 đồng bộ tài liệu text đã hoàn thành trên `develop`/nhánh Wave 4; còn tồn hạng mục chạy lại 7 TC hồi quy trên Staging (`T-W3-06`), xuất lại ảnh sơ đồ `.drawio`/`.png`, cập nhật 2 file `.docx` Final sau khi người dùng duyệt, và các gate hồ sơ `G1`/`G7`.

## Vướng mắc / rủi ro phát sinh
- **Cảnh báo bảo mật của `Next.js 16.4.3`:** khi chạy `next build` xuất hiện cảnh báo lỗ hổng bảo mật đã biết (build pass 34/34 trang). Chờ quyết định có nâng cấp `next` ở PR riêng để tránh lỗi CI hay không.
- **Gate còn đỏ / đang xử lý:** `G1` (cam kết Bước 3 `COMMITMENT_BASELINE.md` chưa có chữ ký GVHD) và `G7` (chưa có thực nghiệm người dùng thật) vẫn đang chờ phối hợp thực hiện.
- **Tài liệu nhị phân:** ảnh `.png`/`.drawio` đã xuất lại `11/12`; 2 file `.docx` Final vẫn chờ người dùng xác nhận bảng đề xuất.

- **Quan sát mới từ nghiệm thu 12/12 (`DEFECT_LOG.md` Mục 4, chưa mở defect):** `OBS-01` nhãn G5 PASS nằm dưới "Cảnh báo mềm"; `OBS-02` lô Pilot Batch 1 treo `GENERATING` dù job đã `FAILED`; `OBS-03` 34 câu dữ liệu giả có phương án lộ đáp án (gỡ khỏi ngân hàng là thao tác ghi DB, chờ nhóm quyết định); `OBS-04` trang Lịch sử hiện "Đang làm dở" vài giây trước khi phiên hết giờ được chốt; `OBS-05` trang báo cáo của GV gọi `/exam-rounds` bị 403.
- **`M5`:** chưa bật monitor 72 h nên chưa có số đo; giữ `PARTIAL`.

## Thay đổi thiết kế (nếu có) & lý do
> Bắt buộc điền nếu có đổi kiến trúc/thuật toán/schema so với SRS — đây là điều kiện Mức 5 của TC2.1.

- **`Q-01` = PA-B (`2026-12-10`):** Xóa hẳn endpoint `GET /api/v1/explanations/items/:itemId` và bỏ cơ chế gọi AI viết lời giải nóng; cập nhật `contract.ts` + FE `schema.d.ts`. *Lý do:* endpoint không có consumer thật (FE đã xem lời giải qua `/sessions/:id/review`), sinh lời giải lazy trái SRS 9b.11 và tạo bề mặt lộ đáp án. Module `ai-explainer` được giữ ở mức "provider LLM" để không gãy `ItemBankModule`.
- **`Q-02` = PA-A (`2026-12-10`):** Giữ cổng chờ EduZ, xóa secret dự phòng, fail-closed `503` (chưa cấu hình) / `401` (sai key) tại runtime. *Lý do:* loại bỏ secret công khai trong mã (`TC2.4`) mà vẫn cho web thi cử khởi động bình thường khi chưa có tích hợp EduZ thật; hỏng phải rõ ràng, không âm thầm mở cửa.
- **`Q-03` = PA-A (`2026-12-10`):** Thêm `sessionStatus?: 'IN_PROGRESS' | 'COMPLETED' | 'ABANDONED'` vào hợp đồng API và BE chấm phiên `ABANDONED` khi `TIMEOUT` với `< cat.boundaryMinItems` câu. *Lý do:* trạng thái phiên là sự thật nghiệp vụ của BE, FE không phải suy đoán lại từ `itemCount < 8` (tránh hardcode ngưỡng lần thứ tư); field optional không phá client cũ.

- **`Q-04` = PA-A (đồng thuận `2026-12-10`):** Chuyển `POST /api/v1/auth/refresh` và `POST /api/v1/auth/logout` sang phạm vi **`[KL]`**, gỡ biến thừa `JWT_REFRESH_EXPIRES_IN`. *Lý do:* giữ đúng báo cáo nghiệm thu cam kết v1.1, tránh code thêm bảng/Redis refresh rotation cuối kỳ.
- **`Q-05` = PA-A (`2026-12-10`):** Chuẩn hóa `ExportForEduZUseCase` khớp 100% SRS VII v1 (`$schema`, `ability_estimate`, `skill_profiles` object với `cefr_estimate: null` theo `Q-D`, `test_metadata`, `PRE_A1` → `'Pre-A1'`). *Lý do:* tuân thủ đúng hợp đồng M2M đã công bố.
- **`Q-06` phần Admin — 6 mục P1 tùy chọn (`2026-12-11`, Phương chốt):** không code thêm trong Tiểu luận. `[KL]`: chọn từng dòng khi xuất Excel danh sách thi (`B2`), sinh dư 25% + vòng bù `G6` + trạng thái `PARTIAL` (`B4` phần lớn), import Excel bỏ trống lời giải để AI viết bù (`B5`), bảng lịch sử `ItemReviewEvent` + màn chi tiết câu Admin `S10`/`S32` mở rộng (`B7` màn hình). `TECH_DEBT` (đã chốt làm ngày `10/12` nhưng đối chiếu `develop@679d70f` **chưa có trong mã**): kiểm tra cuối C3 trùng nguyên văn/toàn vẹn người duyệt/đếm `softFlagged` (`B3`), ghi `failureReason` khi lô `FAILED` (`B4` một phần), tách SMTP khỏi khóa `FOR UPDATE` + dừng retry `DEAD` ở outbox (`B6`), `setWatching(true)` gọi trong render `import-accounts-view.tsx:102` + Việt hóa trang Admin (`B7` một phần). *Lý do:* ưu tiên thời gian cho các Gate chặn điểm (`G1`, `G4`, `G7`, `G9`) trước bảo vệ.
- **`Q-06` (Student & Teacher — `2026-12-10`) & `DEF-028`:** `ProfileAccessGuard` trả `404` thống nhất chống dò MSSV (QĐ `#32`) và giới hạn `'me'` cho `STUDENT` (`403` cho role khác); báo cáo dùng `distinct: ['studentId']` hồ sơ mới nhất mỗi SV; kiểm tra trùng T2 khi GV A sửa/duyệt (`BR-27`: `≥ 0,85` chặn `422 DUPLICATE_AFTER_EDIT`, `0,65..<0,85` gắn cờ `SOFT`); `POST /api/v1/exam-rounds/:id/participants` thêm lẻ thí sinh theo `studentCode` (`DEF-028`) và ghi nhận bảng `roster_import_events` (`RosterImportEvent`).

- **Hậu kiểm audit `11/12` (`Q1`–`Q6`, xem `DECISIONS_LOG.md` cùng ngày):** `GET /sessions/:id/result` chỉ STUDENT chủ phiên; kỹ năng đến lượt hết câu ⇒ chuyển kỹ năng còn lại (cả hai hết mới `ITEM_BANK_BOUNDARY`); gỡ `POST /items/generate-explanation`; SRS ghi rõ TL không dùng MLE fallback (sàn SE 0.1) và đưa `Q-06` B4/B5 vào F-23/F-24/9b.11–9b.12. *Lý do:* đóng các điểm lệch mã–tài liệu do audit phát hiện, giảm bề mặt tấn công và quota AI, tránh phiên dừng sớm khi mới < 8 câu.
- **Hoàn thiện sau hậu kiểm (`11/12`):** BE khóa nguyên tử `next-item` (P1, có test 2 request đồng thời nhận cùng câu), gỡ `GeminiFlashProvider`, ghi P4/P5 vào `TECH_DEBT.md` (`[KL]`); FE xóa 3 trang thừa + `review-queue.tsx` (giữ `/admin/students`); tài liệu: P3 (tổng Riemann), P8, M4–M7, `GEMINI.md` = `AGENTS.md`, SD_02 (P1 + Q4), đồng bộ 2 file `.docx`. Đo thật: BE `nest build` OK, `tsc` sạch, `oxlint` exit 0, `vitest` 120 file/757 test pass; FE `typecheck` OK, `eslint` 0 lỗi/2 cảnh báo cũ, `vitest` 52 file/380 test pass, `next build` OK (lần đầu dừng do cảnh báo bảo mật Next.js 16.4.3, chạy lại thì pass). e2e: **chưa chạy** (Docker tắt).
- **Phụ lục B Mục 2–3 (`12/12` — Đăng chốt; **Phương đồng thuận ngày 12/12/2026**, ghi ở `DECISIONS_LOG.md` cùng ngày):** (1) Tách điều kiện đo `M9` thành `≤ 30 s` cho các lô thành công ở lần thử đầu không bị lỗi 503 free-tier (`attempts = 1`), ghi nhận riêng số liệu retry/fallback. (2) Đổi định nghĩa `M10` sang **Cách 3** (kiểm định kỹ thuật tự động tầng `C1`: schema + không loại cứng `T1`/`T2` + `G5` `level = 'PASS'` giải độc lập 2 lượt trên Groq `openai/gpt-oss-20b` đạt `≥ 80%` trên `≥ 30` câu từ `≥ 3` lô, đo bằng SQL `R-08`; chuyển thẩm định sư phạm chuyên ngành Ngôn ngữ Anh sang `[KL]` do 2 thành viên là SV CNPM). (3) Mở khóa điều kiện `safe` cho 11 file E2E backend chấp nhận DB cục bộ `apt_admin_test` / `apt_ai_review_<8 hex>` và Redis `6379`/`63657` qua helper `test/support/isolated-test-env.ts` (CI `backend#31` `48853531205` đã xanh **771/771 unit + 59/59 E2E `0 skipped`**, CI `frontend#26` `48853544882` đã xanh **380/380 unit + 6/6 Playwright `flows.spec.ts`**). (4) Xuất bản nháp cam kết mới `NopBai/CAMKET/20261212_CAM_KET_SAN_PHAM_VA_METRIC.md` v2.1.

## Bảng đề xuất cập nhật 2 file `.docx` Final (chờ người dùng xác nhận theo `rubric-tracker` Mục 4b)

> **Lưu ý:** Theo quy tắc `rubric-tracker` Mục 4b, không tự ý sửa trực tiếp 2 file `.docx` Final khi chưa có xác nhận rõ của người dùng. Dưới đây là danh sách các mục/bảng/UC cần cập nhật tương ứng với những thay đổi đã chốt & merge trên `develop`:

| Tài liệu `.docx` | Mục / Bảng / UC bị ảnh hưởng | Nội dung đề xuất cập nhật | Căn cứ quyết định | Trạng thái |
|---|---|---|---|---|
| `requirements/SRS_TLCN_v3.0.docx` | **Đầu trang (Changelog), Mục III, VIII, XI, XIV, XV** | Đồng bộ `DG-05`: bỏ `BullMQ` khỏi Tiểu luận (chuyển `[KL]`), ghi rõ dùng `InProcessMailQueue`, `item_batch_jobs`, `review_notice_outbox`, polling 08:00 GMT+7 và Dual-Write đồng bộ PostgreSQL + Redis; Staging dùng **Cloudflare Tunnel (`cloudflared`)** thay Nginx. | `C-2` / `DG-05` (`09/12`) | ☐ Chờ xác nhận |
| `requirements/SRS_TLCN_v3.0.docx` | **Mục IV.5, IV.7, XV (CAT & `cefr_confidence`)** | Chuẩn hóa ngưỡng `SE < 0.45` (`DC-46`), `CEFRConfidence.MEDIUM` `< 0.60` (`0.45..0.60`), `LOW` `≥ 0.60`, fallback `priorSD = 1.0`, `thetaInit = -0.5` và cơ chế khôi phục `lastSkillPicked`/`thetaInit`/`priorSD` khi Redis miss; bổ sung `sessionStatus` cho `SubmitResponse` và luật K5 `< 8` câu `ABANDONED`. | `DC-46`, `C-3`, `C-4`, `Q-03` PA-A | ☐ Chờ xác nhận |
| `requirements/SRS_TLCN_v3.0.docx` | **Mục VI.2b / VIII (DDL bổ sung)** | Bổ sung bảng `roster_import_events` (`operation_id`, `round_id`, `admin_id`, `added_count`, `created_at`, `ON DELETE RESTRICT`). | Quyết định `28/11` | ☐ Chờ xác nhận |
| `requirements/SRS_TLCN_v3.0.docx` | **Mục VII (JSON Schema EduZ v1)** | Sửa `skill_profiles.<skill>.cefr_estimate` thành `null` (thay vì `"B1"`/`"A2"` trong ví dụ cũ); ghi chú `PRE_A1` xuất `'Pre-A1'`, `C1_PLUS` xuất `'C1+'`, `item_bank_version` từ `EDUZ_ITEM_BANK_VERSION`. | `Q-05` PA-A (`10/12`) | ☐ Chờ xác nhận |
| `requirements/SRS_TLCN_v3.0.docx` | **Mục IX (F-05, F-06, F-07, F-08, F-09, F-19) & IXb (BR-11, BR-27, L-4)** | Cập nhật `F-05` bỏ `/explanations/items/:itemId` (`Q-01` PA-B); `F-07` ghi `:studentCode` (`'me'` chỉ `STUDENT`, `/eduz-export`); `F-09` ghi `distinct: ['studentId']`; `F-19` bổ sung thêm lẻ thí sinh (`DEF-028`); `BR-27` ghi rõ ngưỡng T2 `≥ 0,85` `422 DUPLICATE_AFTER_EDIT` / `0,65..<0,85` cờ `SOFT`. | `Q-01`, `Q-06`, `DEF-028` | ☐ Chờ xác nhận |
| `requirements/SRS_TLCN_v3.0.docx` | **Mục X (API Contract) & XV.3–15.4 (Security/RBAC)** | Đánh dấu `POST /auth/refresh`, `/auth/logout` là `[KL]` (`Q-04` PA-A); thêm `GET /sessions/active`, `GET /sessions/:id/review`, `GET /placement-profiles/:studentCode/eduz-export`, `POST /exam-rounds/:id/participants`, `GET /reports/{exam-rounds,export-csv}`; ghi chú đã xóa `/explanations/items/:itemId` (`Q-01`); cập nhật `EduzApiKeyGuard` fail-closed `503`/`401` (`Q-02`) và `ProfileAccessGuard` `404`/`403` (`Q-06`, QĐ `#32`). | `Q-01..Q-06`, `DEF-028` | ☐ Chờ xác nhận |
| `requirements/20261016_MoHinhHoaYeuCau.docx` | **UCSV01 / UCGV01 / UCADM01** | Đánh dấu luồng làm mới token / đăng xuất phía server (`/auth/refresh`, `/auth/logout`) thuộc `[KL]`; đăng xuất FE xóa cookie phiên cục bộ; redirect sớm `/change-password?first=1` khi `mustChangePassword=true`. | `Q-04` PA-A, `P0-6` | ☐ Chờ xác nhận |
| `requirements/20261016_MoHinhHoaYeuCau.docx` | **UCSV03, UCSV04, UCSV05, UCSV06** | `UCSV03`: hết hạn `< 8` câu trả `sessionStatus = ABANDONED`, đưa về `/student/dashboard` kèm thông báo bỏ dở, không vào S05 (`Q-03`/`P0-3`). `UCSV04`/`UCSV06`: bỏ fallback giả, hiển thị `"Chưa có"`, luôn hiện bảng lịch sử khi `latest === null`, nhãn `PRE_A1` (`Pre-A1`). `UCSV05`: lời giải chỉ truy xuất qua `GET /sessions/:id/review` (gỡ `/explanations/items/:itemId`, `Q-01`), tab `"Chỉ câu sai (0)"` có trạng thái rỗng. | `Q-01`, `Q-03`, `Q-06`, `P0-3` | ☐ Chờ xác nhận |
| `requirements/20261016_MoHinhHoaYeuCau.docx` | **UCGV02, UCGV07, UCGV08, UCGV09, UCGV14** | `UCGV02`: bổ sung lọc `PRE_A1`/`C1_PLUS`, ẩn `AI_REJECTED` khỏi GV. `UCGV07`/`UCGV08`: tính trên hồ sơ mới nhất mỗi SV (`distinct: ['studentId']`). `UCGV09`: bỏ khung ghi chú sư phạm/lộ trình bịa (`DG-01`), khóa nút tư vấn khi thiếu email, chống dò MSSV `404` (`QĐ #32`). `UCGV14`: kiểm lại T2 khi sửa/duyệt (`≥ 0,85` `422`, `0,65..<0,85` cờ `SOFT`, `BR-27`). | `DG-01`, `Q-06`, `BR-27` | ☐ Chờ xác nhận |
| `requirements/20261016_MoHinhHoaYeuCau.docx` | **UCADM15, UCADM16, UCADM17** | Bổ sung luồng thêm lẻ thí sinh theo `studentCode` (`POST /exam-rounds/:id/participants`, modal `"Thêm thí sinh"` trên S22 ở kỳ chưa `CLOSED`) và ghi nhận bảng `roster_import_events` khi lưu lưới danh sách thi. | `DEF-028`, `BUG-18` | ☐ Chờ xác nhận |

## Nợ đồng bộ tài liệu (ảnh sơ đồ & hồ sơ còn lại)
- **Audit sau `develop` (`11/12`, `D-01`..`D-05`, F-03, F-07):** code BE (guard import, T1 ở C3, khóa lưới EAP 41, chặn tạo user `EDUZ_SERVICE`, G5 fail-closed) và FE (xóa legacy `/items`) trên nhánh `fix/audit-import-c3-cat-config` / `fix/audit-remove-legacy-items`, chưa commit/PR; tài liệu đã đồng bộ: SRS `.md`+`.docx`, `SD_09`, `SD_12`, mô tả lớp, luồng CATEngine, cấu trúc dự án, `DECISIONS_LOG`, `AI_USAGE_LOG`, `feature-plans/audit-sync-20261211.md`. Còn nợ: đặc tả UC `.docx`, test tích hợp Postgres/Redis, review chéo.
- **Ảnh sơ đồ `.drawio`/`.png` và 7 Sequence Diagram:** đã xử lý ngày `11/12` (xem mục Wave 5). Còn nợ: `ItemBatchJob`, `ReviewNoticeOutbox` chưa vẽ trên `TLCN.drawio.xml`; ảnh `SD_*.png` dựng bằng `render_sd.py` (không phải ảnh xuất từ EA).
- **Báo cáo tuần `.docx` (PSR Tuần 6–7):** `PROJECT_STATUS_REPORT_Tuan-06.docx`, `Tuan-07.docx` có sẵn trong `tracking/status-reports/` trên máy Phương nhưng **bị `.gitignore` loại** (`tracking/status-reports/*.docx` — "nộp qua kênh của Khoa; không commit"); cần nhóm chốt có đưa vào repo hay nộp qua kênh Khoa.
- **2 file `.docx` Final:** `requirements/SRS_TLCN_v3.0.docx` đã được đồng bộ đầy đủ theo `.md` ngày `11/12` theo yêu cầu người dùng (gồm Wave 4 + `D-01`..`D-05`; bản cũ ở `_ARCHIVE_20261211/`), còn chờ mở bằng Word để soát bố cục. `requirements/20261016_MoHinhHoaYeuCau.docx` (đặc tả UC) vẫn chờ người dùng duyệt.
- **Các hạng mục đang chờ Staging / Phương / GVHD (ngoài phạm vi Wave 4 của nhánh này):**
  - `T-W1-01` & `T-W1-05`: ký `tracking/COMMITMENT_BASELINE.md` (Gate `G1`) và thực hiện thực nghiệm người dùng thật (Gate `G7`).
  - `T-W1-03` & `T-W1-04`: AI log máy Phương đã hợp nhất (`11/12`); còn điền tên thành viên/SHA, ngày `Tuan-01`/`Tuan-02` và xin xác nhận GVHD 12/12 tuần.
  - `T-W3-06`: chạy kiểm thử hồi quy 7 TC mới (`STU_026..028`, `TCH_023..025`, `AUTH_013`) trên môi trường Staging thật để đóng trạng thái `Not executed`.
  - `T-W4-04`: đã cập nhật `TRACKING.md`/`evidence-checklist.md` (`11/12`); tick đủ 12/12 sau Staging, `G1`, `G7`.
  - `T-W4-06`: tập dượt vấn đáp Gate `G10` (log Wave 4 đã được ghi nhận vào `tracking/AI_USAGE_LOG.md`).

- **Hậu kiểm audit `11/12` (`Q1`–`Q6`):** ~~2 file `.docx` và SD_02 chưa đồng bộ~~ **→ đã đồng bộ cùng ngày** (bản cũ ở `_ARCHIVE_20261211/`). Còn nợ: e2e PostgreSQL/Redis thật (P7) chưa chạy vì Docker Desktop tắt; ảnh SD_02 dựng bằng `render_sd.py`, chưa mở lại bằng EA.

- **Sau nghiệm thu 12/12:**
  - Tên đề tài trong SRS `.md`/`.docx` Final vẫn là tên cũ; hồ sơ cam kết đã dùng tên theo phiếu đăng ký. Chờ nhóm quyết định có sửa bản Final.
  - GitHub Issues `#21..#29` vẫn mang nhãn `status:fixed`; `DEFECT_LOG.md` được cập nhật thủ công vì `export_defect_log.py --repo` sẽ làm mất `DEF-001..003` và trạng thái `Verified`.
  - `STU_028` bước 1, `TCH_025` bước 4 cần một tài khoản SV chỉ có phiên bỏ dở.

## Cập nhật AI Usage Log tuần này?
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` cho mọi phần có AI hỗ trợ tuần này
- Tóm tắt phạm vi AI hỗ trợ tuần này: Hỗ trợ lập Feature Plan và triển khai Wave 2 (`P0-1..P0-6`), Wave 3 (`EduZ v1`, `ProfileAccessGuard`, reporting `distinct`, T2 edit check, Student/Teacher UX), dọn sạch lint BE (`738/738` tests), lập `SO_SANH_GIAI_PHAP_HIEN_CO.md` (`TC1`), dọn `DEFECT_LOG.md`, thêm 7 TC hồi quy (`101` TC), và đồng bộ Wave 4 bộ tài liệu text/sơ đồ/UI/skill/`f04`, `f05`, `f06-f07`, `f10` (log Wave 4 đã được ghi đầy đủ vào `tracking/AI_USAGE_LOG.md`).

## Kế hoạch tuần tiếp theo
- [x] **Hoàn tất nhánh Wave 2, Wave 3, `DEF-028`/`DEF-029`, Gate `G4`/`TC1`, zero-lint BE và Wave 4 đồng bộ tài liệu text/sơ đồ/UI/skill/feature-plans.**
- [x] Xuất lại các ảnh sơ đồ `.drawio`/`.png` và 7 Sequence Diagram (`11/12`). Còn: áp dụng bảng đề xuất vào 2 file `.docx` Final sau khi được duyệt.
- [x] `T-W3-06` (chạy 7 TC hồi quy trên Staging; 5 `Pass`, 2 `Suspended`) và `T-W4-04` (`TRACKING.md`, `evidence-checklist.md` cập nhật 12/12).
- Bật monitor 72 h cho `M5`; xin GVHD xác nhận bản cam kết v2.1 (`G1`) và báo cáo tuần (`G2`); chạy 2 bước UAT còn lại; `T-W4-06` tập dượt vấn đáp (`G10`); `G7` thực nghiệm người dùng thật.

## Xác nhận
- Sinh viên: _____________ Ngày: _______
- GVHD (chữ ký/email xác nhận): _____________ Ngày: _______
