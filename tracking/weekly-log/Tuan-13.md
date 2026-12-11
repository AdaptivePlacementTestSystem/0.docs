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

## Đối chiếu với khối lượng cam kết (Bước 3 / `tracking/COMMITMENT_BASELINE.md`)
- % hoàn thành tuần này so với kế hoạch: **N/A** — `COMMITMENT_BASELINE.md` vẫn chưa ký (`G1`) nên chưa có mốc cam kết định lượng để đối chiếu.
- Lệch kế hoạch (nếu có) & lý do: Toàn bộ mã nguồn Wave 2, Wave 3, `DEF-028`/`DEF-029`, BE zero-lint (`738/738` unit tests) và Wave 4 đồng bộ tài liệu text đã hoàn thành trên `develop`/nhánh Wave 4; còn tồn hạng mục chạy lại 7 TC hồi quy trên Staging (`T-W3-06`), xuất lại ảnh sơ đồ `.drawio`/`.png`, cập nhật 2 file `.docx` Final sau khi người dùng duyệt, và các gate hồ sơ `G1`/`G7`.

## Vướng mắc / rủi ro phát sinh
- **Cảnh báo bảo mật của `Next.js 16.4.3`:** khi chạy `next build` xuất hiện cảnh báo lỗ hổng bảo mật đã biết (build pass 34/34 trang). Chờ quyết định có nâng cấp `next` ở PR riêng để tránh lỗi CI hay không.
- **Gate còn đỏ / đang xử lý:** `G1` (cam kết Bước 3 `COMMITMENT_BASELINE.md` chưa có chữ ký GVHD) và `G7` (chưa có thực nghiệm người dùng thật) vẫn đang chờ phối hợp thực hiện.
- **Tài liệu nhị phân chưa tự xuất lại:** 2 file `.docx` Final và các ảnh `.png`/`.drawio` giữ nguyên chờ người dùng xác nhận/xuất lại từ GUI (tránh làm hỏng định dạng/layout).

## Thay đổi thiết kế (nếu có) & lý do
> Bắt buộc điền nếu có đổi kiến trúc/thuật toán/schema so với SRS — đây là điều kiện Mức 5 của TC2.1.

- **`Q-01` = PA-B (`2026-12-10`):** Xóa hẳn endpoint `GET /api/v1/explanations/items/:itemId` và bỏ cơ chế gọi AI viết lời giải nóng; cập nhật `contract.ts` + FE `schema.d.ts`. *Lý do:* endpoint không có consumer thật (FE đã xem lời giải qua `/sessions/:id/review`), sinh lời giải lazy trái SRS 9b.11 và tạo bề mặt lộ đáp án. Module `ai-explainer` được giữ ở mức "provider LLM" để không gãy `ItemBankModule`.
- **`Q-02` = PA-A (`2026-12-10`):** Giữ cổng chờ EduZ, xóa secret dự phòng, fail-closed `503` (chưa cấu hình) / `401` (sai key) tại runtime. *Lý do:* loại bỏ secret công khai trong mã (`TC2.4`) mà vẫn cho web thi cử khởi động bình thường khi chưa có tích hợp EduZ thật; hỏng phải rõ ràng, không âm thầm mở cửa.
- **`Q-03` = PA-A (`2026-12-10`):** Thêm `sessionStatus?: 'IN_PROGRESS' | 'COMPLETED' | 'ABANDONED'` vào hợp đồng API và BE chấm phiên `ABANDONED` khi `TIMEOUT` với `< cat.boundaryMinItems` câu. *Lý do:* trạng thái phiên là sự thật nghiệp vụ của BE, FE không phải suy đoán lại từ `itemCount < 8` (tránh hardcode ngưỡng lần thứ tư); field optional không phá client cũ.

- **`Q-04` = PA-A (đồng thuận `2026-12-10`):** Chuyển `POST /api/v1/auth/refresh` và `POST /api/v1/auth/logout` sang phạm vi **`[KL]`**, gỡ biến thừa `JWT_REFRESH_EXPIRES_IN`. *Lý do:* giữ đúng báo cáo nghiệm thu cam kết v1.1, tránh code thêm bảng/Redis refresh rotation cuối kỳ.
- **`Q-05` = PA-A (`2026-12-10`):** Chuẩn hóa `ExportForEduZUseCase` khớp 100% SRS VII v1 (`$schema`, `ability_estimate`, `skill_profiles` object với `cefr_estimate: null` theo `Q-D`, `test_metadata`, `PRE_A1` → `'Pre-A1'`). *Lý do:* tuân thủ đúng hợp đồng M2M đã công bố.
- **`Q-06` (Student & Teacher — `2026-12-10`) & `DEF-028`:** `ProfileAccessGuard` trả `404` thống nhất chống dò MSSV (QĐ `#32`) và giới hạn `'me'` cho `STUDENT` (`403` cho role khác); báo cáo dùng `distinct: ['studentId']` hồ sơ mới nhất mỗi SV; kiểm tra trùng T2 khi GV A sửa/duyệt (`BR-27`: `≥ 0,85` chặn `422 DUPLICATE_AFTER_EDIT`, `0,65..<0,85` gắn cờ `SOFT`); `POST /api/v1/exam-rounds/:id/participants` thêm lẻ thí sinh theo `studentCode` (`DEF-028`) và ghi nhận bảng `roster_import_events` (`RosterImportEvent`).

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
- **File `.drawio` & ảnh `.png` cần xuất lại từ GUI / công cụ render (không tự sửa file nhị phân trong Wave 4):**
  - `design/class/TLCN.drawio.xml` & `design/class/TLCN-Trang-1..3.png`: bổ sung lớp `RosterImportEvent` + quan hệ với `ExamRound`/`User` và `{nullable}` cho `SkillProfile.cefrEstimate`, sau đó xuất lại PNG từ draw.io GUI.
  - `design/component-deployment/TLCN_Component_Deployment.drawio`, `TLCN_ComponentDiagram.png`, `TLCN_DeploymentDiagram.png`: sửa 7 nhãn `Nginx` → `Cloudflare Tunnel (cloudflared)` (Staging) và 3 nhãn `BullMQ` → `item_batch_jobs` / `review_notice_outbox` / `InProcessMailQueue` (`DG-05`), bỏ đường `/explanations/items/:itemId`, sau đó xuất lại 2 ảnh PNG từ draw.io GUI.
  - `design/sequence/SD_02..SD_09` (`SD_02_LamBaiThiThichUng`, `SD_03_ThemVaDuyetCauHoi`, `SD_04_XemKetQuaVaGiaiThichAI`, `SD_05_XemBaoCaoLopHoc`, `SD_07_ImportDanhSachThi`, `SD_08_QuenVaDatLaiMatKhau`, `SD_09_TaoLoSinhDeAI`): Phương đang chủ động cập nhật đồng bộ cả `.xml` + `.png` theo checklist bàn giao của Đăng (PR Wave 4 không sửa `design/sequence/`, giữ nguyên bản `develop`).
- **2 file `.docx` Final (`requirements/SRS_TLCN_v3.0.docx`, `requirements/20261016_MoHinhHoaYeuCau.docx`):** chờ người dùng duyệt bảng đề xuất phía trên trước khi chỉnh sửa.
- **Các hạng mục đang chờ Staging / Phương / GVHD (ngoài phạm vi Wave 4 của nhánh này):**
  - `T-W1-01` & `T-W1-05`: ký `tracking/COMMITMENT_BASELINE.md` (Gate `G1`) và thực hiện thực nghiệm người dùng thật (Gate `G7`).
  - `T-W1-03` & `T-W1-04`: tổng hợp nguồn AI log cũ từ máy Phương và hoàn thiện `tracking/weekly-log/Tuan-11.md` (phần Phương).
  - `T-W3-06`: chạy kiểm thử hồi quy 7 TC mới (`STU_026..028`, `TCH_023..025`, `AUTH_013`) trên môi trường Staging thật để đóng trạng thái `Not executed`.
  - `T-W4-04`: cập nhật `tracking/TRACKING.md` và `tracking/evidence-checklist.md` (phần Phương).
  - `T-W4-06`: tập dượt vấn đáp Gate `G10` (log Wave 4 đã được ghi nhận vào `tracking/AI_USAGE_LOG.md`).

## Cập nhật AI Usage Log tuần này?
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` cho mọi phần có AI hỗ trợ tuần này
- Tóm tắt phạm vi AI hỗ trợ tuần này: Hỗ trợ lập Feature Plan và triển khai Wave 2 (`P0-1..P0-6`), Wave 3 (`EduZ v1`, `ProfileAccessGuard`, reporting `distinct`, T2 edit check, Student/Teacher UX), dọn sạch lint BE (`738/738` tests), lập `SO_SANH_GIAI_PHAP_HIEN_CO.md` (`TC1`), dọn `DEFECT_LOG.md`, thêm 7 TC hồi quy (`101` TC), và đồng bộ Wave 4 bộ tài liệu text/sơ đồ/UI/skill/`f04`, `f05`, `f06-f07`, `f10` (log Wave 4 đã được ghi đầy đủ vào `tracking/AI_USAGE_LOG.md`).

## Kế hoạch tuần tiếp theo
- [x] **Hoàn tất nhánh Wave 2, Wave 3, `DEF-028`/`DEF-029`, Gate `G4`/`TC1`, zero-lint BE và Wave 4 đồng bộ tài liệu text/sơ đồ/UI/skill/feature-plans.**
- Xuất lại các ảnh sơ đồ `.drawio`/`.png` (`TLCN.drawio.xml`, `TLCN_Component_Deployment.drawio`, `SD_*.png`) và áp dụng bảng đề xuất vào 2 file `.docx` Final sau khi được duyệt.
- Thực hiện `T-W3-06` (chạy 7 TC hồi quy mới trên Staging), `T-W4-04` (`TRACKING.md`, `evidence-checklist.md`), `T-W4-06` (tập dượt vấn đáp Gate `G10`) và chốt Gate `G1`/`G7` với GVHD.

## Xác nhận
- Sinh viên: _____________ Ngày: _______
- GVHD (chữ ký/email xác nhận): _____________ Ngày: _______
