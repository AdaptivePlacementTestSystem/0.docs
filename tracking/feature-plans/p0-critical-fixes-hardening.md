# Kế hoạch triển khai: Đợt vá 5 nhóm lỗi P0 & gia cố trước bảo vệ (P0 hardening)

- Slug: `p0-critical-fixes-hardening`
- F-ID (SRS Mục IX) hoặc mô tả vấn đề nếu là bugfix: Đợt vá 5 nhóm lỗi nghiêm trọng **P0-1, P0-2, P0-3, P0-4 (phần còn lại), P0-6** phát hiện trong kiểm toán mã nguồn ngày `10/12/2026` trên nhánh `develop` (sau khi PR #23 `backend@70a86c7` đã giải quyết **P0-5** và **2/3 lỗi P0-4**).
- Phạm vi: ☑ Tiểu luận (TL)  ⬜ Đặc tả Khóa luận (KL) — đối chiếu bảng "Must-Have TL vs Spec KL", SRS Mục XIV
- Ngày tạo kế hoạch: `2026-12-10`
- Người phụ trách: Đăng
- Tuần thực hiện (link): `tracking/weekly-log/Tuan-13.md` (07/12 – 13/12/2026)

> Kế hoạch này được lập **trước khi sửa mã**, theo `tracking/PROMPT_TEMPLATE_FEATURE.md`, cho đợt vá P0 thuộc Wave 2 (`T-W2-01` → `T-W2-05`) trong `workspace_docs/20261210_TRACKING_CHUAN_HOA_RUBRIC_VA_VA_LOI.md`. Các quyết định `Q-01`, `Q-02`, `Q-03`, `Q-05` và phần Student & Teacher của `Q-06` đã được Đăng chốt ngày `2026-12-10` và ghi vào `tracking/DECISIONS_LOG.md`; các mục `Q-04`, phần Admin của `Q-06`, `Q-07` **không** thuộc phạm vi kế hoạch này và vẫn chờ Phương chốt.

## 1. Tham chiếu bắt buộc

- **SRS v3.0 (`requirements/SRS_TLCN_v3.0.md`):**
  - **Mục 4.5 — Stopping Criterion:** luật **K5 / BR-11**: phiên thi kết thúc do `TIMEOUT` khi số câu đã làm `< 8` (giá trị cấu hình `cat.boundaryMinItems`) **không** được tạo hồ sơ năng lực; phiên chuyển `ABANDONED` thay vì `COMPLETED`, để không "báo khống" năng lực từ mẫu quá nhỏ.
  - **Mục 9b.11 — Giải thích đáp án:** lời giải AI được sinh **cùng lúc tạo đề** và lưu cùng câu hỏi; **không** sinh lazy (nóng) tại thời điểm thí sinh đang thi — vừa sai thiết kế, vừa tạo bề mặt lộ đáp án.
  - **Mục 15.1–15.4 — Auth & bảo mật:** `mustChangePassword` phải chặn sớm ở phía FE (luồng BR-05/BR-06); **Item Protection** không cho lộ đáp án/giải thích khi phiên đang thi; hợp đồng M2M **EduZ** dùng header `X-Eduz-API-Key`, so sánh thời gian hằng, không có secret mặc định trong mã.
  - **Mục IV — State Machine CAT:** mỗi phiên chỉ ở một trong hai trạng thái `READY_FOR_NEXT` (đã nhận câu trả lời, chờ lấy câu kế) hoặc `WAITING_FOR_ANSWER` (đã phát câu, chờ nộp); nộp bài chỉ hợp lệ khi đang `WAITING_FOR_ANSWER` và đúng `currentItemId`. Khi **Redis miss**, phải chống nộp trùng bằng dữ liệu bền vững trong PostgreSQL.
- **Class Diagram / Modules liên quan (tên lớp, quan hệ):**
  - `EduzApiKeyGuard` (`language-profile/presentation/guards`) — guard M2M độc lập, đọc cấu hình qua `ConfigService`.
  - `AiExplainerModule` → `AiExplainerController` → `ExplainItemUseCase` → `GeminiFlashProvider` (`ai-explainer`); `ItemBankModule` → `GenerateExplanationUseCase` **phụ thuộc** `GeminiFlashProvider`, nên module `ai-explainer` không được xóa toàn bộ.
  - `TestSessionController` → `SubmitResponseUseCase` → `PrismaTestSessionRepository` (Repository pattern bọc Prisma) + `RedisSessionCacheService` + `ComputeResultUseCase` (`test-session`).
  - FE: `toCurrentUser` (`src/lib/auth/user.ts`), `requireUser`/`getSessionUser` (`src/lib/auth/session.ts`), `ExamRunner` (`src/features/exam/exam-runner.tsx`), `src/app/page.tsx`.
- **Interface/pattern có sẵn cần tuân theo:**
  - **Clean Architecture:** UseCase không gọi `PrismaService` trực tiếp; mọi truy cập dữ liệu đi qua `PrismaTestSessionRepository` (thêm `abandon(...)` cùng chỗ với `complete(...)`).
  - **DI qua NestJS `ConfigService`:** đọc `cat.boundaryMinItems` (mặc định `8`), **không hardcode `8`** trong UseCase — đồng bộ với `check-stopping-criterion.use-case.ts:50`, `session-cleanup.service.ts:46`, `get-active-session.use-case.ts:34`.
  - **OpenAPI contract-first:** sửa `backend/src/openapi/contract.ts` → tái sinh `openapi.json` → tái sinh FE `src/lib/api/schema.d.ts`; không sửa tay file generated.
- **Tiêu chí rubric bị ảnh hưởng:**
  - `TC2.1` — mã nguồn phải khớp SRS/thiết kế (K5 `< 8`, không lazy AI, state machine, item protection); mọi thay đổi thiết kế có lý do trong `DECISIONS_LOG.md`.
  - `TC2.3` — cập nhật `tracking/AI_USAGE_LOG.md` cho phiên dùng AI (ngày, công cụ/model, phạm vi, prompt gốc).
  - `TC2.4` — **0 secret hardcode** (xóa `'eduz-secret-key-change-in-prod'`), `lint`/`format:check` sạch, commit tách theo nhóm lỗi đúng `GIT_CONVENTIONS.md`.
  - `TC2.5` — mỗi lỗi P0 phải có unit test đi kèm trong cùng lần sửa (đỏ → xanh), không nộp test bổ sung sau.

## 2. Thiết kế OOP dự kiến

### 2.1. Nhóm `P0-1` — `EduzApiKeyGuard` fail-closed, xóa secret fallback

- **Hiện trạng (đã đối chiếu mã):** `backend/src/modules/language-profile/presentation/guards/eduz-api-key.guard.ts:20-23` gán `validApiKey = configService.get('EDUZ_API_KEY') || process.env.EDUZ_API_KEY || 'eduz-secret-key-change-in-prod'` → secret mặc định nằm trong mã công khai, ai đọc repo cũng gọi được endpoint M2M. `EDUZ_API_KEY` khai báo `optional()` trong `validation.schema.ts`.
- **Thiết kế dự kiến:**
  - Bỏ hẳn fallback; lưu `validApiKey: string | null` (null khi chưa cấu hình) trong constructor — **không** throw lúc khởi động, để web thi cử vẫn boot bình thường (PA-A đã chốt).
  - Trong `canActivate`: nếu `validApiKey === null` → `throw new ServiceUnavailableException('Chưa cấu hình EDUZ_API_KEY...')` (**503**, fail-closed, không lộ chi tiết cấu hình nội bộ). Nếu có key mà header thiếu/sai → giữ `UnauthorizedException` (**401**) như hiện tại.
  - Giữ nguyên `timingSafeEqual` + kiểm tra độ dài buffer trước khi so sánh (tránh ném `RangeError` và tránh timing leak).
  - Không đổi `validation.schema.ts` (PA-A không yêu cầu `min(32)`), nhưng thêm unit test khẳng định **không còn chuỗi secret** trong file nguồn.
- **Pattern:** Guard (NestJS `CanActivate`) + DI `ConfigService`. Trạng thái "chưa cấu hình" là **trạng thái hợp lệ của hệ thống**, không phải lỗi khởi động → thể hiện bằng nhánh 503 tường minh thay vì `throw` trong constructor.
- **File dự kiến:** `eduz-api-key.guard.ts`; test mới `eduz-api-key.guard.spec.ts`.

### 2.2. Nhóm `P0-2` — Gỡ endpoint lời giải lazy (`GET /api/v1/explanations/items/:itemId`)

- **Hiện trạng:** `AiExplainerController` (`ai-explainer.controller.ts:13-23`) chỉ có `JwtAuthGuard`, **không** `@Roles`, **không** kiểm tra phiên đã kết thúc → bất kỳ user đăng nhập nào cũng đọc được lời giải của câu đang thi (lộ đáp án). `ExplainItemUseCase` gọi AI sinh lời giải **lazy** tại runtime, trái SRS 9b.11. FE không gọi endpoint này (SV xem lời giải qua `/sessions/:id/review`). Path đã có trong `openapi` (`contract.ts:87`).
- **Thiết kế dự kiến:**
  - Xóa `AiExplainerController` và `ExplainItemUseCase` (khỏi `providers`/`exports`/`controllers` của `AiExplainerModule`); **giữ module** và **giữ export `GeminiFlashProvider`** vì `item-bank/application/use-cases/generate-explanation.use-case.ts:2,29` đang inject provider này cho luồng sinh lời giải **lúc tạo đề**.
  - Xóa path `/explanations/items/{itemId}` khỏi `contract.ts`; tái sinh `openapi.json` và FE `schema.d.ts` (không sửa tay).
  - Cập nhật `docs`/`TECH_DEBT` nếu còn mô tả endpoint (rà `grep -r "explanations/items"`).
- **Pattern:** giữ **Open/Closed** ở mức module — module `ai-explainer` trở thành "provider nhà cung cấp LLM" cho các module khác, không còn là feature HTTP độc lập. Đây là hệ quả trực tiếp của PA-B (xóa hẳn endpoint) và là lý do **không** chọn PA-A/PA-C.
- **File dự kiến:** `ai-explainer.module.ts`, xóa 2 file controller/use-case (+ spec nếu có), `backend/src/openapi/contract.ts`, `backend/openapi.json`, `frontend/src/lib/api/schema.d.ts`.

### 2.3. Nhóm `P0-3` — Luật K5 `< 8` câu khi `TIMEOUT` (BE + FE)

- **Hiện trạng:** `submit-response.use-case.ts:138-145` gọi thẳng `computeResultUseCase.execute(...)` mỗi khi `stoppingCheck.shouldStop`, kể cả khi lý do là `TIMEOUT` và `allHistory.length < 8` → tạo `LanguageProfile` từ mẫu quá nhỏ, trái SRS 4.5/BR-11. Response nộp bài (`SubmitSessionResponseDto`, `FinishedSessionDto`) không có thông tin để FE phân biệt "bỏ dở" với "hoàn thành".
- **Thiết kế dự kiến:**
  - Thêm method `abandon(sessionId: string, stoppingReason: StoppingReason): Promise<void>` trên `PrismaTestSessionRepository`, đặt cạnh `complete(...)` (`prisma-test-session.repository.ts:181-197`): `status: 'ABANDONED'`, `stoppingReason`, `completedAt: new Date()`, **không** ghi `thetaFinal`/`seFinal`.
  - `SubmitResponseUseCase` inject thêm `@Optional() ConfigService` (optional để không phá các test/khởi tạo cũ) và đọc `cat.boundaryMinItems` với mặc định `8`. Khi `stoppingCheck.reason === 'TIMEOUT'` **và** `allHistory.length < minItems`: gọi `sessionRepository.abandon(...)` + `cacheService.deleteState(sessionId)`, **không** gọi `computeResultUseCase`, trả `sessionStatus: 'ABANDONED'`.
  - Trường hợp còn lại giữ nguyên: `COMPLETED` (có `LanguageProfile`) → `sessionStatus: 'COMPLETED'`; chưa dừng → `'IN_PROGRESS'`.
  - `TestSessionController`: thêm `sessionStatus?: 'IN_PROGRESS' | 'COMPLETED' | 'ABANDONED'` vào `SubmitSessionResponseDto` (trả trong `POST /sessions/:id/responses`) và vào `FinishedSessionDto` (trả trong `GET /sessions/:id/next-item` khi hết phiên). Tái sinh OpenAPI + FE type.
  - FE `ExamRunner`: đọc `sessionStatus` ở **cả 3 điểm** — kết quả `submitResponse`, `getNextItem` trả `kind: 'finished'`, và `onExpired` khi `session.itemCount < 8` (client-side fallback khi mất mạng/không kịp gọi BE) → `router.replace('/student/dashboard')` kèm thông báo "phiên thi đã bỏ dở do chưa đủ số câu tối thiểu", **không** điều hướng vào `/student/results/:id`.
- **Pattern:** Repository (thêm `abandon` cùng mức trừu tượng với `complete`) + DI `ConfigService` (ngưỡng cấu hình) + **mở rộng hợp đồng API có kiểm soát** (field optional, không phá client cũ).
- **File dự kiến:** `submit-response.use-case.ts`, `prisma-test-session.repository.ts`, `test-session.controller.ts`, `backend/src/openapi/contract.ts`, `frontend/src/lib/api/schema.d.ts`, `frontend/src/features/exam/exam-runner.tsx`.

### 2.4. Nhóm `P0-4` (phần còn lại) — Siết State Machine CAT & chống nộp trùng khi Redis miss

- **Hiện trạng:** `submit-response.use-case.ts:66-75` chỉ chặn khi `cacheState.state === 'WAITING_FOR_ANSWER'` **và** `currentItemId !== dto.itemId`; nếu `cacheState.state === 'READY_FOR_NEXT'` (SV nộp 2 lần liên tiếp) thì **lọt**, và nếu `cacheState === null` (Redis miss) thì **không kiểm tra gì**. Hai lỗi còn lại của P0-4 (`lastSkillPicked`, `itemsAdministered`) đã được vá trong `backend@e95127d`.
- **Thiết kế dự kiến:**
  - Khi `cacheState` tồn tại: chỉ chấp nhận `state === 'WAITING_FOR_ANSWER'`; mọi trạng thái khác → `BadRequestException` ("Phiên đang chờ câu kế tiếp, không nhận câu trả lời"). Vẫn kiểm tra `currentItemId === dto.itemId`.
  - **Luôn** kiểm tra trùng ở tầng bền vững: nếu `dto.itemId` đã có trong `session.responses` → `BadRequestException` (chống nộp trùng kể cả khi Redis miss; dựa trên `UNIQUE(session_id, item_id)` đã có theo QĐ #16).
  - Nếu item đã tải được: kiểm tra `item.status === FINAL_APPROVED` trước khi ghi nhận (chỉ câu đã duyệt cuối mới được tính vào CAT — SRS Mục IV).
  - Không đổi thứ tự "đọc DB → đọc cache → validate → ghi" để giữ tính idempotent của `recordResponse`.
- **Pattern:** đưa các bất biến nghiệp vụ vào **một khối guard đầu UseCase** (fail-fast), không rải rác; tận dụng ràng buộc DB làm lớp bảo vệ cuối (defense in depth) thay vì tin tuyệt đối vào Redis.
- **File dự kiến:** `submit-response.use-case.ts`.

### 2.5. Nhóm `P0-6` — FE chặn sớm `mustChangePassword` + chuẩn hóa Prettier

- **Hiện trạng:** `toCurrentUser` (`src/lib/auth/user.ts:13-26`) **bỏ rơi** `mustChangePassword` dù `/auth/login` và `/auth/me` có trả; `requireUser` (`src/lib/auth/session.ts:33-44`) chỉ kiểm tra role → user buộc đổi mật khẩu vẫn vào được dashboard/layout cho đến khi backend trả 403. `frontend/scripts/merge-admin-exam-spec.cjs` fail `prettier --check`.
- **Thiết kế dự kiến:**
  - `CurrentUser` (`src/lib/api/types.ts`) thêm `mustChangePassword?: boolean`; `toCurrentUser()` map `Boolean(raw.mustChangePassword)` (giữ optional để không phá các payload cũ `{sub, email, role}`).
  - `requireUser()`: sau khi có `user`, nếu `user.mustChangePassword === true` → `redirect('/change-password?first=1')` **trước** khi kiểm tra audience (tránh vòng redirect do role không khớp).
  - `src/app/page.tsx`: nhánh điều hướng theo role cũng redirect sớm về `/change-password?first=1` khi cờ bật.
  - Chạy Prettier chuẩn hóa `scripts/merge-admin-exam-spec.cjs` (chỉ format, không đổi logic).
- **Pattern:** normalize ở **biên dữ liệu** (`toCurrentUser` là adapter duy nhất từ payload backend → `CurrentUser`), policy điều hướng tập trung ở `requireUser` thay vì rải `if` trong từng page.
- **File dự kiến:** `src/lib/auth/user.ts`, `src/lib/auth/session.ts`, `src/lib/api/types.ts`, `src/app/page.tsx`, `scripts/merge-admin-exam-spec.cjs`.

### 2.6. Điểm mở rộng cho KL

- **`P0-1`:** khi EduZ bàn giao secret thật, chỉ cần set `EDUZ_API_KEY` — không sửa guard. Nếu KL cần nhiều client M2M/rotation key, thay `validApiKey: string` bằng `ApiKeyStore` (interface) đọc từ secret manager; guard hiện tại đã tách biệt nên chỉ thay nguồn key.
- **`P0-2`:** module `ai-explainer` sau khi gỡ HTTP vẫn là điểm cắm provider LLM; KL có thể thêm provider mới (Groq/local) sau interface mà không đụng `item-bank`.
- **`P0-3`:** `abandon()` là điểm mở rộng cho các lý do bỏ dở khác (mất kết nối, admin đóng kỳ) — thêm nhánh gọi cùng method, không nhân bản logic trong `SubmitResponseUseCase`. Ngưỡng `cat.boundaryMinItems` đã cấu hình hóa nên KL có thể thử nghiệm ngưỡng khác mà không sửa mã.
- **`P0-4`:** nếu KL chuyển sang state machine đầy đủ (event sourcing/outbox), khối guard hiện tại trở thành `SessionStatePolicy` (domain policy) — tách được mà không đổi controller.
- **`P0-6`:** chính sách bắt đổi mật khẩu định kỳ (KL) chỉ cần thêm một policy trong `requireUser`, dùng lại cờ đã normalize.

### 2.7. Rủi ro "khó update về sau" đã lường trước & cách phòng tránh

| Rủi ro | Vì sao khó sửa về sau | Cách phòng tránh trong đợt này |
|---|---|---|
| Hardcode `8` lần thứ tư trong `SubmitResponseUseCase` | Đổi ngưỡng K5 phải sửa nhiều nơi, dễ lệch với `check-stopping-criterion` | Bắt buộc đọc `cat.boundaryMinItems` qua `ConfigService`, có test với cả `8` và giá trị khác |
| Xóa `AiExplainerModule` "cho sạch" | Làm gãy `ItemBankModule` (`GenerateExplanationUseCase` inject `GeminiFlashProvider`) → lỗi DI lúc boot | Chỉ xóa controller/use-case, giữ module + export provider; test biên dịch/khởi tạo module |
| Trả `sessionStatus` nhưng FE vẫn điều hướng theo `kind: 'finished'` | Hai nguồn sự thật → sửa BE mà FE vẫn vào trang result lỗi | FE ưu tiên `sessionStatus`; `onExpired` có fallback theo `itemCount < 8`; test cả 3 nhánh |
| Chống nộp trùng chỉ dựa Redis | Redis miss/restart làm mất bất biến, sinh bản ghi trùng hoặc tính lại theta sai | Kiểm tra `session.responses` (DB) **luôn chạy**, không phụ thuộc cache; dựa thêm `UNIQUE(session_id, item_id)` |
| `mustChangePassword` optional trong type | Nếu bỏ optional sẽ vỡ payload `/auth/me` hiện tại (`{sub, email, role}`) | Giữ optional + `Boolean(...)`; chỉ redirect khi đúng `true` |
| Sửa tay `openapi.json`/`schema.d.ts` | Lần regen sau ghi đè mất thay đổi | Chỉ sửa `contract.ts`, regen bằng script, review diff generated |

## 3. Câu hỏi cần chốt & Quyết định

> Toàn bộ câu hỏi dưới đây **đã được Đăng chốt ngày `2026-12-10`**; nguồn: `workspace_docs/20261210_TRACKING_CHUAN_HOA_RUBRIC_VA_VA_LOI.md` Mục 3 và bản ghi tại `tracking/DECISIONS_LOG.md`. Các mục **chưa** chốt (`Q-04`, phần Admin của `Q-06`, `Q-07`) **không** nằm trong phạm vi đợt vá này — xem ghi chú cuối mục.

| # | Câu hỏi | Phương án đã đưa ra & đánh đổi (trade-off) | Quyết định | Lý do chọn | Ngày chốt | Đã nhắc ở báo cáo tuần nào |
|---|---|---|---|---|---|---|
| `Q-01` | `P0-2`: xử lý `GET /api/v1/explanations/items/:itemId` (chỉ `JwtAuthGuard`, sinh lời giải lazy, FE không gọi runtime) thế nào? | **PA-A:** khóa quyền endpoint + bỏ lazy, trả `404` thống nhất để giữ contract. *Đánh đổi:* giữ một endpoint "chết" trong OpenAPI, dễ bị hiểu nhầm là còn dùng; phải viết logic 404 giả tạo. **PA-B:** xóa hẳn endpoint + bỏ lazy + cập nhật contract. *Đánh đổi:* phải regen OpenAPI/FE type trong cùng task, và phải giữ `GeminiFlashProvider` cho `item-bank`. **PA-C:** chỉ khóa `TEACHER`/`ADMIN`, giữ lazy. *Đánh đổi:* vẫn tồn tại đường sinh AI nóng trái SRS 9b.11, vẫn có nguy cơ lộ lời giải nếu role bị lạm dụng. | **PA-B** — xóa hẳn endpoint, bỏ sinh lời giải nóng, cập nhật `contract.ts` + FE `schema.d.ts` | Endpoint không có consumer thật (FE đã xem lời giải qua `/sessions/:id/review`); xóa hẳn loại bỏ bề mặt tấn công và trái SRS 9b.11 tận gốc, thay vì để lại một endpoint "chết" phải bảo trì. Đánh đổi chấp nhận: tốn thêm bước regen contract/type, và phải giữ module ở mức provider để không gãy `item-bank`. | `2026-12-10` | `Tuan-13.md` |
| `Q-02` | `P0-1`: `EduzApiKeyGuard` xử lý ra sao khi thiếu `EDUZ_API_KEY`? | **PA-A:** xóa fallback, fail-closed `503` (chưa cấu hình) / `401` (sai key) tại runtime. *Đánh đổi:* nếu quên cấu hình prod, endpoint M2M hỏng 100% — nhưng hỏng **rõ ràng**, không âm thầm mở cửa. **PA-B:** xóa fallback + bắt buộc `min(32)` khi `NODE_ENV=production`. *Đánh đổi:* app **không boot** nếu thiếu/sai độ dài key, làm sập cả web thi cử chỉ vì một tích hợp chưa dùng tới; phải sửa `validation.schema.ts` + test cấu hình. | **PA-A** — giữ cổng chờ EduZ, xóa secret dự phòng, fail-closed `503`/`401` tại runtime | Giữ khả năng chạy demo/bảo vệ khi chưa có EduZ thật, đồng thời loại bỏ secret công khai trong mã (`TC2.4`). Fail-closed đảm bảo không ai dùng key mặc định để gọi M2M. Đánh đổi chấp nhận: endpoint M2M không dùng được đến khi cấu hình key — đúng ý đồ "cổng chờ". | `2026-12-10` | `Tuan-13.md` |
| `Q-03` | `P0-3`: hợp đồng API `SubmitResponse` khi `TIMEOUT` với `< 8` câu? | **PA-A:** thêm `sessionStatus?: 'IN_PROGRESS' \| 'COMPLETED' \| 'ABANDONED'` vào DTO + regen OpenAPI; BE chuyển `ABANDONED`. *Đánh đổi:* đụng `shared-types`/FE typegen, phải sửa cả `submitResponse`, `getNextItem`, `onExpired` ở FE. **PA-B:** giữ nguyên DTO; FE tự suy từ `itemCount < 8` và xử lý `400` ở trang result. *Đánh đổi:* FE phải đoán trạng thái từ số câu (dễ lệch nếu BE đổi ngưỡng), và vẫn rơi vào màn lỗi thay vì luồng "bỏ dở" rõ ràng. | **PA-A** — BE chuyển `ABANDONED`, trả `sessionStatus`, FE đưa SV về Trang chủ kèm thông báo bỏ dở | Trạng thái phiên là **sự thật nghiệp vụ của BE**, không phải suy đoán của FE; một field optional không phá client cũ, và giúp FE phân biệt "hoàn thành" vs "bỏ dở" mà không hardcode ngưỡng lần nữa. Đánh đổi chấp nhận: thêm việc regen contract + sửa 3 điểm FE. | `2026-12-10` | `Tuan-13.md` |

**Ghi chú phạm vi (không phải quyết định mới):**

- `Q-05` (P1-7, `ExportForEduZUseCase` khớp SRS VII + map `PRE_A1 → 'Pre-A1'`) và `Q-06` PA-A **phần Student & Teacher** đã chốt cùng ngày, nhưng thuộc **Wave 3** — không triển khai trong đợt vá P0 này; chỉ ghi nhận để không tự quyết định thay.
- **Chưa chốt, không tự quyết:** `Q-04` (`POST /auth/refresh`, `POST /auth/logout`: cắt `[KL]` hay code ngay), **phần Admin của `Q-06`** (7 hạng mục), `Q-07` (hồ sơ G1, thực nghiệm G7, log Phương) — chờ **Phương** chốt/phối hợp. Mọi thay đổi liên quan các mục này **không** được thực hiện trong đợt vá.
- Các chi tiết kỹ thuật ở Mục 2 (giữ `GeminiFlashProvider`, dùng `@Optional() ConfigService`, field `sessionStatus` optional, `abandon()` không ghi `thetaFinal`) là **cách hiện thực hóa** các PA đã chốt, không phải quyết định kiến trúc mới; nếu khi code phát sinh lựa chọn ảnh hưởng mở rộng/bảo trì ngoài phạm vi này → dừng và hỏi lại.

## 4. Kế hoạch test

### 4.1. Unit test Backend (bắt buộc, viết cùng lần sửa)

| Nhóm | File test | Ca cần phủ |
|---|---|---|
| `P0-1` | `src/modules/language-profile/presentation/guards/eduz-api-key.guard.spec.ts` (mới) | (1) Không cấu hình `EDUZ_API_KEY` → `ServiceUnavailableException` (503) dù header đúng/sai; (2) có key + header đúng → `true`, `request.user.role === EDUZ_SERVICE`; (3) có key + header sai → `401`; (4) thiếu header → `401`; (5) khẳng định mã nguồn guard **không còn** chuỗi `eduz-secret-key-change-in-prod`. |
| `P0-2` | `src/modules/ai-explainer/**` (mới/sửa) + test contract | (1) `AiExplainerModule` khởi tạo được và vẫn export `GeminiFlashProvider`; (2) `contract.ts` **không còn** path `/explanations/items/{itemId}` (test đọc hằng contract); (3) `rg "explanations/items"` không còn trong `src/` (có thể là bước CI script thay vì unit test). |
| `P0-3` | `src/modules/test-session/application/use-cases/submit-response.use-case.spec.ts` | (1) `TIMEOUT` + `allHistory.length = 7` (< `boundaryMinItems`) → gọi `abandon()`, gọi `cacheService.deleteState()`, **không** gọi `computeResultUseCase`, trả `sessionStatus: 'ABANDONED'`; (2) `TIMEOUT` + `length = 8` (= ngưỡng) → `COMPLETED`, có `LanguageProfile`; (3) ngưỡng cấu hình khác `8` (ví dụ `10`) chứng minh không hardcode; (4) chưa dừng → `'IN_PROGRESS'`; (5) repository `abandon()` set `status/stoppingReason/completedAt`, không set `thetaFinal/seFinal`. |
| `P0-4` | `src/modules/test-session/application/use-cases/submit-response.use-case.spec.ts` | (1) `cacheState.state === 'READY_FOR_NEXT'` → `BadRequestException`, không ghi response; (2) `cacheState.currentItemId !== dto.itemId` → `BadRequestException`; (3) `cacheState === null` + `itemId` đã có trong `session.responses` → `BadRequestException` (chống nộp trùng khi Redis miss); (4) `item.status !== FINAL_APPROVED` → từ chối; (5) luồng hợp lệ vẫn ghi response + set `READY_FOR_NEXT` như cũ. |
| `P0-4` (regression) | `redis-recovery.spec.ts`, `prisma-test-session.repository.spec.ts` | Không mất `lastSkillPicked`/`itemsAdministered` khi reconstruct; `recordResponse` vẫn idempotent theo UNIQUE. |

### 4.2. Unit test Frontend

| Nhóm | File test | Ca cần phủ |
|---|---|---|
| `P0-3` | `src/features/exam/exam-runner.test.tsx` (bổ sung/khởi tạo) | (1) `submitResponse` trả `sessionStatus: 'ABANDONED'` → điều hướng `/student/dashboard` + thông báo bỏ dở, **không** vào `/student/results/:id`; (2) `getNextItem` trả `kind: 'finished'` + `sessionStatus: 'ABANDONED'` → cùng hành vi; (3) hết giờ khi `itemCount < 8` → `onExpired` điều hướng dashboard; (4) `COMPLETED` → vẫn vào trang kết quả. |
| `P0-3` (contract) | `src/lib/api/session-contract.test.ts` (bổ sung/khởi tạo) | Parse response nộp bài có/không có `sessionStatus` (optional, không vỡ client cũ); `FinishedSessionDto` chấp nhận field mới. |
| `P0-6` | `src/lib/auth/*.test.ts` (bổ sung) | (1) `toCurrentUser({mustChangePassword: true})` → `true`; thiếu field → `false`/`undefined` theo thiết kế; payload `/auth/me` cũ `{sub,email,role}` vẫn map được; (2) `requireUser` với user `mustChangePassword === true` → gọi `redirect('/change-password?first=1')` **trước** kiểm tra role; (3) `src/app/page.tsx` redirect đúng khi cờ bật. |

### 4.3. Integration/API test (nếu có)

- Gọi `POST /api/v1/sessions/:id/responses` với phiên `TIMEOUT` giả lập (< 8 câu) trên môi trường test: xác nhận HTTP 200 + `sessionStatus: 'ABANDONED'`, DB `test_sessions.status = 'ABANDONED'`, **không** có bản ghi `language_profiles` mới, Redis key đã bị xóa.
- Gọi `GET /api/v1/sessions/:id/next-item` sau khi phiên bỏ dở: trả `kind: 'finished'` + `sessionStatus: 'ABANDONED'`.
- Gọi `GET /api/v1/explanations/items/:itemId`: trả `404` (route đã bị gỡ) — xác nhận trên OpenAPI đã regen.
- Gọi endpoint M2M EduZ không có `EDUZ_API_KEY` trong môi trường test → `503`, không phải `401` của secret mặc định.

### 4.4. Case đặc biệt / biên (theo SRS)

- Ranh giới K5: `7` câu (bỏ dở) vs `8` câu (hoàn thành) vs ngưỡng cấu hình khác.
- `TIMEOUT` xảy ra đúng lúc SV đang nộp câu thứ 8 (race): đảm bảo chỉ một trong hai nhánh `abandon`/`complete` chạy, không tạo hồ sơ "nửa vời".
- Redis miss hoàn toàn khi nộp: vẫn chặn được nộp trùng nhờ `session.responses`.
- Nộp 2 lần liên tiếp cùng `itemId` (double-click): lần 2 nhận `400`, DB chỉ có 1 `session_responses`.
- `mustChangePassword` xuất hiện ở `/auth/login` nhưng `/auth/me` (payload JWT cũ) không có → không được redirect sai.

### 4.5. Kiểm tra CI chuẩn (Definition of Done kỹ thuật)

- **Backend:** `npm run lint`, `npm run typecheck`, `npm run format:check`, `npm run test` (hoặc `test:cov`), `npm run build`.
- **Frontend:** `npm run lint`, `npm run typecheck`, `npm run format:check`, `npm run test`, `npm run build`.
- **Contract:** regen `openapi.json` + `schema.d.ts`, diff chỉ chứa thay đổi mong đợi (bỏ path explanation, thêm `sessionStatus`).
- **Đối chiếu test thủ công `0.docs/testing/`:** rà lại `STU_010` (luật K5/TIMEOUT), nhóm `AUTH` (bắt đổi mật khẩu lần đầu) và các case **Item Protection** (không lộ đáp án/lời giải khi đang thi); ghi nhận kết quả, không tuyên bố pass nếu chưa chạy thật.
- **Commit:** tách theo nhóm lỗi (`fix(p0-1): ...`, `fix(p0-2): ...`, `fix(p0-3): ...`, `fix(p0-4): ...`, `fix(p0-6): ...`) để `TC2.4` truy vết được.

## 5. Trạng thái

- [x] Đang lên kế hoạch (Mục 1–2 đã điền, mọi câu hỏi mở ở Mục 3 đã được hỏi và chốt)
- [x] Đang code (đã commit đủ 5 nhóm lỗi trên 3 nhánh, chưa push)
- [x] Test pass — **Backend:** `114/114` file test, `662/662` tests pass; coverage `auth` **92.81% lines**, `test-session` **96.71% lines**. **Frontend:** `51/51` file test, `361/361` tests pass. `format:check`, `lint` (0 error), `typecheck`, `build` đều **PASS** ở cả BE và FE. Đã hoàn tất **Deep Audit** và sửa dứt điểm 2 phát hiện chặn: (1) lỗi cho phép nộp bài vào phiên đã `ABANDONED`; (2) lỗi FE "bounce" 60s grace period khi phiên hết giờ.
- [ ] Đã merge — commit/PR: (chưa push/mở PR; danh sách nhánh & commit đã sẵn sàng)
  - `0.docs` (`docs/p0-critical-fixes-plan`): `cce3873` + commit cập nhật log này
  - `backend` (`fix/p0-critical-security-and-cat-fixes`): `dcfa92f` (P0-1), `99223b6` (P0-2), `73ddea6` (P0-3), `ede798e` (P0-4), `f9ec94b` (audit fix ABANDONED guard & controller tests)
  - `frontend` (`fix/p0-exam-timeout-and-password-guard`): `b6057ca` (OpenAPI sync), `9f460fb` (P0-3 FE), `466da0a` (P0-6 auth), `7d941a2` (audit fix grace bounce & tests), `5004c50` (`.gitattributes` `*.cjs`)
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md`
- [x] Đã nhắc trong `tracking/weekly-log/Tuan-13.md` tương ứng (bắt buộc nếu Mục 3 có ít nhất 1 quyết định)
