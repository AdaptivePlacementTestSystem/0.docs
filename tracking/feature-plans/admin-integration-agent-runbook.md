# Runbook Triển khai Tích hợp Role Admin — Hướng dẫn từng bước cho AI Agent

- **Ngày lập:** 2026-11-28
- **Chủ sở hữu:** Phương (`UCADM*`: `exam-round`, `item-generation`, `user-admin`, `user-import`)
- **Mục tiêu:** Đưa toàn bộ mã nguồn Role Admin từ 2 cặp worktree (`feat/admin-exam-rounds` và `feat/admin-ai-review`) tích hợp sạch lên nền `develop` mới nhất (đã có 18 migrations + `@apt/shared-types v3.1.0`), đồng bộ OpenAPI/FE/docs và mở PR hoàn chỉnh **mà không cần hỏi lại người dùng về các quyết định đã chốt**.
- **Điều kiện kích hoạt (Gate mở đầu):** Chỉ chạy Runbook này sau khi Đăng xác nhận đã merge 3 PR nền vào `develop` (`0.docs: docs/complete-q1-q8-sync`, `shared-types: feat/sync-shared-types-q1-q8` + gắn tag **`v3.1.0`**, `backend: chore/sync-prisma-schema-q1-q8`).

---

## 0. Các Quyết định ĐÃ CHỐT (Cấm hỏi lại, Cấm tự đổi)

AI Agent **bắt buộc tuân thủ tuyệt đối** các quyết định Phương đã chốt ngày 28/11/2026 (đã ghi tại `0.docs/tracking/DECISIONS_LOG.md`):

1. **Bảng Nhật ký lưu roster (`RosterImportEvent`):**
   - **Giữ nguyên** model `RosterImportEvent` (`@@map("roster_import_events")`) với đúng 5 cột hiện có: `operationId` (`@id @map("operation_id") @db.Uuid`), `roundId` (`@map("round_id") @db.Uuid`), `adminId` (`@map("admin_id") @db.Uuid`), `addedCount` (`@map("added_count")`), `createdAt` (`@default(now()) @map("created_at") @db.Timestamptz(6)`).
   - **KHÔNG đổi tên** sang `ExamRoundRosterSaveLog`; **KHÔNG thêm** các cột `source`, `submittedCount`, `skippedExistingCount`, `details`.
   - **Giữ nguyên `onDelete: Restrict`** trên cả 2 khóa ngoại `round_id` và `admin_id` (KHÔNG đổi sang `Cascade`).
2. **Thứ tự Migration #19:**
   - Đổi tên thư mục migration `20261127100000_roster_import_events` thành **`20261128030000_roster_import_events`** (bắt buộc có timestamp lớn hơn `20261128020000_item_batch_failure_reason` — migration #18 của nhánh nền).
3. **Tách controller duyệt câu hỏi (`UCGV14–15`):**
   - Trong `item-generation` (nhánh `feat/admin-ai-review`), **GỠ BỎ** `TeacherTasksController` (`/teacher/tasks/*`, `/teacher/items/*`) và `TeacherReviewController` (`/teacher-review/*`) khỏi `item-generation.module.ts` và xóa file `teacher-review.controller.ts` (vì toàn bộ luồng duyệt GV thuộc module `item-bank` do Đăng phụ trách).
   - **Giữ nguyên `@Roles(UserRole.TEACHER)`** ở `item-bank` (không tự thêm `UserRole.ADMIN`).
4. **Quy tắc `proxy-policy.ts` (Next.js BFF):**
   - Dùng regex sạch `/^items(\/[A-Za-z0-9-]+)?$/` (**xóa** regex legacy `generate-explanation`, `approve`, `reject`, `clone`).
   - Giữ đủ allowlist cho `exam-rounds/...` (gồm `publish|close`, `participants`, `participants/[A-Za-z0-9-]+`, `participants/import/...`), `reports/(class-distribution|error-patterns|exam-rounds|export-csv|overview)`, `item-batches/...`, `teacher/tasks/...`, `teacher/items/...`.
   - Chỉ xóa `/^teacher-review/...` sau khi kiểm tra không còn file nào trong FE `src/` gọi `/teacher-review`.
5. **Quy tắc `GetSystemOverviewUseCase` (F-29):**
   - Giữ `PARTIALLY_IMPORTED` trong `BATCH_STATUSES_NEEDING_ACTION`. Nếu `@apt/shared-types v3.1.0` đã export `ItemBatchStatus.PARTIALLY_IMPORTED` thì dùng enum thay cho chuỗi `'PARTIALLY_IMPORTED'`.
6. **Kỷ luật Git & Devkit:**
   - **KHÔNG** dùng `--no-verify`, **KHÔNG** push thẳng `develop` hay `main`, **KHÔNG** commit `.env`.
   - Tiêu đề commit theo Conventional Commits và **tối đa 72 ký tự** (hook devkit sẽ chặn nếu vượt 72 ký tự).
   - **Bảo vệ code người khác:** Nếu gặp merge conflict trên file thuộc phạm vi của Đăng (`UCGV*`, `UCSV*`, `cat-engine`, `test-session`, `review_notice_outbox`) mà không rõ hướng gộp → **DỪNG** và báo cáo lại, không tự xóa code của Đăng.

---

## Giai đoạn 0 — Pre-flight Gate (Xác minh nền đã sẵn sàng)

> Thực hiện tuần tự `S0.1` → `S0.4`. Nếu `S0.2` hoặc `S0.3` chưa đạt (Đăng chưa merge/gắn tag `v3.1.0`), **DỪNG NGAY** và báo người dùng.

- [ ] **S0.1 — Backup an toàn trạng thái local trước khi rebase:**
  - Chạy tại `D:\TLCN\apt-workspace\backend` và `D:\TLCN\apt-workspace\frontend\frontend`:
    ```powershell
    git status -sb
    git diff > "$env:TEMP\backup_admin_exam_rounds.patch"
    ```
  - **Đạt khi:** Có file patch backup đề phòng cần đối chiếu.

- [ ] **S0.2 — Fetch toàn bộ remote cho BE, FE và `docs-repo`:**
  ```powershell
  git -C "D:\TLCN\apt-workspace\backend" fetch --all --tags --prune
  git -C "D:\TLCN\apt-workspace\frontend\frontend" fetch --all --tags --prune
  git -C "D:\TLCN\docs-repo" fetch --all --prune
  ```
  - **Đạt khi:** Exit code `0` ở cả 3 repo.

- [ ] **S0.3 — Xác minh 3 điều kiện nền của Đăng đã lên `origin/develop`:**
  - Kiểm tra `backend` `origin/develop` có migration #18 `prisma/migrations/20261128020000_item_batch_failure_reason`:
    ```powershell
    git -C "D:\TLCN\apt-workspace\backend" ls-tree --name-only origin/develop prisma/migrations
    ```
  - Kiểm tra `@apt/shared-types` có tag `v3.1.0`:
    ```powershell
    git ls-remote --tags https://github.com/AdaptivePlacementTestSystem/shared-types.git v3.1.0
    ```
  - **Đạt khi:** Thấy đủ 18 thư mục migration kết thúc bằng `20261128020000_item_batch_failure_reason` và thấy tag `refs/tags/v3.1.0`.

- [ ] **S0.4 — Kiểm tra Docker / PostgreSQL & Redis test sẵn sàng:**
  ```powershell
  docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"
  ```
  - **Đạt khi:** Có PostgreSQL và Redis test chạy được (hoặc khởi động container test tách biệt, không đụng dữ liệu thật).

---

## Giai đoạn 1 — Hoàn thiện & Push nhánh `feat/admin-exam-rounds` (Backend)

> Thư mục làm việc: `D:\TLCN\apt-workspace\backend` (nhánh `feat/admin-exam-rounds`).

- [ ] **S1.1 — Commit toàn bộ thay đổi chưa commit trên local `feat/admin-exam-rounds` trước khi rebase:**
  - Kiểm tra `git status -s` đảm bảo không có file `.env` hay file tạm.
  - Stage và commit tạm (tiêu đề ≤ 72 ký tự):
    ```powershell
    git add -A
    git commit -m "feat(exam-round): hoan thien roster grid, F-19, F-09 va quyen F-02"
    ```
  - **Đạt khi:** `git status -sb` sạch, pre-commit hook pass.

- [ ] **S1.2 — Rebase `feat/admin-exam-rounds` lên `origin/develop`:**
  ```powershell
  git rebase origin/develop
  ```
  - **Quy tắc giải conflict (nếu có):**
    - `prisma/schema.prisma`: Giữ toàn bộ 18 migrations/models nền từ `origin/develop`, **chỉ thêm** model `RosterImportEvent` và 2 dòng quan hệ `rosterImportEvents RosterImportEvent[]` ở `User` & `ExamRound`.
    - `package.json`: Giữ `@apt/shared-types` trỏ về `#v3.1.0`.
    - `get-system-overview.use-case.ts`: Giữ `PARTIALLY_IMPORTED` (dùng `ItemBatchStatus.PARTIALLY_IMPORTED` nếu `v3.1.0` có).
  - **Đạt khi:** `git rebase` hoàn tất không còn conflict.

- [ ] **S1.3 — Đổi tên Migration #19 đúng chuẩn timestamp (`> 20261128020000`):**
  ```powershell
  git mv prisma/migrations/20261127100000_roster_import_events prisma/migrations/20261128030000_roster_import_events
  ```
  - Kiểm tra nội dung `prisma/migrations/20261128030000_roster_import_events/migration.sql` khớp 100% với model `RosterImportEvent` (`operation_id` PK, `round_id`, `admin_id`, `added_count`, `created_at`, `ON DELETE RESTRICT`).
  - **Đạt khi:** Thư mục migration #19 nằm cuối danh sách (19 migrations tổng cộng).

- [ ] **S1.4 — Cập nhật dependency `@apt/shared-types#v3.1.0` và sinh Prisma Client:**
  - Kiểm tra `package.json` có `"@apt/shared-types": "git+https://github.com/AdaptivePlacementTestSystem/shared-types.git#v3.1.0"`.
  - Chạy:
    ```powershell
    npm install
    npx prisma validate
    npx prisma generate
    ```
  - **Đạt khi:** Không lỗi cài đặt, `prisma validate` báo valid.

- [ ] **S1.5 — Kiểm thử Migration #19 trên PostgreSQL trống (DoD bắt buộc):**
  - Chạy `npx prisma migrate deploy` và `npx prisma migrate status` trên DB test trống.
  - Chạy `npm run db:seed` 2 lượt liên tiếp để kiểm tra idempotent seed.
  - **Đạt khi:** 19/19 migrations apply thành công, `migrate status` sạch không drift, seed 2 lượt exit `0`.

- [ ] **S1.6 — Xác minh đủ 5 nhóm test tích hợp Roster trên PostgreSQL thật:**
  - Đọc và rà các file test trong `test/integration/` (`roster-grid-redis.e2e-spec.ts`, `roster-upload.e2e-spec.ts`, `exam-round-auth-postgres.e2e-spec.ts`, `participants-postgres.e2e-spec.ts`).
  - Bổ sung nếu thiếu bất kỳ ca nào trong 5 ca bắt buộc:
    1. `STUDENT` / `TEACHER` gọi `POST /exam-rounds/:id/participants/import/save` → `403 Forbidden`.
    2. Kỳ thi ở trạng thái `CLOSED` → `409 Conflict`, không tạo dòng trong `roster_import_events`.
    3. Gửi 2 lần liên tiếp cùng `operationId` trên cùng `roundId` → replay an toàn, `roster_import_events` chỉ có **1 dòng**.
    4. `Promise.all` 2–5 request đồng thời cùng `operationId` trên PostgreSQL thật → không văng `500`, không nhân đôi log, tổng SV đúng.
    5. Dùng lại `operationId` đã lưu của kỳ A gửi sang kỳ B (`roundId` khác) → `409 Conflict`.
  - **Đạt khi:** Tất cả test tích hợp pass trên Postgres + Redis thật.

- [ ] **S1.7 — Chạy full quality gates của Backend:**
  ```powershell
  npm run build
  npm run typecheck
  npm run lint
  npm test
  npm run test:e2e
  ```
  - **Đạt khi:** 0 lỗi build/typecheck/lint, 100% unit & e2e test pass.

- [ ] **S1.8 — Sinh lại OpenAPI (nếu script `openapi:admin-exam` đang dùng) & Commit sạch:**
  - Nếu có chỉnh sửa từ S1.3–S1.6, commit theo Conventional Commits (≤ 72 ký tự):
    ```powershell
    git add -A
    git commit -m "chore(prisma): doi migration roster_import_events thanh #19"
    ```

- [ ] **S1.9 — Push `feat/admin-exam-rounds` (Backend) và mở PR (squash) vào `develop`:**
  ```powershell
  git push --force-with-lease origin feat/admin-exam-rounds
  ```
  - Ghi lại link PR + commit SHA + kết quả test để Đăng review & merge.

---

## Giai đoạn 2 — Hoàn thiện & Push nhánh `feat/admin-exam-rounds` (Frontend)

> Thư mục làm việc: `D:\TLCN\apt-workspace\frontend\frontend` (nhánh `feat/admin-exam-rounds`).
> **Lưu ý:** Trước khi sửa file Next.js, đọc `apt-workspace/frontend/frontend/AGENTS.md`.

- [ ] **S2.1 — Commit thay đổi local hiện tại trước khi rebase:**
  ```powershell
  git status -s
  git add -A
  git commit -m "feat(exam-round): hoan thien UI ky thi, roster, go/xuat SV va bao cao"
  ```

- [ ] **S2.2 — Rebase lên `origin/develop`:**
  ```powershell
  git rebase origin/develop
  ```
  - Giải conflict (nếu có) ưu tiên giữ bản `proxy-policy.ts` sạch (không còn `approve|reject|clone|generate-explanation`).

- [ ] **S2.3 — Cập nhật `@apt/shared-types#v3.1.0` trong `package.json` & cài lại:**
  ```powershell
  npm install
  ```

- [ ] **S2.4 — Đồng bộ OpenAPI & sinh types FE (`gen:api`):**
  - Cập nhật `openapi.json` từ BE nhánh `feat/admin-exam-rounds`, sau đó chạy:
    ```powershell
    npm run gen:api
    ```

- [ ] **S2.5 — Chạy full quality gates của Frontend:**
  ```powershell
  npm run typecheck
  npm run lint
  npm run build
  npm test
  ```
  - **Đạt khi:** 0 lỗi typecheck/lint/build, 100% unit test pass.

- [ ] **S2.6 — Push `feat/admin-exam-rounds` (Frontend) và mở PR (squash) vào `develop`:**
  ```powershell
  git push --force-with-lease origin feat/admin-exam-rounds
  ```

> **Điểm dừng ngắn (Chờ merge):** Đợi 2 PR `feat/admin-exam-rounds` (BE & FE) được review và merge vào `develop` trước khi chạy Giai đoạn 3 & 4.

---

## Giai đoạn 3 — Hợp nhất & Dọn trùng nhánh `feat/admin-ai-review` (Backend)

> Thư mục làm việc: `D:\TLCN\apt-workspace\admin-ai-review-backend` (nhánh `feat/admin-ai-review`).

- [ ] **S3.1 — Fetch & Rebase `feat/admin-ai-review` lên `origin/develop` mới nhất (đã có cả 18 migrations nền + Migration #19 `roster_import_events` + code `exam-round`):**
  ```powershell
  git fetch --all --tags --prune
  git rebase origin/develop
  ```
  - **Quy tắc giải conflict:**
    - `prisma/migrations/`: Giữ đúng 19 migrations đã có trên `origin/develop` — **xóa bản copy trùng** của 13 migration `item-generation` nếu Git báo trùng vì chúng đã nằm trong 18 migration nền của Đăng!
    - `prisma/schema.prisma`: Giữ nguyên `origin/develop` (đã có đủ cả 18 migrations nền + `RosterImportEvent`).
    - `get-system-overview.use-case.ts`: Đảm bảo vẫn giữ `ItemBatchStatus.PARTIALLY_IMPORTED` trong `BATCH_STATUSES_NEEDING_ACTION`.

- [ ] **S3.2 — GỠ BỎ controller duyệt câu hỏi trùng khỏi module `item-generation` (Đã chốt):**
  - Mở `src/modules/item-generation/item-generation.module.ts`:
    - Xóa import và đăng ký `TeacherReviewController` và `TeacherTasksController` khỏi mảng `controllers`.
    - Kiểm tra xem `TeacherReviewUseCase` còn dùng ở nơi nào trong `item-generation` không; nếu không dùng thì gỡ khỏi `providers` (và xóa file `teacher-review.controller.ts` + các spec chỉ test controller đã gỡ).
  - Kiểm tra không còn controller nào trong `src/modules/item-generation/` khai báo `@Controller('teacher')` hay `@Controller('teacher-review')`:
    ```powershell
    Select-String -Path "src\modules\item-generation\**\*.ts" -Pattern "@Controller\(['""]teacher"
    ```
  - **Đạt khi:** Kết quả tìm kiếm rỗng; NestJS khởi động không đụng route với `item-bank`.

- [ ] **S3.3 — Kiểm tra `@apt/shared-types#v3.1.0` và dùng enum `ItemBatchStatus.PARTIALLY_IMPORTED`:**
  - Chạy `npm install && npx prisma validate && npx prisma generate`.
  - Thay chuỗi cứng `'PARTIALLY_IMPORTED'` trong `get-system-overview.use-case.ts` bằng `ItemBatchStatus.PARTIALLY_IMPORTED` nếu `v3.1.0` đã export.

- [ ] **S3.4 — Chạy full quality gates Backend trên bản hợp nhất:**
  ```powershell
  npm run build
  npm run typecheck
  npm run lint
  npm test
  npm run test:e2e
  ```
  - **Đạt khi:** 0 lỗi, 100% unit + integration tests pass.

- [ ] **S3.5 — Chạy đo độ phủ mã (phục vụ TC2.5):**
  ```powershell
  npm run test:cov
  ```
  - Lưu bảng kết quả (`% Stmts`, `% Branch`, `% Funcs`, `% Lines`) cho từng module core vào báo cáo cuối phiên.

- [ ] **S3.6 — Commit sạch (≤ 72 ký tự) & Push `feat/admin-ai-review` (Backend):**
  ```powershell
  git add -A
  git commit -m "refactor(item-generation): go controller teacher trung sau rebase"
  git push --force-with-lease origin feat/admin-ai-review
  ```
  - Mở PR (squash) vào `develop`.

---

## Giai đoạn 4 — Hợp nhất `proxy-policy.ts`, OpenAPI & Push `feat/admin-ai-review` (Frontend)

> Thư mục làm việc: `D:\TLCN\apt-workspace\admin-ai-review-frontend` (nhánh `feat/admin-ai-review`).

- [ ] **S4.1 — Fetch & Rebase `feat/admin-ai-review` lên `origin/develop` mới nhất (đã có UI Kỳ thi F-19/F-20 & Báo cáo F-09):**
  ```powershell
  git fetch --all --tags --prune
  git rebase origin/develop
  ```

- [ ] **S4.2 — Xác minh 0 còn trang stub trong `src/app/(admin)/`:**
  - Kiểm tra mọi file `page.tsx` dưới `src/app/(admin)/admin/`:
    - `/admin/item-bank` & `[id]` → render component thật.
    - `/admin/item-batches`, `generate`, `import`, `rejected`, `[batchId]`, `[batchId]/assign`, `[batchId]/final-check` → render component thật.
    - `/admin/exam-rounds`, `new`, `[roundId]`, `[roundId]/edit`, `[roundId]/import` → render component thật.
  - **Đạt khi:** Không còn bất kỳ trang nào chỉ render `<h1>...</h1>` placeholder.

- [ ] **S4.3 — Hợp nhất sạch `src/lib/api/proxy-policy.ts`:**
  - Đảm bảo mảng `ALLOWED` gồm đủ:
    - `/^items(\/[A-Za-z0-9-]+)?$/` (KHÔNG còn `generate-explanation|approve|reject|clone`).
    - `/^reports\/(class-distribution|error-patterns|exam-rounds|export-csv|overview)$/`.
    - Toàn bộ route `exam-rounds/...` (gồm `publish|close`, `participants`, `participants/[A-Za-z0-9-]+`, `participants/import/...`).
    - Toàn bộ route `item-batches/...` và `item-batches/import/...`.
    - Toàn bộ route `/^teacher\/tasks\/.../` và `/^teacher\/items\/.../`.
  - Kiểm tra trong toàn bộ `src/` xem còn chỗ nào gọi `/teacher-review` không (`Select-String -Path "src\**\*.ts*" -Pattern "teacher-review"`). Nếu **không còn**, xóa luôn regex `/^teacher-review/...` khỏi `proxy-policy.ts`.

- [ ] **S4.4 — Đồng bộ `@apt/shared-types#v3.1.0` & OpenAPI (`gen:api`):**
  ```powershell
  npm install
  npm run gen:api
  ```

- [ ] **S4.5 — Chạy full quality gates + coverage Frontend:**
  ```powershell
  npm run typecheck
  npm run lint
  npm run build
  npm test
  npm run test:cov
  ```
  - **Đạt khi:** 0 lỗi typecheck/lint/build, 100% unit tests pass.

- [ ] **S4.6 — Chạy E2E Playwright luồng Admin thật (khi BE + Postgres + Redis đang chạy):**
  ```powershell
  npm run test:e2e
  ```
  - Lưu kết quả pass/fail thực tế (không bịa nếu môi trường chưa bật — ghi rõ `BLOCKED` kèm lý do).

- [ ] **S4.7 — Commit (≤ 72 ký tự) & Push `feat/admin-ai-review` (Frontend):**
  ```powershell
  git add -A
  git commit -m "chore(fe): hop nhat proxy-policy va dong bo OpenAPI sau rebase"
  git push --force-with-lease origin feat/admin-ai-review
  ```
  - Mở PR (squash) vào `develop`.

---

## Giai đoạn 5 — Đồng bộ `0.docs` & Hệ thống Tracking (Rubric TC2.1 & TC2.3)

> Thư mục làm việc: `D:\TLCN\docs-repo` và `D:\TLCN\0.docs\tracking\`.

- [ ] **S5.1 — Pull bản `origin/develop` mới nhất trên `docs-repo` (bảo toàn 4 file sửa BR-08/BR-12 ở local):**
  - Tạo nhánh mới từ `origin/develop`: `docs/sync-roster-import-event-and-br08`.
  - Áp dụng `D:\TLCN\handoff_docs_BR08_BR12_cho_Dang\local_BR08_BR12.patch` (chỉ phần nào chưa có trên `origin/develop`).

- [ ] **S5.2 — Đồng bộ `RosterImportEvent` vào `docs-repo/design/class/schema.prisma`:**
  - Copy trực tiếp từ `backend/prisma/schema.prisma` sau khi S1.3 xong và xác minh **SHA-256 khớp 100%** giữa `backend/prisma/schema.prisma` và `docs-repo/design/class/schema.prisma`.

- [ ] **S5.3 — Đồng bộ `RosterImportEvent` vào các tài liệu thiết kế text:**
  - `docs-repo/design/class/ClassDiagram.puml`, `ClassDiagram.mmd`, `Mo_ta_So_do_Lop_ClassDiagram.md` (giữ định danh tiếng Anh; thêm lớp `RosterImportEvent` nối `ExamRound` và `User`).
  - `docs-repo/requirements/SRS_TLCN_v3.0.md` (bảng DDL + đặc tả `operationId` cho `POST /exam-rounds/:id/participants/import/save`).
  - `docs-repo/design/ui/20261017_MO_TA_LUONG_ROLE_VA_MAN_HINH_CHI_TIET_CHO_AI_AGENT.md` (ghi rõ **S23** dùng `operationId` từ snapshot do backend trả và giữ nguyên khi bấm "Thử lại" (Phương chốt 28/11)).
  - **Lưu ý:** Với 2 file nhị phân `.docx` (`SRS_TLCN_v3.0.docx`, `20261016_MoHinhHoaYeuCau.docx`) và ảnh `.png` draw.io: nếu chưa sửa trực tiếp, ghi rõ vào mục **"Nợ đồng bộ tài liệu"** trong `0.docs/tracking/weekly-log/Tuan-XX.md`.

- [ ] **S5.4 — Cập nhật bảng tiến độ & tracking:**
  - Cập nhật `0.docs/tracking/feature-plans/admin-functions-progress.md` kèm commit SHA + lệnh test đã chạy thật.
  - Cập nhật số liệu thật (`test pass`, `% coverage`) vào `0.docs/tracking/TRACKING.md`.
  - Ghi 1 dòng mới vào `0.docs/tracking/AI_USAGE_LOG.md` nêu rõ công cụ, phạm vi, phần AI làm, phần Phương cần kiểm chứng và commit SHA.

- [ ] **S5.5 — Commit & Push nhánh docs, mở PR vào `develop`:**
  ```powershell
  git -C "D:\TLCN\docs-repo" add -A
  git -C "D:\TLCN\docs-repo" commit -m "docs: dong bo RosterImportEvent va BR-08/BR-12 sau tich hop Admin"
  git -C "D:\TLCN\docs-repo" push -u origin docs/sync-roster-import-event-and-br08
  ```

---

## Giai đoạn 6 — Mẫu Báo cáo Kết quả Cuối Phiên (AI Agent bắt buộc trả lại cho Phương)

Sau khi hoàn tất (hoặc dừng ở một bước bị chặn), AI Agent xuất báo cáo ngắn gọn gồm đúng 4 mục:
1. **Đã hoàn thành:** Liệt kê ID bước (`S0.1` → `S5.5`), link PR, nhánh & commit SHA của từng repo.
2. **Bằng chứng kiểm thử thực tế:** Kết quả lệnh `build`, `typecheck`, `lint`, `test`, `test:e2e`, `test:cov` (số file/test pass + `% Lines/% Branch` của các module core).
3. **Chưa làm / Bị chặn (nếu có):** Ghi rõ mã bước, lý do chặn và lệnh/điều kiện cần mở khóa.
4. **Nợ đồng bộ tài liệu còn lại:** Liệt kê file `.docx`/ảnh `.png`/Figma cần con người duyệt thủ công.


## 2026-11-28 — S23: operationId theo snapshot lưới

Phương chốt giữ cơ chế thực tế: backend tạo và trả `operationId` theo snapshot lưới; frontend S23 sử dụng mã này khi Lưu và giữ nguyên khi thử lại cùng snapshot. Không sinh mã mới riêng khi bấm Lưu. Lý do: thống nhất hợp đồng và tính idempotency với mã hiện hành; cần review tích hợp.
