# Đánh giá hiện trạng & Kế hoạch hoàn thiện chức năng Role Admin

- **Ngày đánh giá:** 2026-11-27
- **Phạm vi đối chiếu:** Toàn bộ chức năng Role `ADMIN` trong phạm vi Tiểu luận (`F-02`, `F-09`, `F-18`, `F-19`, `F-20`, `F-22`, `F-23`, `F-24`, `F-25`, `F-28`, `F-29`) theo `docs-repo/requirements/SRS_TLCN_v3.0.md` (cập nhật Q1–Q8 ngày 27/11/2026) và `0.docs/tracking/DECISIONS_LOG.md`.
- **Tài liệu điều phối liên quan:** `0.docs/tracking/feature-plans/admin-functions-completion-plan.md`, `0.docs/tracking/feature-plans/admin-functions-progress.md`.
- **Mức độ xác minh:** Kiểm chứng tĩnh trực tiếp trên mã nguồn & `git status` thực tế tại `D:\TLCN\apt-workspace\` (chưa chạy runtime/E2E trong phiên đánh giá này).

---

## 1. Bức tranh tổng thể Workspace (Điểm lệch phân tán nhánh)

Hiện tại mã nguồn chức năng Admin đang bị **tách làm 2 nhóm nhánh/worktree độc lập**, chưa được tích hợp về một bản thống nhất:

| Thư mục trong `apt-workspace/` | Nhánh / Commit | Nội dung Admin hiện có |
|---|---|---|
| `backend/` & `frontend/frontend/` *(checkout chính)* | `feat/admin-exam-rounds` (có thay đổi chưa commit) | Đã triển khai **F-18** (import tài khoản), **F-22** (quản lý tài khoản), **F-29** (tổng quan Admin), **F-19 & F-20** (kỳ thi & lưới tạm roster Redis). **Thiếu toàn bộ F-23–F-28** (`item-generation` rỗng, 7 trang FE là khung stub). |
| `ai-generation-backend/` & `ai-generation-frontend/` *(worktree song song)* | `feat/ai-item-generation` (`7fd5cf2`) & `feat/admin-ai-item-generation` (`8eaa9b3`) | Đã triển khai sơ bộ **F-23–F-28** (sinh lô AI, preview/save import câu hỏi, giao việc, C3, import cuối, duyệt GV) và UI `/admin/item-bank`, `/admin/item-batches`. **Chưa có F-19/F-20 mới** và còn nhiều sai lệch hợp đồng/thiếu sót so với SRS v3.0. |
| `admin-ai-review-backend/` & `admin-ai-review-frontend/` | Detached HEAD tại `7fd5cf2` / `8eaa9b3` (có file sửa dở) | Cùng nền `item-generation`, đang có thay đổi cục bộ chưa commit. |

> **Kết luận nhanh:** Role Admin **chưa hoàn thiện đầy đủ** ở cả checkout chính lẫn khi gộp 2 worktree. Checkout chính hoàn thiện tốt nhóm Tài khoản + Tổng quan + phần lớn Kỳ thi, nhưng **trống hoàn toàn** nhóm Lô câu hỏi/Ngân hàng đề. Worktree AI đã có phần lớn luồng Lô câu hỏi nhưng còn **thiếu nhiều API/UI theo SRS v3.0, còn trang stub, lỗi font tiếng Việt, chạy đồng bộ thay vì BullMQ, và chưa dùng Redis grid cho F-24**.

---

## 2. Ma trận so khớp chức năng Role Admin (SRS v3.0 vs Code thực tế)

| F-ID | Chức năng Admin | Backend (Checkout chính) | Frontend (Checkout chính) | Worktree `ai-generation-*` | Đánh giá tổng thể |
|---|---|---|---|---|---|
| **F-18** | Tạo tài khoản SV/GV (form + import Excel lưới tạm Redis + template + save nền) | ✅ Đầy đủ (`user-admin`, `user-import`) | ✅ Đầy đủ (`/admin/users/import`, `AccountsView`) | Có bản cũ hơn | **Hoàn thiện** (cần test runtime tổng thể) |
| **F-22** | Quản lý tài khoản SV/GV (xem, sửa, khóa/mở khóa, gửi lại MK tạm, nâng/thu hồi Admin) | ✅ Đầy đủ (`user-admin`, `account-actions`, đã chống khóa tự mình & thu hồi Admin cuối nguyên tử) | ✅ Đầy đủ (`/admin/users/students`, `/admin/users/teachers`) | Có bản cũ hơn | **Hoàn thiện** (cần test HTTP/JWT thực tế) |
| **F-29** | Tổng quan hệ thống Admin (`GET /reports/overview`) | 🟡 Gần đủ — cần kiểm tra bổ sung trạng thái `PARTIALLY_IMPORTED` vào `BATCH_STATUSES_NEEDING_ACTION` | ✅ Đầy đủ (`OverviewView`, có bộ lọc kỳ thi thật & làm mới) | Có bản cũ hơn | **Gần hoàn thiện** (1 điểm cần rà soát enum) |
| **F-19** | Quản lý kỳ thi (tạo, sửa, công bố, đóng/hủy, chi tiết & theo dõi thí sinh) | 🟡 Có `GET/POST/PATCH`, `publish`, `close`, `GET /:id/participants`. **Thiếu** `DELETE /:id/participants/:studentId`, `GET /:id/participants/export`; `GET :id` thiếu `ParseUUIDPipe` | 🟡 Có list/new/detail/edit. **Thiếu** nút gỡ SV, nút xuất kết quả dự thi; kỳ `DRAFT` chưa xem được danh sách SV đã nhập ngay trên trang chi tiết | Chưa có bản mới | **Thiếu 2 API + nút thao tác trên trang chi tiết** |
| **F-20** | Import danh sách SV thi (lưới tạm Redis theo kỳ, template, lưu nguyên tử) | ✅ Đã triển khai (`RosterGridController`, `RosterGridUseCase`, Redis grid + transaction + `operationId`) | ✅ Đã có `RosterImportView` (`/admin/exam-rounds/[roundId]/import`) | Chưa có | **Gần hoàn thiện** (cần chốt E2E & nút gỡ SV ở F-19) |
| **F-02** | Ngân hàng câu hỏi (chỉ xem; Admin xem mọi câu, GV chỉ câu được giao) | 🟡 `ItemBankController` chỉ còn `GET /items`, `GET /items/:id` nhưng **còn `TODO` chưa lọc quyền GV** và **vẫn để endpoint `POST /items/generate-explanation`** | ❌ **STUB** (`/admin/item-bank` & `[id]` chỉ render `<h1>item-bank</h1>`, `<h1>[id]</h1>`) | 🟡 Đã có `admin-item-bank.tsx`, nhưng cần đối chiếu trang `[id]` | **Chưa hoàn thiện** (FE stub ở checkout chính; BE còn TODO quyền) |
| **F-09** | Báo cáo thống kê & tra cứu hồ sơ SV (`/admin/reports`, `/admin/students`) | 🟡 Có `class-distribution`, `export-csv`. **Thiếu `GET /reports/error-patterns`** | 🟡 `ReportsView` **gán cứng `undefined` cho `examRoundId`** (thiếu dropdown lọc theo kỳ) và phải bắt lỗi 404 của `error-patterns` | Tương tự | **Thiếu API `error-patterns` + bộ lọc kỳ thi ở FE** |
| **F-23** | Tạo lô câu hỏi bằng AI (nhập skill/CEFR/topic/N, chạy nền BullMQ, sinh kèm giải thích, C1) | ❌ Rỗng (`item-generation.module.ts`) | ❌ **STUB** (`/admin/item-batches/generate` chỉ in `<h1>generate</h1>`) | 🟡 Đã có `POST /item-batches/generate` & `GenerateBatch`, nhưng **chạy đồng bộ trong HTTP request (không BullMQ)**, **hardcode cấu hình LLM/timeout/max=20**, khác route SRS (`POST /item-batches`) | **Chưa tích hợp & lệch kiến trúc (sync vs BullMQ, hardcode)** |
| **F-24** | Import lô câu hỏi từ Excel (lưới tạm Redis, gộp nhiều file, C2, bổ sung giải thích) | ❌ Rỗng | ❌ **STUB** (`/admin/item-batches/import`) | 🟡 Có `POST /item-batches/import/preview` & `save` + `ImportBatch`. **KHÔNG dùng Redis grid** (lưu state React, F5 là mất), **lỗi font tiếng Việt (`?`)**, thiếu tải file mẫu | **Chưa đạt yêu cầu lưới tạm Redis & lỗi UI** |
| **F-25** | Điều phối lô câu hỏi (danh sách/chi tiết lô, `AI_REJECTED`, giao từng câu cho GV A + 1 GV B chung, giao lại, đổi hạn, hủy chờ) | ❌ Rỗng | ❌ **STUB** (`/admin/item-batches`, `[batchId]/assign`, thiếu route `[batchId]`) | 🟡 Có `GET /item-batches`, `:id`, `assign`, `reassign`, `deadlines`. **Thiếu 4 API SRS:** `GET /:id/ai-rejected`, `POST /:id/assign-preview`, `POST /:id/reassign-confirmer`, `POST /:id/cancel-pending`. `teacher-review` còn dùng route cũ `/teacher-review` và chỉ `@Roles(TEACHER)` (chưa cho ADMIN) | **Thiếu 4 API điều phối & chưa tích hợp** |
| **F-28** | Kiểm tra cuối (C3) và Import vào ngân hàng (toàn phần / một phần, xử lý cờ mềm/cứng) | ❌ Rỗng | ❌ **STUB** (`/admin/item-batches/[batchId]/final-check`) | 🟡 BE có `POST /final-check`, `flag-decision`, `import`, nhưng **thiếu `GET /:id/final-check`**. **FE `/final-check/page.tsx` vẫn là STUB ngay cả trong worktree AI!** | **FE Final-Check còn STUB ở mọi nhánh; BE thiếu GET C3** |

---

## 3. Danh sách các điểm Thiếu, Stub/Placeholder và Gán cứng (Hardcode) đã phát hiện

### 3.1. Các màn hình còn Stub / Placeholder (`<h1>...</h1>`)
1. **Tại checkout chính (`apt-workspace/frontend/frontend`):**
   - `src/app/(admin)/admin/item-bank/page.tsx` → chỉ in `item-bank`.
   - `src/app/(admin)/admin/item-bank/[id]/page.tsx` → chỉ in `[id]`.
   - `src/app/(admin)/admin/item-batches/page.tsx` → chỉ in `item-batches`.
   - `src/app/(admin)/admin/item-batches/generate/page.tsx` → chỉ in `generate`.
   - `src/app/(admin)/admin/item-batches/import/page.tsx` → chỉ in `import`.
   - `src/app/(admin)/admin/item-batches/[batchId]/assign/page.tsx` → chỉ in `assign`.
   - `src/app/(admin)/admin/item-batches/[batchId]/final-check/page.tsx` → chỉ in `final-check`.
   - Thiếu hoàn toàn route `src/app/(admin)/admin/item-batches/[batchId]/page.tsx`.
2. **Tại worktree AI (`apt-workspace/ai-generation-frontend`):**
   - `src/app/(admin)/admin/item-batches/[batchId]/final-check/page.tsx` → **vẫn là stub `<h1>final-check</h1>`**!

### 3.2. Các điểm Gán cứng (Hardcode) & Lỗi chất lượng mã
1. **FE Báo cáo thống kê (`apt-workspace/frontend/frontend/src/features/reports/reports-view.tsx`):**
   - Dòng 36: `getClassDistribution(undefined, signal)` — **gán cứng `undefined`**, không truyền `examRoundId` để lọc theo kỳ thi như SRS F-09/F-29.
   - Dòng 44–45: tự bắt `404` cho `GET /reports/error-patterns` và trả `[]` vì backend chưa làm API này.
2. **BE Tạo lô AI (`apt-workspace/ai-generation-backend/src/modules/item-generation/application/create-ai-batch.use-case.ts`):**
   - Dòng 42: gán cứng giới hạn `input.count > 20`.
   - Dòng 51–53: đọc trực tiếp `process.env.LITELLM_*` thay vì inject `ConfigService`.
   - Dòng 65–68: gán cứng `timeoutMs: 90000`, `maxPromptChars: 20000`, `maxResponseBytes: 262144`, `maxOutputTokens: 8192`.
   - Dòng 100: gán cứng `take: 5` câu mẫu few-shot.
   - Chạy đồng bộ trong request thay vì đẩy vào hàng đợi **BullMQ** (dễ timeout HTTP/proxy khi gọi LLM + C1).
3. **BE Kiểm trùng ngữ nghĩa T3 (`check-semantic-duplicates.use-case.ts`):**
   - Tự động trả `{ skipped: true }` nếu `EMBEDDING_CLIENT` chưa được cấu hình (phụ thuộc quyết định mở **Q-9**).
4. **BE Ngân hàng câu hỏi (`apt-workspace/backend/src/modules/item-bank/presentation/item-bank.controller.ts`):**
   - Dòng 21: `TODO: GV chỉ thấy câu được giao (UCGV02, BR-21)` — chưa áp dụng filter theo `reviewerId`/`confirmerId` khi actor là `TEACHER`.
   - Dòng 37–41: còn mở endpoint `POST /items/generate-explanation` (lệch thiết kế v3.0 sinh giải thích kèm lô).
5. **BE BFF Proxy Allowlist (`apt-workspace/frontend/frontend/src/lib/api/proxy-policy.ts`):**
   - Dòng 9: vẫn giữ regex route legacy `approve|reject|clone` và `generate-explanation` đã bị gỡ khỏi BE.
   - Chưa mở đường dẫn cho `item-batches`, `item-imports`, `teacher/tasks/...`, `exam-rounds/:id/participants/:studentId`, `exam-rounds/:id/participants/export`.
6. **FE Import câu hỏi (`apt-workspace/ai-generation-frontend/src/features/admin-item-batches/import-batch.tsx`):**
   - Dòng 6–17: chuỗi thông báo tiếng Việt bị lỗi mã hóa (`"Thi?u n?i dung c?u h?i"`, `"C?n ?? b?n l?a ch?n"`...).
   - Lưu lưới tạm trong React `useState` thay vì Redis (refresh trình duyệt mất toàn bộ lưới).
7. **BE Fallback cấu hình mạng (`auth.module.ts`, `health.controller.ts`):**
   - Fallback cứng `'localhost'` cho Redis host.

### 3.3. Các API Admin trong SRS v3.0 chưa có trong Backend
- `DELETE /api/v1/exam-rounds/:id/participants/:studentId` (gỡ SV khỏi kỳ chưa CLOSED)
- `GET /api/v1/exam-rounds/:id/participants/export` (xuất kết quả dự thi CSV/XLSX)
- `GET /api/v1/reports/error-patterns` (thống kê lỗi thường gặp theo kỹ năng/topic)
- `POST/GET/DELETE /api/v1/item-imports/*` (lưới tạm Redis cho F-24 import câu hỏi + tải template `.xlsx`)
- `GET /api/v1/item-batches/:id/ai-rejected` (xem câu AI loại)
- `POST /api/v1/item-batches/:id/assign-preview` (xem trước phân bổ + `batchRevision`)
- `POST /api/v1/item-batches/:id/reassign-confirmer` (đổi GV B chung)
- `POST /api/v1/item-batches/:id/cancel-pending` (hủy câu đang chờ)
- `GET /api/v1/item-batches/:id/final-check` (đọc báo cáo C3 mới nhất & trạng thái stale)
- Chuyển đổi `/teacher-review` sang hợp đồng đích `/teacher/tasks/reviews`, `/teacher/tasks/confirms`, `/teacher/items/:id/...` và bổ sung quyền `ADMIN` (kế thừa quyền `TEACHER`).

---

## 4. Các quyết định cần người dùng chốt trước khi triển khai (Không tự quyết định)

Theo quy tắc dự án (`GEMINI.md` & `rubric-tracker`), cần người dùng xác nhận các điểm sau trước khi sửa code phụ thuộc:

1. **Chiến lược gộp 2 nhánh/worktree (`feat/admin-exam-rounds` và `feat/ai-item-generation`):**
   - *Phương án A (Khuyến nghị):* Commit & merge sạch `feat/admin-exam-rounds` vào `develop` trước, sau đó rebase `feat/ai-item-generation` lên `develop` và hoàn thiện phần thiếu trên đó.
   - *Phương án B:* Tạo nhánh tích hợp mới từ `feat/admin-exam-rounds` rồi cherry-pick/merge `feat/ai-item-generation` vào để test liên thông ngay.
2. **Kiến trúc chạy F-23 (Tạo lô AI) & F-24 (Import câu hỏi):**
   - Có chuyển `CreateAiBatchUseCase` sang chạy nền **BullMQ** (đúng SRS F-23, tránh timeout HTTP) hay giữ đồng bộ tạm cho demo Tiểu luận?
   - Có chuyển F-24 sang **Redis temporary grid** (giống `user-import` và `roster-grid`, không mất dữ liệu khi F5) hay giữ `preview/save` trên client?
3. **Trạng thái `PARTIALLY_IMPORTED` trong `GET /reports/overview` (F-29):**
   - Có tính `PARTIALLY_IMPORTED` vào chỉ số `batchesNeedingAction` (lô cần Admin xử lý) cùng với `READY_TO_ASSIGN`, `READY_TO_FINALIZE`, `FAILED`, `PARTIAL` hay không?
4. **Điểm mở Q-9 (Embedding model cho T3):**
   - Trong phạm vi Tiểu luận, chọn cấu hình model embedding cụ thể nào qua LiteLLM, hay chấp nhận T3 ở trạng thái `skipped` có cấu hình sẵn port/adapter?

---

## 5. Kế hoạch triển khai chi tiết (Roadmap hoàn thiện Role Admin)

Kế hoạch này bổ trợ trực tiếp và đồng bộ với `admin-functions-completion-plan.md` & `admin-functions-progress.md`:

### Giai đoạn 1 — Khóa nền & Hoàn thiện dứt điểm Kỳ thi + Báo cáo + Ngân hàng đề (Trên `feat/admin-exam-rounds`)
- [ ] **T1.1 (BE F-19/F-20):** Bổ sung `DELETE /exam-rounds/:id/participants/:studentId`, `GET /exam-rounds/:id/participants/export` (CSV/XLSX), thêm `ParseUUIDPipe` cho `GET /exam-rounds/:id`.
- [ ] **T1.2 (FE F-19):** Bổ sung nút gỡ SV (khi kỳ chưa `CLOSED`), nút xuất kết quả dự thi, và cho phép xem danh sách thí sinh đã import ngay khi kỳ ở trạng thái `DRAFT` trên `ExamRoundDetailView`.
- [ ] **T1.3 (BE/FE F-09):** Triển khai `GET /reports/error-patterns` ở BE; thêm bộ lọc chọn kỳ thi (`examRoundId`) vào `ReportsView` ở FE (bỏ gán cứng `undefined`).
- [ ] **T1.4 (BE/FE F-02):** Hoàn thiện filter quyền `TEACHER` (chỉ thấy câu được giao) trong `ItemBankController`, rà soát gỡ `POST /items/generate-explanation` (nếu đã chốt), và nối trang thật cho `/admin/item-bank` & `/admin/item-bank/[id]` (xóa stub).
- [ ] **T1.5 (BE F-29):** Rà soát bổ sung `PARTIALLY_IMPORTED` vào `GetSystemOverviewUseCase` (sau khi người dùng chốt) và kiểm tra lại test integration Postgres/Redis.

### Giai đoạn 2 — Tích hợp & Nâng cấp Module Lô câu hỏi (F-23, F-24, F-25, F-28)
- [ ] **T2.1 (Git Integration):** Merge/rebase sạch 2 nhánh `feat/admin-exam-rounds` và `feat/ai-item-generation` theo phương án người dùng chốt; đồng bộ `schema.prisma`, `@apt/shared-types` và `proxy-policy.ts` (xóa regex legacy, thêm allowlist mới).
- [ ] **T2.2 (BE F-23 — Refactor hết hardcode):** Đưa toàn bộ tham số `LITELLM_*`, `timeoutMs`, `maxCount`, `maxOutputTokens`, `sampleCount` vào `ConfigService`/env; chuyển xử lý sinh câu + C1 sang **BullMQ worker** (nếu chốt) và thống nhất route `POST /api/v1/item-batches`.
- [ ] **T2.3 (BE/FE F-24 — Lưới tạm Redis & Sửa lỗi font):** Nâng cấp import câu hỏi sang Redis temporary grid (`/item-imports/upload|grid|save|template`) cô lập theo `adminId`; sửa toàn bộ chuỗi tiếng Việt bị lỗi `?` trong `import-batch.tsx`.
- [ ] **T2.4 (BE F-25 — Đủ API điều phối):** Bổ sung 4 endpoint còn thiếu (`GET /:id/ai-rejected`, `POST /:id/assign-preview`, `POST /:id/reassign-confirmer`, `POST /:id/cancel-pending`) kèm audit `ItemReviewEvent`; thống nhất route `/teacher/tasks/...` và cấp quyền `ADMIN` + `TEACHER`.
- [ ] **T2.5 (BE/FE F-28 — Hoàn thiện Final-Check):** Bổ sung `GET /item-batches/:id/final-check` ở BE; xây dựng hoàn chỉnh màn hình `/admin/item-batches/[batchId]/final-check` (thay thế trang stub hiện tại) hỗ trợ hiển thị cờ `SOFT`/`HARD`, xử lý `flag-decision`, import từng phần (`PARTIALLY_IMPORTED`) và toàn phần (`DONE`).

### Giai đoạn 3 — Kiểm thử liên thông, E2E & Đồng bộ tài liệu
- [ ] **T3.1 (Verification):** Chạy `npm run build`, `lint`, `typecheck`, `test` (unit + integration Postgres/Redis) trên cả BE và FE sau khi gộp nhánh.
- [ ] **T3.2 (Browser E2E):** Chạy kịch bản thật xuyên suốt cho Role Admin:
  1. Dashboard (`F-29`) → lọc theo kỳ thi → kiểm tra 4 KPI & 2 biểu đồ.
  2. Tài khoản (`F-18`/`F-22`) → tạo lẻ, import Excel, khóa/mở khóa, đổi quyền.
  3. Kỳ thi (`F-19`/`F-20`) → tạo nháp → import roster Excel → công bố → theo dõi → xuất kết quả → đóng kỳ.
  4. Lô câu hỏi (`F-23`/`F-24`/`F-25`/`F-28`) → tạo lô AI / import Excel → xem `AI_REJECTED` → giao GV A & GV B → kiểm tra C3 → import cuối vào Item Bank → xác nhận câu `FINAL_APPROVED` hiện ở `/admin/item-bank`.
- [ ] **T3.3 (Sync & Tracking):** Cập nhật `admin-functions-progress.md`, đồng bộ tài liệu nợ trong `docs-repo/` (SRS `.docx`, OpenAPI, diagrams) và ghi nhật ký tuần + `AI_USAGE_LOG.md`.
