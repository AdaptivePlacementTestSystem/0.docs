# CLAUDE.md

File này hướng dẫn Claude Code (và mọi AI Agent khác) khi làm việc trong repo này.

## Bắt đầu từ đâu (Start Here)

- **Trước bất kỳ việc gì có ý nghĩa**, đọc kỹ `process/HUONG_DAN_RUBRIC_VA_TRACKING.md` — tài liệu nền giải thích vì sao dự án có hệ thống tracking này (rubric chấm điểm của Khoa) và toàn bộ bối cảnh.
- Dự án đã kích hoạt skill **`rubric-tracker`** tại `.agents/skills/rubric-tracker/SKILL.md` (hợp nhất vào repo `0.docs` theo `ISS-005`) — skill này tự động nhắc các hành vi bắt buộc bên dưới khi làm việc trên file dự án. Không tắt/bỏ qua skill này.
- File này (CLAUDE.md) là bản tóm tắt nhanh — **không thay thế** `HUONG_DAN_RUBRIC_VA_TRACKING.md` hay `tracking/DECISIONS_LOG.md`.

---

## Tổng quan hệ thống

**Adaptive Placement Test — hệ thống CAT-Rasch**: hệ thống kiểm tra xếp lớp tiếng Anh thích ứng (Computerized Adaptive Testing) dùng mô hình IRT Rasch, ánh xạ năng lực sang thang CEFR. Đồ án **Tiểu luận (TL)**, 2 thành viên, 12 tuần. Một số phần đánh dấu **[KL]** (Khóa luận) — ngoài phạm vi TL, không code trừ khi có quyết định mở rộng riêng (xem `DECISIONS_LOG.md`).

> ✅ **Trạng thái hiện tại (cập nhật 2026-12-13): `backend`, `frontend` và `0.docs` đã hợp nhất đầy đủ các module trên nhánh `develop` của tổ chức `AdaptivePlacementTestSystem`, hoàn tất UAT Staging (`12/12`) và kiểm chứng local `AUTH_013` bước 3–4 (`13/12`).**
> - **Backend (`AdaptivePlacementTestSystem/backend`):** đã hoàn thiện 14 thư mục module (`13` module nghiệp vụ: `auth`, `user-import`, `user-admin`, `exam-round`, `mail`, `item-bank`, `item-generation`, `llm-gateway`, `cat-engine`, `test-session`, `language-profile`, `ai-explainer` [giữ chỗ], `reporting`, và `health`; 19 Prisma migrations), đồng bộ `openapi.json`, đạt **`771/771` unit tests pass + `59/59` E2E (`0 skipped`)**, **`0` oxlint error/warning**. Đã merge các quyết định `C-1..C-5` (`DG-05` bỏ BullMQ, chuẩn hóa `CEFRConfidence` & khôi phục Redis miss), `Q-01..Q-06`, `D-01..D-05`, `Q1..Q6`, Phụ lục B và `DEF-028`.
> - **Frontend (`AdaptivePlacementTestSystem/frontend`):** đã hoàn thiện giao diện 3 role Student / Teacher / Admin (**43 `page.tsx`** + `error.tsx`/`not-found.tsx` và **8 BFF routes**) với `src/lib/api/schema.d.ts` sinh từ `openapi.json`, đạt **`380/380` unit tests pass + `6/6` Playwright `flows.spec.ts`**, đã merge Wave 2–3 (`P0-1..P0-6`, `Q-01..Q-06`, `DG-01`), `DEF-028`/`DEF-029` và CI Playwright.
> - **Tài liệu & Kiểm thử (`AdaptivePlacementTestSystem/0.docs`):** giữ bộ đặc tả, sơ đồ, kế hoạch tính năng, `101` test case YAML (`99 Pass`, `2 Suspended`) → `TLCN_TestCases.xlsx` và `DEFECT_LOG.md` (`11/11 Verified`). Luôn kiểm `git status` và đối chiếu mã nguồn thật khi cập nhật; không tự sửa 2 file `.docx` Final khi chưa có xác nhận của người dùng.

### Tech stack đã chốt (SRS Mục III; bản chuẩn `requirements/SRS_TLCN_v3.0.md`/`.docx`; bản cũ ở `_ARCHIVE_20261024/`)

| Thành phần | Công nghệ | Ghi chú |
|---|---|---|
| Backend | NestJS (TypeScript), Clean Architecture | Repo riêng (#48) + `@apt/shared-types` ghim Git tag `v3.1.0` (`git+https://github.com/AdaptivePlacementTestSystem/shared-types.git#v3.1.0`, #122), 14 thư mục module (`13` module nghiệp vụ: `auth`, `user-import`, `user-admin`, `exam-round`, `mail`, `item-bank`, `item-generation`, `llm-gateway`, `cat-engine`, `test-session`, `language-profile`, `ai-explainer`, `reporting`, và `health`) |
| Frontend | Next.js (TypeScript) | Repo riêng (#48); dùng `@apt/shared-types` cho enum và mã lỗi (#122), DTO sinh từ `openapi.json` (#51) |
| Database | PostgreSQL | Source of Truth (`backend/prisma/schema.prisma`, gồm `RosterImportEvent`, `ItemBatchJob`, `ReviewNoticeOutbox`) |
| Cache / State | Redis | State machine chống race-condition + L1 cache; lưới tạm import (TTL ~30 phút); OTP; hàng đợi sinh/kiểm lô AI dùng bảng PG `item_batch_jobs` có lease |
| Email | `MailPort` + SMTP (`nodemailer`); pilot staging chọn **Brevo SMTP Relay** | Mật khẩu tạm, OTP quên mật khẩu, email nhắc việc (polling 08:00 GMT+7) qua `InProcessMailQueue`, và transactional outbox `review_notice_outbox` cho đổi GV B; **`BullMQ` đã chuyển sang `[KL]` (`DG-05`)**. Tiểu luận **không** làm chuông thông báo thời gian thực (chỉ email + Hộp việc) |
| Mật khẩu / đăng nhập | argon2; mật khẩu tạm 12 ký tự; bắt buộc đổi lần đầu (`/change-password?first=1`); đăng nhập chỉ email + mật khẩu (SSO, `POST /auth/refresh`, `POST /auth/logout` thuộc `[KL]` theo `Q-04` PA-A) | Mật khẩu mới tối thiểu 8 ký tự, bắt buộc chữ thường, chữ hoa, chữ số, ký tự đặc biệt (đã chốt 09/11/2026, Q-4) |
| AI | Gemini (`gemini-3.5-flash-lite` + `gemini-embedding-001@768`) + Groq (`GROQ_MODEL=openai/gpt-oss-20b`, theo mặc định trong mã `.env.example`/`deploy/docker-compose.yml`, chốt 11/12/2026, cho kiểm tra độc lập G5) qua `llm-gateway` | Sinh câu hỏi + giải thích (cùng lời gọi), G5 2 lượt độc lập gom nhóm tối đa 5 câu/lượt, T3 embedding, hạn mức 50 câu / 250 lượt gọi AI mỗi lô; `ai-explainer` nối qua `llm-gateway` (`DG-02`); xem `plans/KE_HOACH_SINH_VA_DUYET_DE_AI.md` |
| Calibration (offline, KHÔNG chạy trong request path) | py-irt hoặc catR API | Docker sidecar riêng (`[KL]`, F-12) |
| Gateway / Ingress | **Cloudflare Tunnel (`cloudflared`)** trên Staging; Nginx giữ làm tham chiếu Production / `[KL]` | HTTPS TLS 1.2+ cho Staging 1 instance |

Module sinh câu hỏi bằng AI (`item-generation`, `F-23..F-28`) đã được triển khai và nghiệm thu trên `develop` theo DC-27…DC-45 / Q1–Q8: Admin tạo lô (AI sinh hoặc import file lưới tạm) → AI kiểm 3 điểm (C1/C2/C3) → Admin giao việc → GV A duyệt từng câu → GV B xác nhận từng câu → Admin kiểm tra và import (`FINAL_APPROVED`). Nguồn chân lý thiết kế: `plans/KE_HOACH_SINH_VA_DUYET_DE_AI.md` và `tracking/DECISIONS_LOG.md`. Đã UAT PASS trên Staging (`12/12/2026`, `13/16` hạng mục `PASS`, `11/11` defect `Verified`, `M9`/`M10` đạt chuẩn); hiện còn chờ xác nhận/ký GVHD cho Gate `G1`/`G2`, bật monitor 72 h `M5`, `G7` thực nghiệm người dùng thật và 2 bước UAT thiếu tài khoản mẫu (`STU_028` bước 1, `TCH_025` bước 4).

---

## Quy tắc bắt buộc riêng của dự án này (quan trọng hơn code)

1. **KHÔNG tự quyết định thay** bất kỳ lựa chọn nào ảnh hưởng khả năng mở rộng/bảo trì mà SRS hoặc Class Diagram chưa quy định rõ — đặt tên, cấu trúc module, pattern, mức coupling, field cứng, đổi schema... Phải **dừng lại**, trình bày ≥2 phương án kèm trade-off, hỏi qua `AskUserQuestion`. Đây là quy tắc **tuyệt đối, không ngoại lệ**. Xem ví dụ thật đã xảy ra (rất nhiều): `tracking/DECISIONS_LOG.md`.
2. **Ghi `tracking/AI_USAGE_LOG.md`** sau mỗi lần AI sinh/sửa code hoặc tài liệu dự án có ý nghĩa — bắt buộc cho TC2.3 (chống đạo văn), hội đồng có thể hỏi bất kỳ dòng nào.
3. **Trước khi code 1 F-ID/bugfix không tầm thường:** tạo `tracking/feature-plans/<slug>.md` từ `_template.md` (xem `tracking/PROMPT_TEMPLATE_FEATURE.md`).
4. **Quy ước ngôn ngữ tài liệu — đã chốt, không tự đổi:** UML diagram (`AdaptivePlacementTest.xml`, Class Diagram) giữ **tiếng Anh** mặc định (khớp định danh code thật); đặc tả `.docx`/SRS/toàn bộ hệ thống tracking giữ **tiếng Việt**. Chỉ dịch diagram sang tiếng Việt khi được yêu cầu rõ ràng ở đúng phiên đó, không suy diễn từ ngữ cảnh (xem `DECISIONS_LOG.md` #5/#7 — đã từng dịch rồi phải đảo ngược lại vì AI tự suy diễn sai).
5. Đọc `tracking/HUONG_DAN_BAO_CAO_TUAN.md` trước khi soạn/rà soát báo cáo tuần; đọc `tracking/GIT_CONVENTIONS.md` trước khi commit (khi đã có git).
6. Không tự bịa số liệu (KPI, coverage, kết quả khảo sát) vào `TRACKING.md` — để trống/"N/A" nếu chưa đo được.
7. **Đồng bộ tài liệu thiết kế:** mỗi khi chốt/đổi phạm vi, use case, Class Diagram, schema, API hoặc màn hình, phải rà soát **cả bộ** trong `0.docs/` (bảng "Bản đồ tài liệu" bên dưới: SRS, đặc tả UC, UC/Class/Sequence/Component/Deployment, cấu trúc dự án, mô tả luồng và màn hình, kế hoạch, `schema.prisma`) rồi `DECISIONS_LOG`/weekly-log. **Tài liệu CHƯA chốt:** AI chỉ lưu vào `drafts/`, không sửa bản chuẩn; khi người dùng chốt mới thay bản chuẩn, chuyển bản cũ vào `_ARCHIVE_<ngày>/` và ghi bảng lịch sử phiên bản. Tài liệu nào hoãn thì ghi "Nợ đồng bộ tài liệu" ở weekly-log. Chi tiết: mục 4b của skill `rubric-tracker`. Không tự sửa trực tiếp 2 file `.docx` Final khi chưa được yêu cầu rõ.

---

## CATEngine — 4 hành vi lõi (đã audit & chốt Tuần 1)

Chi tiết đầy đủ: `tracking/feature-plans/f03-cat-engine.md`, `design/catengine/Luong_Hoat_Dong_CATEngine.md`.

- **`pickNextSkill()`** — chọn kỹ năng kế tiếp (Vocabulary/Grammar; Writing không thuộc TL v3.0); **round-robin cố định** (chốt qua `AskUserQuestion`, SRS không tự quy định con số này — đừng suy đoán lại).
- **`selectNextItem()`** — **Randomized Top-5 b-matching**: lọc Top-5 item `status='FINAL_APPROVED'` theo `|b_i − θ̂|` tăng dần, chọn ngẫu nhiên đều 1 trong 5 (chống lộ đề). Guard bắt buộc filter `FINAL_APPROVED` ở tầng Repository, không phải ở service. Vòng đời `Item` (một chiều): `DRAFT` → `FIRST_APPROVED` (GV A) → `SECOND_APPROVED` (GV B) → `FINAL_APPROVED` (Admin import); `REJECTED` do người loại, `AI_REJECTED` do máy loại; chỉ `FINAL_APPROVED` được CAT chọn.
- **`computeEAP()`** — Expected A Posteriori, **lưới đều 41 điểm θ ∈ [−4, +4], bước 0,2** (tổng đều trên lưới (Riemann), mọi điểm cùng trọng số; không nhân ½ ở hai đầu mút, P3 11/12/2026; không phải Gaussian–Hermite quadrature; DC-26, Quyết định #101), Prior N(0,1); clip θ về [−4, +4]; sàn SE ≥ 0.1. **Tiểu luận không dùng MLE fallback** (chốt 11/12/2026, SRS Mục 4.3): EAP với prior không phân kỳ khi toàn đúng/toàn sai.
- **`checkStoppingCriterion()`** — dừng khi (theo thứ tự ưu tiên): SE < 0.45, HOẶC Outlier Early Stop (θ > 1.5 hoặc θ < −2.5 kèm `ΔSE < 0.01` trong 3 câu liên tiếp theo SRS Mục 4.5, sau ≥8 câu), HOẶC đủ 25 câu, HOẶC hết hạn phiên: `expires_at = min(startedAt + durationMinutes của kỳ thi, closesAt)`; `durationMinutes` mặc định 45 (5–180). Quá hạn: ≥ 8 câu ⇒ `COMPLETED` + `TIMEOUT`, ít hơn ⇒ `ABANDONED` (không tạo `LanguageProfile`, trả `sessionStatus: 'ABANDONED'` theo `Q-03` PA-A). `CEFRConfidence`: `HIGH` (`SE < 0.45`), `MEDIUM` (`0.45 <= SE < 0.60`), `LOW` (`SE >= 0.60`), fallback `priorSD = 1.0` (`C-4`). Kỹ năng đến lượt hết câu `FINAL_APPROVED` ⇒ chuyển kỹ năng còn lại; cả hai hết ⇒ `ITEM_BANK_BOUNDARY` (chốt 11/12/2026). Nguồn chuẩn: SRS Mục 4.5 và `decisions/20261203_QUYET_DINH_CHOT_NGUONG_SE_045.md` — khi lệch, SRS thắng.
- **Tham số cấu hình** (đặt trong `ConfigService`/env, **KHÔNG hardcode** — SRS tự ghi chú các số này sẽ đổi sau khi có dữ liệu calibration thật): θ₀ = **−0.5** (không phải 0.0), ngưỡng SE **0.45**, ngưỡng SE trung bình **0.60**, `priorSD` **1.0**, max items **25**, min items trước khi Early Stop có hiệu lực **8**, khoảng `irt_b` hợp lệ của Item Bank `b_min = −4, b_max = +4` (DC-34, #107). Khi Redis cache miss, khôi phục đồng bộ `theta`, `se`, `lastSkillPicked`, `thetaInit`, `priorSD`, `itemsAdministered` từ PostgreSQL (`C-4`).
- Với mọi thay đổi liên quan thuật toán này (Rasch/EAP/quadrature/stopping): **luôn đối chiếu công thức với SRS trước khi merge**, viết ≥3 test case bắt buộc (toàn đúng, toàn sai, xen kẽ — SRS Mục 4.3 đã tự liệt kê).

---

## Class Diagram — nhóm entity chính

> **Lưu ý (M4, đối chiếu 11/12/2026):** `AuthProvider`/`JwtAuthProvider`, `PasswordResetService`, `MailPort`, `AIExplainerService` và `ClassReport` (`<<service>>`) là tên khái niệm/dịch vụ trong SRS, **không** được vẽ trên Class Diagram hiện hành (`TLCN.drawio.xml`, `ClassDiagram.puml`). Mã thật: `ForgotPasswordUseCase`/`ResetPasswordUseCase` (module `auth`), `modules/mail/domain/ports/mail.port.ts`, entity `class-report.entity.ts` (module `reporting`); module `ai-explainer` hiện rỗng (lời giải sinh trong `item-generation` qua `llm-gateway`).

Đầy đủ: `design/class/Mo_ta_So_do_Lop_ClassDiagram.md`; số class/enum thay đổi theo từng phiên nên **không ghi cứng ở đây** — đếm từ sơ đồ hiện hành (sơ đồ draw.io `design/class/TLCN.drawio.xml` — bản gọn 3 trang cập nhật 26/10/2026 (bản cũ ở `_ARCHIVE_20261026/`), ảnh xem trước `TLCN-Trang-1…3.png` dựng bằng script, cần xuất lại từ draw.io; Component và Deployment ở `design/component-deployment/`).

- **User/Actor:** `AuthProvider` (interface; gói TL chỉ có `JwtAuthProvider`, đăng nhập chỉ email + mật khẩu; EduZ SSO thuộc Khóa luận), `User` (abstract; role qua enum `UserRole`: `STUDENT`/`TEACHER`/`ADMIN`; `EDUZ_SERVICE` chỉ là role của API Key cho EduZ, không phải dòng trong bảng `users`; có `mustChangePassword`, `isActive`). **Không còn `Institution`** (hệ thống đơn trường, DC-19).
- **Kỳ thi & import (tên đề xuất):** `ExamRound`, `ExamRoundParticipant`, `RosterImportEvent` (`operationId` idempotency lưu danh sách thi), `ExamRoundStatus` (DRAFT/SCHEDULED/OPEN/CLOSED, chuyển lazy); `TestSession` gắn `examRoundId` và `expiresAt`; import theo lưới tạm Redis (bấm Lưu mới ghi DB) hoặc thêm lẻ thí sinh qua `POST /exam-rounds/:id/participants` (`DEF-028`); `PasswordResetService` (OTP 6 số), `MailPort`.
- **Session/CAT:** `TestSession`, `CATEngine` (`<<service>>`, không lưu state), `EAPComputationState`, `AbilityEstimate`, `SessionResponse`, `SessionCacheState` (Redis)
- **Item Bank:** `Item` (dùng 3 enum: `Skill` / `CEFRLevel` / `ItemStatus`; **không có `source`**: nguồn câu hỏi nằm ở `ItemBatch.source` với enum `ItemBatchSource` = `AI_GENERATED`/`IMPORTED`; `Item.batchId` bắt buộc, câu seed thuộc các lô seed `IMPORTED`/`DONE`, mỗi bộ nguồn một lô)
- **Lô câu hỏi và duyệt:** `ItemBatch` (trạng thái lô: `GENERATING|IMPORTING` → `CHECKING` → `READY_TO_ASSIGN` → `IN_REVIEW` → `READY_TO_FINALIZE` → `FINAL_CHECKED` → `PARTIALLY_IMPORTED` | `DONE`; `FAILED` kèm `failureReason`, `PARTIAL`; `confirmerId` cho một GV B chung toàn lô; giới hạn 50 câu / 250 lượt AI), **giao việc theo lô/câu, không còn gói** (quyết định 03/11 và Q1–Q8 ngày 25–28/11/2026): `Item.reviewerId` (GV A theo câu) và `ItemBatch.confirmerId` (một GV B chung cho toàn lô, khác mọi A); kết quả hai vòng nằm trong `Item.firstReview` (`FirstReviewDetail`: `dueAt`, `action`, `reviewedAt`, `comment`, `originalSnapshot`) và `Item.secondReview` (`SecondReviewDetail`: `dueAt`, `action`, `confirmedAt`, `comment`; comment bắt buộc sau trim khi `REJECT`/`REMOVE`/Admin soft-reject); `ItemCheckResult` (C1/C2/C3; `PASS|SOFT|HARD`, `ItemCheckReasonCode`), `ItemEmbedding` (vector `Float[]`, cosine tính trong ứng dụng, không dùng pgvector), `ItemBatchJob` (hàng đợi PG có lease cho `GENERATE`/`CHECK`), `ReviewNoticeOutbox` (`review_notice_outbox` — transactional outbox đổi GV B có lease/lastError/sentAt/DEAD), `ItemReviewEvent` (nhật ký kiểm toán 12 `ReviewAction`: `APPROVE`, `REJECT`, `CONFIRM`, `REMOVE`, `CONFIRM_ALL`, `IMPORT`, `ASSIGN`, `REASSIGN`, `REASSIGN_CONFIRMER`, `UPDATE_DUE_DATE`, `ACCEPT_FLAG`, `CANCEL_PENDING`; các sự kiện cấp lô `CONFIRM_ALL`, `UPDATE_DUE_DATE`, `CANCEL_PENDING`, `REASSIGN_CONFIRMER` dùng `itemId = null` kèm `details`; không dùng `EDIT`; `batchRevision` tính SHA-256 động không thêm cột DB). Chi tiết: `decisions/20261128_BAN_CHOT_QUYET_DINH_THONG_NHAT_NHOM.md` và `decisions/20261127_BO_SUNG_Q1_Q8_VONG_DOI_LO_VA_API.md`.
- **AI:** `AIExplainerService` — `explain(item: Item): Explanation`, gắn `Item`, **sinh cùng lúc sinh câu hỏi** (cùng lời gọi sinh câu của lô, **không lazy**; file import **bắt buộc** có lời giải, dòng thiếu bị loại `EXPLANATION_REQUIRED`; sinh bù lời giải là `[KL]` (Q-06 B5, 10/12/2026)), lưu bảng `explanations`, **1 lần/Item**, dùng chung cho mọi SV — SV chỉ xem qua `GET /sessions/:id/review` sau khi hoàn thành phiên thi (đã xóa endpoint `/explanations/items/:itemId` theo `Q-01` PA-B). Mọi lời gọi AI đi qua LLM Gateway
- **Report:** `LanguageProfile` (aggregate root, có `exportForEduZ()` xuất JSON v1 với `skill_profiles.<skill>.cefr_estimate = null`, `PRE_A1` → `'Pre-A1'`, bảo vệ bởi `EduzApiKeyGuard` fail-closed `503`/`401` theo `Q-02`/`Q-05`; `ProfileAccessGuard` chống dò MSSV trả `404` và giới hạn `'me'` cho `STUDENT` theo `Q-06`), `ClassReport` (`<<service>>`, `distinct: ['studentId']`)
- **Đã loại khỏi phạm vi TL (không còn trong Class Diagram):** `EduZServiceAccount`, `Institution`, `ItemBank` (`findForCAT` chuyển sang `Item`), `EduZSSOAdapter`/`EduZSSOClient`. TL chỉ dùng API Key cấu hình qua Guard/Middleware cho EduZ, không tạo bảng riêng.

Phân quyền (DC-18, DC-19, DC-27…DC-45, Q1–Q8 ngày 25–27/11 — thay quyết định Tuần 1 về `institution_id`): hệ thống **đơn trường**, 3 role `STUDENT`/`TEACHER`/`ADMIN`. `TEACHER` xem kết quả (báo cáo thống kê lọc theo kỳ, hồ sơ SV, đổi/quên mật khẩu) và, **khi Admin giao việc**, làm **GV A** (sửa câu `DRAFT`, duyệt hoặc từ chối từng câu được giao) hoặc **GV B** (một người chung cho lô tại `ItemBatch.confirmerId`, xác nhận hoặc loại bỏ câu `FIRST_APPROVED`, không sửa, không trả về A); GV xem ngân hàng câu hỏi ở chế độ chỉ xem (câu liên quan). Không có role riêng "Trưởng bộ môn". `ADMIN` = Admin của trường, kế thừa `User` và có quyền xem như `TEACHER` qua API quản trị riêng (nhưng **chỉ `TEACHER` trực tiếp thực hiện vòng duyệt A/B**): tạo lô câu hỏi (AI hoặc import file), giao việc (`assign-preview`/`assign`), giao lại A (`DRAFT` kèm `reason`), đổi B (`reassign-confirmer` kèm `reason`), chỉnh hạn (kèm `reason`), hủy tồn đọng (`cancel-pending` kèm `reason`), kiểm tra C3 (chỉ khi không còn `DRAFT`/`FIRST_APPROVED`) và import cuối, xem câu `AI_REJECTED`; tạo/công bố/đóng kỳ thi, import danh sách thi, import + quản lý tài khoản SV và GV, nâng/thu hồi Admin (không thu hồi Admin cuối). **Admin không sửa nội dung câu và không gõ câu bằng form; GV không import đề.** Admin đầu tiên tạo bằng script cài đặt (trước các lô seed).

---

## Bản đồ tài liệu (đọc theo nhu cầu)

Bộ tài liệu chuẩn nằm trong repo `0.docs/` (bản mới nhất duy nhất). Chưa chốt → `drafts/`. Bản cũ → `_ARCHIVE_20261024/`. Nhật ký và theo dõi nằm tại `0.docs/tracking/` và skill nằm tại `0.docs/.agents/skills/rubric-tracker/SKILL.md`.

| Tài liệu | Nội dung |
|---|---|
| `requirements/SRS_TLCN_v3.0.md` / `.docx` | **SRS bản chuẩn** (nghiệp vụ, DB, API, quyền, BR-01…BR-30). Không tự sửa `.docx` Final khi chưa có xác nhận |
| `requirements/20261016_MoHinhHoaYeuCau.docx` | Đặc tả 30 Use Case (mã kỳ thi UCADM15–17). Không tự sửa `.docx` Final khi chưa có xác nhận |
| `design/usecase/AdaptivePlacementTest.xml` | Use Case Diagram (XMI text, sửa bằng script được) |
| `design/class/` | Class Diagram: `TLCN.drawio.xml` + `.png` (bản gọn), `ClassDiagram.puml/.mmd`, `Mo_ta_So_do_Lop_ClassDiagram.md`, `schema.prisma` (khớp 100% với `backend/prisma/schema.prisma`) |
| `design/sequence/SD_01…SD_15.xml` | Sequence Diagram (XMI Enterprise Architect) kèm ảnh `.png` dựng bằng `design/sequence/_tools/render_sd.py` (ảnh dựng từ XML, không phải ảnh xuất từ EA); đã đồng bộ 11/11/2026, còn một số ghi chú `[cho xac nhan]` ở SD_03 và SD_11; 14/11/2026 thêm SD_13 (quản lý tài khoản), SD_14 (khóa, gửi lại mật khẩu, nâng/thu hồi Admin), SD_15 (tổng quan Admin) và cập nhật SD_01, SD_06 bằng `_tools/sd_build.py` + `build_sd_20261114.py` |
| `design/component-deployment/` | Component và Deployment Diagram + mô tả |
| `design/structure/` | Cấu trúc dự án đích và cấu trúc thực tế backend/frontend |
| `design/ui/` | Mô tả luồng theo role và màn hình chi tiết cho AI sinh UI; danh sách màn hình |
| `design/catengine/Luong_Hoat_Dong_CATEngine.md` | Luồng CAT Engine (số liệu minh họa) |
| `plans/` | Kế hoạch nghiệp vụ import/kỳ thi, sinh và duyệt đề AI; `cicd/` (CI/CD); `item-bank-data/` (nguồn câu hỏi, bản quyền) |
| `decisions/` | Bản chốt nhóm 28/11 (`20261128_BAN_CHOT_QUYET_DINH_THONG_NHAT_NHOM.md`), bổ sung Q1–Q8 27/11, bản chốt 16/10, phân tích shared-types (#122) |
| `process/` | Hướng dẫn rubric và tracking, playbook, quy trình nhóm |
| `drafts/` | Tài liệu **chưa chốt**; `cho-xac-nhan/` là kế hoạch Tuần 4 chờ xác nhận còn dùng hay không |
| `Rubric_Do_An_Mon_Hoc_CNPM_sinhvien.docx` | Rubric của Khoa (bản local, không nằm trong repo) |
| `tracking/DECISIONS_LOG.md` | **Đọc trước khi tự quyết định điều chưa rõ** — lịch sử quyết định kèm lý do |
| `tracking/TRACKING.md`, `COMMITMENT_BASELINE.md`, `weekly-log/`, `feature-plans/`, `AI_USAGE_LOG.md` | Dashboard, cam kết Bước 3 (gate G1), nhật ký tuần, kế hoạch tính năng, nhật ký AI |

---

*File này canonical tại `AdaptivePlacementTestSystem/0.docs/CLAUDE.md`. Chỉ cập nhật khi tech stack/quy tắc dự án đổi thật — các quyết định nhỏ, cụ thể thuộc về `tracking/DECISIONS_LOG.md`, không viết vào đây.*
