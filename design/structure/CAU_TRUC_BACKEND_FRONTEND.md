# Sơ đồ cấu trúc `backend` và `frontend`

Cập nhật: 2026-12-28 (đối chiếu trực tiếp mã nguồn hiện hành tại `AdaptivePlacementTestSystem/backend` và `AdaptivePlacementTestSystem/frontend`, đồng bộ với `app.module.ts`, `frontend/src/app` và SRS v3.0).
Chú thích trạng thái: ✅ đã triển khai · 🟡 giữ chỗ / đang hoàn thiện có chủ đích · 🗄️ giữ tham khảo nội bộ (`_legacy`), không gắn route public.

---

## 1. Backend — `AdaptivePlacementTestSystem/backend` (NestJS, Clean Architecture)

> Hệ thống đã tách repo độc lập (`backend/`, `frontend/`, `shared-types/`, `0.docs/`), **không còn** thư mục lồng `backend/backend`.

### 1.1 Gốc

| Đường dẫn | Vai trò |
|---|---|
| `prisma/schema.prisma` | Nguồn chân lý DB (`19` migrations trong `prisma/migrations/`: `20261024000000_init` → `20261128030000_roster_import_events`, gồm `ItemBatchJob`, `ReviewNoticeOutbox`, `RosterImportEvent`) |
| `prisma/custom_migrations.sql` | Partial index, CHECK (`FINAL_APPROVED`, kỳ thi 5–180 phút, `content_hash`) |
| `prisma/seed.ts` | Dữ liệu mẫu: Admin/GV/SV, kỳ thi mẫu, lô seed, câu hỏi (mật khẩu từ env, argon2) |
| `src/main.ts`, `src/app.module.ts` | Khởi động, prefix `api/v1`, `ValidationPipe`, filter, nạp đủ **14 module** nghiệp vụ + `PrismaModule` + `ConfigModule` |
| `src/config/` | `configuration.ts`, `validation.schema.ts` (Joi, fail-closed cho bí mật và tham số CAT/LLM) |
| `src/shared/` | `decorators` (`@CurrentUser`, `@Roles`), `guards` (JWT, Roles), `filters`, `prisma` (global), `utils/` |
| `src/openapi/` | Công cụ xuất `openapi.json` (BE-X2) |
| `deploy/` | `docker-compose.yml`, `deploy.sh`, `backup-postgres.sh`, `staging-ctl.sh`, `.env.example` (dùng `cloudflared`, không Nginx/Vector) |
| `test/` | `app.e2e-spec.ts`, `e2e/`, `integration/` |
| `openapi*.json`, `OPENAPI.md`, `TECH_DEBT.md`, `package.json`, `tsconfig*.json`, `vitest.config*.ts`, `Dockerfile` | Hợp đồng OpenAPI, cấu hình kiểm thử/build/container |

### 1.2 14 Module nghiệp vụ `src/modules/*` (khớp `app.module.ts`)

| # | Module | Presentation | Application | Domain | Infrastructure | Trạng thái |
|---|---|---|---|---|---|---|
| 1 | `health` | `health.controller` (`GET /health`, `GET /ready`) | — | — | Kiểm tra PostgreSQL (`SELECT 1`) + Redis (`PING`) | ✅ |
| 2 | `auth` | `auth.controller` (`POST /auth/login`, `GET /auth/me`, `POST /auth/change-password`, `POST /auth/forgot-password`, `POST /auth/reset-password`) | `login`, `verify-token`, `change-password`, `forgot-password`, `reset-password`, `password-policy` | `user.entity`, enum `UserRole`, `AuthProviderType`, `account-role.policy`, `IUserRepository`, `IOtpCacheRepository` | `prisma-user.repository`, `redis-otp-cache.service`, `jwt.provider`, `jwt.strategy`, `throttling/` | ✅ |
| 3 | `user-import` | `user-import.controller` (`/users/import/template`, `/upload`, `/grid[/:rowKey]`, `/save`) | `download-import-template`, `upload-import-file`, `import-grid.use-cases`, `save-import`, `import-save-worker` | `import-file.error`, `import.types`, `ports` | `exceljs-account-spreadsheet`, `redis-import-state.store` | ✅ |
| 4 | `user-admin` | `user-admin.controller`, `account-actions.controller` (`/students`, `/teachers`, `/users/:id/lock\|unlock\|resend-temporary-password\|role`) | `list-accounts`, `create-account`, `update-account`, `set-account-active`, `resend-temporary-password`, `change-account-role` | `temporary-password-generator.port` | `crypto-temporary-password.generator` | ✅ |
| 5 | `exam-round` | `exam-round.controller`, `roster-grid.controller` (`/exam-rounds/*`, `.../participants`, `.../participants/export`, `.../participants/import/*`) | `admin-exam-rounds`, `get-exam-round-detail`, `get-student-exam-rounds`, `list-exam-rounds`, `list-round-participants`, `roster-grid` | `effective-status` | `excel-roster.parser`, `redis-roster-grid.store` | ✅ |
| 6 | `mail` | — | — | `mail.port` (`sendAcademicAdvice`, `replyTo`), `mail-queue.port` | `smtp-mail.adapter` (Brevo SMTP, HTML layout + `sendAcademicAdvice`), `in-process-mail-queue` (không BullMQ) | ✅ |
| 7 | `item-bank` | `item-bank.controller` (`GET /items`, `GET /items/:id` — chỉ xem; **không còn** `/items/generate-explanation`), `teacher-review.controller` (`/teacher/tasks/reviews*`, `/teacher/tasks/confirms*`, `/teacher/items/:id*`) | `item.service`, `teacher-item-access`, `list-items`, `get-item`, `review/*` (`edit-item`, `review-item`, `confirm-item`, `confirm-all-items`, `get-teacher-review-tasks`, `get-teacher-confirm-tasks`...) | `item.entity`, enum `ItemStatus` (6), `Skill`, `CEFRLevel`, `IItemRepository`, `item-duplicate-detector.interface` | `prisma-item.repository` (CAT lọc `FINAL_APPROVED`), `pg-trgm-duplicate-detector` | ✅ (`_legacy/` giữ tham khảo nội bộ) |
| 8 | `item-generation` | `create-ai-batch.controller`, `import-question-batches.controller`, `admin-item-batches.controller`, `assign-batch.controller`, `retry-batch-checks.controller`, `finalize-batch.controller` | `create-ai-batch`, `process-ai-batch`, `generate-candidates`, `parse-question-spreadsheet`, `question-grid`, `save-question-import`, `run-batch-checks`, `item-check-worker`, `check-*-duplicates`, `check-independent-answer`, `assign-batch`, `assignment-preview`, `reassign-batch`, `reassign-confirmer`, `update-batch-deadlines`, `cancel-pending`, `final-check-batch`, `decide-flag`, `import-batch`, `review-notifications.service`, `review-notice-outbox.worker` | `candidate-validation` (`EXPLANATION_REQUIRED`), `check-generated-batch`, `content-fingerprint`, `text-similarity`, `duplicate-config`, `assignment-preview` | `ai-batch-spec.store`, `ai-budget`, `item-batch-job.store`, `job-lease`, `redis-question-grid.store` | ✅ (PG lease queue + outbox) |
| 9 | `llm-gateway` | — | — | `llm-client`, `embedding-client` | `litellm-client` (Gemini + Groq G5 `openai/gpt-oss-20b` fail-closed), `litellm-embedding-client` (`gemini-embedding-001`), `openai-compatible-url`, `ai-error-logger` | ✅ |
| 10 | `cat-engine` | — | `cat-engine.service`, `pick-next-skill`, `select-next-item`, `compute-eap`, `check-stopping-criterion` | `ability-estimate`, `eap-computation-state`, `cat-engine.domain-service` | (tham số đọc từ `ConfigService`) | ✅ |
| 11 | `test-session` | `test-session.controller` (`POST /sessions`, `GET active`, `next-item`, `responses`, `resume`, `result`, `review`) | `start-session`, `submit-response`, `resume-session`, `get-active-session`, `get-current-round-session`, `get-session-result`, `get-session-review`, `compute-result`, `session-cleanup.service` | `test-session.entity`, `session-response.entity` | `prisma-test-session.repository`, `redis-session-cache.service` (Dual-Write + tái dựng từ DB) | ✅ |
| 12 | `language-profile` | `language-profile.controller` (`GET /placement-profiles/:code`, `.../history`, `.../eduz-export`, `.../pdf`, `POST .../advice`) + guards `profile-access`, `eduz-api-key` | `get-profile`, `get-student-history`, `export-for-eduz`, `send-academic-advice`, `export-profile-pdf`, `eduz-profile.mapper` | `language-profile.entity`, `profile-access.policy`, `profile-pdf-generator.port` (`IProfilePdfGenerator`) | `prisma-language-profile.repository`, `prisma-profile-target.lookup`, `pdfkit-profile.generator` (`pdfkit` + font `BeVietnamPro-*.ttf`) | ✅ |
| 13 | `ai-explainer` | — | — | — | — | 🟡 Module giữ chỗ (`@Module({})`); `GeminiFlashProvider` và `/explanations/items/:itemId` đã gỡ (`Q-01` PA-B, Q5); lời giải sinh cùng câu hỏi trong `item-generation` |
| 14 | `reporting` | `reporting.controller` (`GET /reports/overview`, `/class-distribution`, `/error-patterns`, `/exam-rounds`, `/export-csv`) | `get-system-overview`, `generate-class-report`, `get-class-error-patterns`, `list-report-exam-rounds`, `export-csv`, `latest-profile.query` | `class-report.entity`, `system-overview.entity` | (truy vấn qua `PrismaService`) | ✅ |

### 1.3 Cây rút gọn

```text
AdaptivePlacementTestSystem/backend
├─ prisma/            schema.prisma · custom_migrations.sql · seed.ts · migrations/ (19)
├─ deploy/            docker-compose.yml · deploy.sh · backup-postgres.sh · staging-ctl.sh
├─ src/
│  ├─ main.ts · app.module.ts
│  ├─ config/         configuration.ts · validation.schema.ts
│  ├─ openapi/        export OpenAPI spec
│  ├─ assets/fonts/   BeVietnamPro-{Regular,Medium,Bold,Italic}.ttf (SIL OFL, cho PDFKit)
│  ├─ shared/         decorators · guards · filters · prisma · utils (`export-filename.util.ts`...)
│  └─ modules/        (14 modules)
│     ├─ health/ · auth/ · user-import/ · user-admin/ · exam-round/ · mail/
│     ├─ item-bank/ · item-generation/ · llm-gateway/
│     └─ cat-engine/ · test-session/ · language-profile/ · ai-explainer/ (@Module({})) · reporting/
└─ test/              app.e2e-spec.ts · e2e/ · integration/
```

---

## 2. Frontend — `AdaptivePlacementTestSystem/frontend` (Next.js App Router, TypeScript)

> Đã xóa bản sao `frontend/frontend` cũ. Toàn bộ mã nguồn nằm tại `AdaptivePlacementTestSystem/frontend`.

### 2.1 Gốc

| Đường dẫn | Vai trò |
|---|---|
| `src/` | Mã nguồn ứng dụng (App Router, `features/`, `components/`, `lib/`, `messages/`, `mocks/`) |
| `tests/` | `unit/` (Vitest), `e2e/` (Playwright specs), `openapi-types.contract.ts`, `setup.ts` |
| `scripts/` | Kiểm tra độ phủ type OpenAPI (`check-api-types.cjs`, `api-type-debt.json`, `merge-admin-exam-spec.cjs`) |
| `public/` | Tài nguyên tĩnh và file mẫu Excel import |
| `package.json`, `tsconfig.json`, `next.config.ts`, `eslint.config.mjs`, `vitest.config.mts`, `playwright*.config.ts`, `components.json` | Cấu hình build, lint và kiểm thử |
| `Dockerfile`, `.dockerignore`, `.github/`, `sonar-project.properties`, `.jscpd.json`, `openapi.json`, `OPENAPI.md`, `TECH_DEBT.md` | CI/CD, chất lượng mã, hợp đồng OpenAPI |

### 2.2 Route `src/app` (43 `page.tsx`, 5 route groups + root/error, và 9 route API trong `src/app/api/`: 7 BFF routes + 2 health routes)

> Đã xóa 3 route cũ của mô hình trước (`teacher/items/new`, `teacher/items/[id]/edit`, `teacher/review-queue`).

| Nhóm / Thư mục | URL Route | File trong `src/app/` | Màn hình (`DANH_SACH_MAN_HINH_THEO_ROLE.md`) | Trạng thái |
|---|---|---|---|---|
| (gốc) | `/` | `page.tsx` | Điều hướng theo role | ✅ |
| (gốc) | `/403`, lỗi hệ thống | `403/page.tsx`, `error.tsx`, `not-found.tsx` | S15 Lỗi chung | ✅ |
| `(auth)` *(4)* | `/login` | `(auth)/login/page.tsx` | S01 Đăng nhập | ✅ |
| `(auth)` | `/change-password` | `(auth)/change-password/page.tsx` | S16 Đổi mật khẩu | ✅ |
| `(auth)` | `/forgot-password` | `(auth)/forgot-password/page.tsx` | S17 Quên mật khẩu | ✅ |
| `(auth)` | `/reset-password` | `(auth)/reset-password/page.tsx` | S18 Đặt lại mật khẩu | ✅ |
| `(student)` *(5)* | `/student/dashboard` | `(student)/student/dashboard/page.tsx` | S02 Trang chủ SV | ✅ |
| `(student)` | `/student/exams/[roundId]` | `(student)/student/exams/[roundId]/page.tsx` | S03 Giới thiệu bài thi | ✅ |
| `(student)` | `/student/results/[sessionId]` | `(student)/student/results/[sessionId]/page.tsx` | S05 Kết quả | ✅ |
| `(student)` | `/student/results/[sessionId]/review` | `(student)/student/results/[sessionId]/review/page.tsx` | S06 Xem lại đáp án | ✅ |
| `(student)` | `/student/history` | `(student)/student/history/page.tsx` | S07 Lịch sử | ✅ |
| `(exam)` *(1)* | `/student/exams/[roundId]/take` | `(exam)/student/exams/[roundId]/take/page.tsx` | S04 Làm bài (focus layout) | ✅ |
| `(teacher)` *(10)* | `/teacher` | `(teacher)/teacher/page.tsx` | Trang điều hướng GV | ✅ |
| `(teacher)` | `/teacher/items`, `/teacher/items/[id]` | `(teacher)/teacher/items/page.tsx`, `[id]/page.tsx` | S08, S10 Ngân hàng câu hỏi (chỉ xem câu được giao) | ✅ |
| `(teacher)` | `/teacher/tasks/reviews`, `/teacher/tasks/reviews/[batchId]` | `(teacher)/teacher/tasks/reviews/page.tsx`, `[batchId]/page.tsx` | S33 Hộp việc GV A, S11 Duyệt từng câu | ✅ |
| `(teacher)` | `/teacher/tasks/confirms`, `/teacher/tasks/confirms/[batchId]` | `(teacher)/teacher/tasks/confirms/page.tsx`, `[batchId]/page.tsx` | S34 Hộp việc GV B, S35 Xác nhận từng câu | ✅ |
| `(teacher)` | `/teacher/reports` | `(teacher)/teacher/reports/page.tsx` | S12 Báo cáo thống kê | ✅ |
| `(teacher)` | `/teacher/students`, `/teacher/students/[studentId]` | `(teacher)/teacher/students/page.tsx`, `[studentId]/page.tsx` | S13 Tìm SV, S14 Hồ sơ SV | ✅ |
| `(admin)` *(21)* | `/admin/dashboard` | `(admin)/admin/dashboard/page.tsx` | S36 Tổng quan hệ thống | ✅ |
| `(admin)` | `/admin/item-bank`, `/admin/item-bank/[id]` | `(admin)/admin/item-bank/page.tsx`, `[id]/page.tsx` | S08, S10 Ngân hàng câu hỏi (Admin, chỉ xem) | ✅ |
| `(admin)` | `/admin/item-batches` | `(admin)/admin/item-batches/page.tsx` | S28 Danh sách lô | ✅ |
| `(admin)` | `/admin/item-batches/generate` | `(admin)/admin/item-batches/generate/page.tsx` | S26 Tạo lô bằng AI | ✅ |
| `(admin)` | `/admin/item-batches/import` | `(admin)/admin/item-batches/import/page.tsx` | S27 Import đề từ file (lưới tạm) | ✅ |
| `(admin)` | `/admin/item-batches/rejected` | `(admin)/admin/item-batches/rejected/page.tsx` | Thống kê câu AI đã loại | ✅ |
| `(admin)` | `/admin/item-batches/[batchId]` | `(admin)/admin/item-batches/[batchId]/page.tsx` | S29 Chi tiết lô (+ S31 chỉnh hạn) | ✅ |
| `(admin)` | `/admin/item-batches/[batchId]/assign` | `(admin)/admin/item-batches/[batchId]/assign/page.tsx` | S30 Giao việc & giao lại | ✅ |
| `(admin)` | `/admin/item-batches/[batchId]/final-check` | `(admin)/admin/item-batches/[batchId]/final-check/page.tsx` | S32 Kiểm tra C3 & Import cuối | ✅ |
| `(admin)` | `/admin/exam-rounds` | `(admin)/admin/exam-rounds/page.tsx` | S20 Danh sách kỳ thi | ✅ |
| `(admin)` | `/admin/exam-rounds/new`, `/admin/exam-rounds/[roundId]/edit` | `(admin)/admin/exam-rounds/new/page.tsx`, `[roundId]/edit/page.tsx` | S21 Tạo / sửa kỳ thi | ✅ |
| `(admin)` | `/admin/exam-rounds/[roundId]` | `(admin)/admin/exam-rounds/[roundId]/page.tsx` | S22 Chi tiết kỳ thi / Theo dõi dự thi | ✅ |
| `(admin)` | `/admin/exam-rounds/[roundId]/import` | `(admin)/admin/exam-rounds/[roundId]/import/page.tsx` | S23 Import danh sách thi (lưới tạm) | ✅ |
| `(admin)` | `/admin/users/import` | `(admin)/admin/users/import/page.tsx` | S19 Import tài khoản SV/GV (lưới tạm) | ✅ |
| `(admin)` | `/admin/users/students`, `/admin/users/teachers` | `(admin)/admin/users/students/page.tsx`, `teachers/page.tsx` | S24 Quản lý tài khoản SV & GV | ✅ |
| `(admin)` | `/admin/reports` | `(admin)/admin/reports/page.tsx` | S12 Báo cáo thống kê (Admin) | ✅ |
| `(admin)` | `/admin/students`, `/admin/students/[studentId]` | `(admin)/admin/students/page.tsx`, `[studentId]/page.tsx` | S13, S14 Tra cứu & Hồ sơ SV (Admin) | ✅ |
| `api/` *(9 routes: 7 BFF + 2 health)* | `/api/auth/login`, `/logout`, `/change-password`, `/forgot-password`, `/reset-password`, `/session-expired`, `/api/proxy/[...path]`, `/api/health`, `/api/health/live` | `api/*/route.ts` | BFF cookie `httpOnly`, proxy REST sang backend, xóa cookie phiên hết hạn (`/api/auth/session-expired`), healthcheck | ✅ |

### 2.3 Phần còn lại của `src`

| Thư mục | Nội dung |
|---|---|
| `features/` (11 thư mục) | `auth`, `exam`, `result`, `history`, `items`, `reports`, `admin-overview`, `admin-exam-rounds`, `admin-import`, `admin-item-batches`, `admin-users` |
| `components/` | `layout/` (sidebar Student/Teacher/Admin, header, confirm-dialog, states), `ui/` (shadcn/ui), `providers.tsx` |
| `lib/` | `api/` (`client`, `endpoints`, `schema.d.ts` sinh từ `openapi.json`, `normalize`, `errors`, `proxy-policy`), `auth/` (`jwt`, `session`, `user`, `roles`), `env.ts`, `env-schema.ts`, `explanation.ts`, `utils.ts` |
| `messages/vi.ts` | Chuỗi giao diện tiếng Việt |
| `mocks/` | `db.ts`, `handlers.ts`, `server.ts` (MSW), `fixtures/` |
| `proxy.ts`, `instrumentation.ts` | Middleware điều hướng/xác thực theo role, khởi tạo ứng dụng |

### 2.4 Cây rút gọn

```text
AdaptivePlacementTestSystem/frontend
├─ src/
│  ├─ app/           page.tsx · 403/ · error.tsx · not-found.tsx
│  │                 (auth)/ (4) · (student)/ (5) · (exam)/ (1) · (teacher)/ (10) · (admin)/ (21) · api/ (9 routes: 7 BFF + 2 health)
│  ├─ features/      admin-exam-rounds · admin-import · admin-item-batches · admin-overview · admin-users
│  │                 auth · exam · history · items · reports · result
│  ├─ components/    layout · ui · providers.tsx
│  ├─ lib/           api · auth · env*.ts · explanation.ts · utils.ts
│  ├─ messages/vi.ts · mocks/ · proxy.ts · instrumentation.ts
├─ tests/            unit/ · e2e/ · openapi-types.contract.ts · setup.ts
├─ scripts/          check-api-types*.cjs · api-type-debt.json
└─ public/ · .github/ · Dockerfile · cấu hình
```
