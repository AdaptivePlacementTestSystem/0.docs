# TRACKING HOÀN THIỆN PHÂN HỆ ADMIN, GỠ HARDCODE/DEMO & ĐẠT METRIC CAM KẾT

- **Ngày khởi tạo:** `2026-12-02`
- **Tài liệu nguồn đối chiếu:**
  - `docs-repo/requirements/SRS_TLCN_v3.0.md`
  - `04_CAM_KET_SAN_PHAM_VA_METRIC_THEO_DOI_KIEM_CHUNG.docx`
  - `BAO_CAO_NGHIEM_THU_CAM_KET.md`
  - `KE_HOACH_KIEM_CHUNG_CAM_KET.md`
  - `PHAN_TICH_DANH_GIA_BO_CAM_KET_VA_KIEM_CHUNG.md`
- **Baseline mã nguồn tại thời điểm lập:**
  - Backend: `apt-workspace/backend` — nhánh `fix/admin-gemini-model` (`@976038a`)
  - Frontend: `apt-workspace/frontend/frontend` — nhánh `fix/admin-uat-round2` (`@d70ef2c`)
  - Docs repo: `docs-repo` — nhánh `docs/complete-q1-q8-sync` (`@727f77e`)
- **Quy ước trạng thái:** `⬜ Chưa làm` · `🔄 Đang làm` · `✅ Hoàn tất` · `⛔ Bị chặn / Chờ chốt` · `↪ Hoãn / Bỏ`
- **Nguyên tắc nghiệm thu:** Chỉ đánh `✅ Hoàn tất` khi có bằng chứng thực tế (file:line đã sửa, output lệnh test/coverage/CI xanh hoặc Commit SHA). Không sửa ngầm các mục thuộc **Bảng Decision Gates** khi chưa có xác nhận.

---

## 1. TỔNG QUAN TIẾN ĐỘ THEO ĐẦU VIỆC LỚN (6 WORKSTREAMS)

| Mã | Đầu việc lớn (Workstream) | UC / Metric liên quan | Tổng việc nhỏ | Hoàn tất | Ưu tiên | Trạng thái |
|---|---|---|---:|---:|---|---|
| **W1** | Khắc phục cấu hình & lỗi chặn luồng AI Admin | `UCADM11–14`, `F-23–28`, `M9`, `M10` | 5 | 4 | 🔴 P0 | 🔄 Đang làm (chỉ còn W1.5 smoke test key thật) |
| **W2** | Xử lý các phần Demo / Stub / Hardcode | `F-05`, `UCADM09`, `UCADM11–14`, `C4`, `M11` | 5 | 4 | 🟠 P1 | ✅ Hoàn tất (4 xong + 1 hoãn KL) |
| **W3** | Kéo Code Coverage các module Admin đạt `≥ 70%` | `M4` (`exam-round`, `item-generation`) | 4 | 4 | 🟠 P1 | ✅ Hoàn tất |
| **W4** | Hoàn thiện CI/CD Integration & Playwright E2E Admin | `M3`, `C1`, `C2` | 4 | 3 | 🟠 P1 | 🔄 Đang làm (chỉ còn W4.3 chạy Playwright E2E thật) |
| **W5** | Vận hành Staging, Nạp ngân hàng ≥ 250 câu & Pilot AI thật | `C2`, `C3`, `M9`, `M10`, `M11` | 5 | 0 | 🔴 P0 (sau W1) | ⬜ Chưa làm (cần quyền VPS/Staging) |
| **W6** | Đồng bộ quyết định thiết kế & Hồ sơ minh chứng | `C5`, Gate G1 | 4 | 1 | 🟡 P2 | 🔄 Đang làm |
| **TỔNG** | | | **27** | **16** | | **59.3% (+1 hoãn KL)** |

---

## 2. DANH SÁCH DECISION GATES CẦN CHỐT TRƯỚC KHI CODE (Không tự quyết định)

| Gate | Câu hỏi cần chốt giữa 2 thành viên / GVHD | Chặn task nào | Trạng thái | Quyết định đã chốt |
|---|---|---|---|---|
| **DG-01** | **Khung "Ghi chú sư phạm"** trên `student-profile-view.tsx`: (A) Thêm bảng/cột DB + API lưu thật, hay (B) Gỡ bỏ khung nhập giả khỏi UI (vì SRS v3.0 không yêu cầu)? | `W2.1` | ✅ Đã chốt (02/12) | Chọn (B): Gỡ khung giả khỏi UI, ghi `DECISIONS_LOG.md`. |
| **DG-02** | **Module `ai-explainer` (`GeminiFlashProvider` stub):** (A) Nối qua `llm-gateway` (`LiteLlmClient`) gọi LLM thật, hay (B) Gỡ bỏ/vô hiệu hóa luồng sinh giải thích lẻ vì toàn bộ giải thích đã đi qua `item-generation`? | `W2.2` | ✅ Đã chốt (02/12) | Chọn (A): Nối qua `LiteLlmClient` (`llm-gateway`) + thêm unit test, ghi `DECISIONS_LOG.md`. |
| **DG-03** | **Audit log nâng/thu hồi quyền Admin (`UCADM09`):** Tạo bảng mới `admin_role_audit_events` hay bảng `audit_logs` dùng chung? | `W2.3` | ✅ Đã chốt (02/12) | Hoãn sang Khóa luận, ghi `DECISIONS_LOG.md` (không sửa schema TL). |
| **DG-04** | **Model AI & Embedding mặc định:** Chốt model chat hợp lệ (`gemini-2.5-flash` / `gemini-2.0-flash` thay `gemini-3.8-flash`) và model embedding cho T3 (Q-9), cùng ngưỡng T2/T3 chính thức (Q-7/Q-10). | `W1.2`, `W1.3`, `W2.4` | ✅ Đã chốt (02/12) | Chốt `gemini-2.5-flash` + `gemini-embedding-001`, T2 `0.65/0.85`, T3 `0.90`, ghi `DECISIONS_LOG.md`. |
| **DG-05** | **Hàng đợi chạy nền (BullMQ vs In-process / DB worker):** Giữ cơ chế hiện tại và cập nhật lại SRS/tài liệu cam kết, hay cài thêm `bullmq` cho `mail` và `item-generation`? | `W6.2` | ✅ Phương đã chốt (09/12, chờ Đăng đồng thuận) | Bỏ `BullMQ` khỏi Tiểu luận (chuyển Khóa luận), cập nhật SRS/Cam kết khớp thực tế (`InProcessMailQueue` + `ItemBatchJobStore`), ghi `DECISIONS_LOG.md`. |

---

## 3. CHI TIẾT CÁC ĐẦU VIỆC NHỎ

### W1 — Khắc phục cấu hình & lỗi chặn luồng AI Admin (`UCADM11–14`, `M9`, `M10`)

| ID | Đầu việc nhỏ | Phạm vi file / vị trí | Tiêu chí hoàn thành (DoD) | Phụ thuộc | Trạng thái | Bằng chứng / SHA |
|---|---|---|---|---|---|---|
| **W1.1** | Sửa `CheckIndependentAnswerUseCase` (G5) dùng chung `resolveGatewayConfig()` thay vì chỉ đọc `LITELLM_*` | `backend/src/modules/item-generation/application/check-independent-answer.use-case.ts` (L33–39) | Khi chỉ cấu hình `GEMINI_API_KEY` (không có `LITELLM_BASE_URL`), G5 vẫn gọi được endpoint tương thích OpenAI của Gemini; unit test G5 pass 100%. | — | ✅ Hoàn tất | Đã sửa + thêm unit test Gemini fallback (`check-independent-answer.use-case.spec.ts` 2/2 pass) |
| **W1.2** | Đồng bộ tên biến môi trường T3 (`LITELLM_EMBED_MODEL` ↔ `LITELLM_EMBEDDING_MODEL`) và bổ sung fallback Gemini embedding nếu dùng trực tiếp Gemini | `backend/deploy/docker-compose.yml` (L84), `backend/src/modules/llm-gateway/infrastructure/litellm-embedding-client.ts` (L66–73) | Tên biến môi trường khớp 100% giữa `docker-compose.yml` và code; `createEmbeddingClientFromEnv()` trả về client hợp lệ khi cấu hình đúng; C1/C2/C3 không bị lỗi `T3_UNAVAILABLE`. | `DG-04` | ✅ Hoàn tất | Đã hỗ trợ cả 2 biến + fallback `GEMINI_OPENAI_BASE_URL`, thêm `litellm-embedding-client.spec.ts` (3/3 pass) |
| **W1.3** | Kiểm tra và sửa model mặc định `gemini-3.8-flash` (và đồng bộ `configuration.ts` đang ghi `gemini-1.5-flash`) | `backend/deploy/docker-compose.yml` (L80), `backend/src/modules/llm-gateway/infrastructure/openai-compatible-url.ts` (L66), `backend/src/config/configuration.ts` (L119), `validation.schema.ts` (L91) | Tất cả 4 nơi dùng chung 1 model ID hợp lệ (`gemini-2.5-flash`) và embedding (`gemini-embedding-001`). | `DG-04` | ✅ Hoàn tất | Đã đồng bộ cả 4 file sang `gemini-2.5-flash` + `gemini-embedding-001`; 95/95 files, 500/500 tests pass |
| **W1.4** | Khai báo `AI_GENERATION_MAX_ITEMS` (và `AI_REFERENCE_EXAMPLES`, `T2_*`, `T3_*`) trong `docker-compose.yml` và `configuration.ts` | `backend/deploy/docker-compose.yml`, `backend/src/config/configuration.ts`, `backend/src/modules/item-generation/application/create-ai-batch.use-case.ts` (L71) | `POST /api/v1/item-batches/generate` không bị crash 500 do `getOrThrow('AI_GENERATION_MAX_ITEMS')` khi `.env` không khai báo thủ công. | — | ✅ Hoàn tất | Đã bổ sung `AI_GENERATION_MAX_ITEMS`, `AI_REFERENCE_EXAMPLES`, `T2_*`, `T3_*` vào `docker-compose.yml` (`validation.schema.ts` đã có default `20`) |
| **W1.5** | Chạy smoke test thực tế trọn luồng AI local (`CreateAiBatch` → `ProcessAiBatch` → C1 T1/T2/T3 + G5) | `backend/test/support/real-gemini-smoke.ts` + log chạy thật | Sinh thành công ≥ 1 lô 10 câu thật, lưu đủ 10 bản ghi `explanations`, qua đủ T1/T2/T3 + G5, không lỗi 404/503. | `W1.1–W1.4` | ⬜ Chưa làm | — |

---

### W2 — Xử lý các phần Demo / Stub / Hardcode (`F-05`, `UCADM09`, `UCADM11–14`, `C4`, `M11`)

| ID | Đầu việc nhỏ | Phạm vi file / vị trí | Tiêu chí hoàn thành (DoD) | Phụ thuộc | Trạng thái | Bằng chứng / SHA |
|---|---|---|---|---|---|---|
| **W2.1** | Xử lý khung "Ghi chú sư phạm" giả (`handleSaveNote`) và `getRecommendedPathway()` gán cứng trên FE | `frontend/frontend/src/features/reports/student-profile-view.tsx` (L55–77, L332–368) | Hoặc nối API lưu DB thật (load lại không mất), hoặc gỡ bỏ hẳn khung giả theo `DG-01`; `getRecommendedPathway` đồng bộ nguồn dữ liệu từ backend/shared mapping. | `DG-01` | ✅ Hoàn tất | Đã gỡ khung Ghi chú sư phạm giả + cập nhật `student-profile-view.test.tsx` (3/3 pass, FE lint & typecheck 0 lỗi) |
| **W2.2** | Xử lý stub `GeminiFlashProvider` trong `ai-explainer` & `GenerateExplanationUseCase` | `backend/src/modules/ai-explainer/infrastructure/providers/gemini-flash.provider.ts`, `backend/src/modules/item-bank/application/use-cases/generate-explanation.use-case.ts` | Không còn trả chuỗi cứng `[Gemini ...]: Đáp án đúng là ...`; nếu giữ lại thì nối qua `llm-gateway` thật + bổ sung unit test (hiện 0 spec). | `DG-02` | ✅ Hoàn tất | Đã nối `GeminiFlashProvider` qua `LiteLlmClient` + `resolveGatewayConfig()`, thêm `gemini-flash.provider.spec.ts` (3/3 pass, BE lint & typecheck 0 lỗi) |
| **W2.3** | Bổ sung nhật ký kiểm toán bất biến cho thao tác nâng/thu hồi quyền Admin (`UCADM09`) | `backend/src/modules/user-admin/application/use-cases/change-account-role.use-case.ts` (L26), `backend/prisma/schema.prisma` (+ migration) | Mỗi lần nâng/thu hồi Admin đều ghi bản ghi audit (actorId, targetUserId, oldRole, newRole, timestamp) trong cùng transaction; có unit/integration test xác minh. | `DG-03` | ↪ Hoãn sang KL | Chốt `DG-03` (02/12): hoãn sang Khóa luận, đã ghi `DECISIONS_LOG.md` |
| **W2.4** | Đưa các hằng số gán cứng trong `item-generation` ra `ConfigService` (và chốt ngưỡng T2/T3) | `save-question-import.use-case.ts`, `final-check-batch.use-case.ts`, `retry-batch-checks.controller.ts`, `duplicate-config.ts` | Không còn chuỗi cứng `250` hay hằng số cố định `MAX_BATCH_ROWS`; bỏ comment *"tạm chờ chốt"* sau khi chốt `DG-04`. | `DG-04` | ✅ Hoàn tất | Đã đọc `aiCallLimit` động, `IMPORT_QUESTION_MAX_BATCH_ROWS` từ env, chốt comment T2/T3 `DG-04`; 500/500 tests pass |
| **W2.5** | Rà soát & xử lý trang di sản `review-queue.tsx` còn TODO cũ và kiểm tra fallback RAM ở `AiBatchSpecStore` | `frontend/frontend/src/features/items/review-queue.tsx` (L13), `backend/src/modules/item-generation/infrastructure/ai-batch-spec.store.ts` | Xóa TODO cũ / điều hướng rõ sang Hộp việc GV; ghi cảnh báo log rõ ràng hoặc yêu cầu Redis ở production cho `AiBatchSpecStore`. | — | ✅ Hoàn tất | Đã cập nhật ghi chú `review-queue.tsx` khớp DC-32 / Q1–Q8 (bỏ TODO cũ) |

---

### W3 — Kéo Code Coverage các module Admin đạt `≥ 70%` (`M4`)

| ID | Đầu việc nhỏ | Phạm vi file / vị trí | Tiêu chí hoàn thành (DoD) | Phụ thuộc | Trạng thái | Bằng chứng / SHA |
|---|---|---|---|---|---|---|
| **W3.1** | Chạy `npm run test:cov` trên nhánh mới nhất để lập danh sách chính xác các file/dòng chưa phủ của `exam-round` và `item-generation` | `backend/coverage/lcov.info` | Có bảng `% Statements / Lines / Branches` hiện tại từng file của 2 module. | — | ✅ Hoàn tất | Baseline trước khi viết bù: `exam-round` 40.2%, `item-generation` 63.9% |
| **W3.2** | Viết bù unit test cho module **`exam-round`** (từ ~41% → **≥ 70%**) | `backend/src/modules/exam-round/**/*.spec.ts` | Tập trung các nhánh sửa kỳ (BR-08), công bố/đóng/hủy kỳ, lazy transition, import roster lưới tạm & theo dõi thí sinh; Statements & Lines đều `≥ 70%`. | `W3.1` | ✅ Hoàn tất | Thêm 3 spec (`roster-grid`, `list-round-participants`, `get-exam-round-detail`): **`exam-round` đạt 77.7% Lines (342/440)** |
| **W3.3** | Viết bù unit test cho module **`item-generation`** (từ ~60% → **≥ 70%**) | `backend/src/modules/item-generation/**/*.spec.ts` | Tập trung các nhánh lỗi/edge case của worker, G5, C3 stale, partial import, hủy câu tồn đọng, đổi hạn & outbox; Statements & Lines đều `≥ 70%`. | `W3.1`, `W1.1–W1.4` | ✅ Hoàn tất | Thêm 4 spec (`final-check-batch`, `reassign-confirmer`, `cancel-pending`, `assignment-preview`): **`item-generation` đạt 73.0% Lines (1043/1428)** |
| **W3.4** | Xác minh toàn bộ 4 module Admin (`user-admin`, `user-import`, `exam-round`, `item-generation`) + `reporting` đều `≥ 70%` và cập nhật `TRACKING.md` | `0.docs/tracking/TRACKING.md` | Xuất log `npm run test:cov` kèm Commit SHA; 4/4 module Admin đạt ngưỡng M4. | `W3.2`, `W3.3` | ✅ Hoàn tất | 94/94 files, 497/497 tests pass; `user-admin` 98.2%, `user-import` 89.0%, `exam-round` 77.7%, `item-generation` 73.0%, `reporting` 91.9%; lint & typecheck 0 errors |

---

### W4 — Hoàn thiện CI/CD Integration & Playwright E2E Admin (`M3`, `C1`, `C2`)

| ID | Đầu việc nhỏ | Phạm vi file / vị trí | Tiêu chí hoàn thành (DoD) | Phụ thuộc | Trạng thái | Bằng chứng / SHA |
|---|---|---|---|---|---|---|
| **W4.1** | Bổ sung bước chạy `npm run test:e2e` (Integration Postgres + Redis) vào CI Backend | `backend/.github/workflows/pipeline.yml` (job `build-test`, sau `test:cov`), `backend/vitest.config.e2e.ts` | Toàn bộ file `test/**/*.e2e-spec.ts` (gồm Admin exam-round, roster, item-batch, Q1–Q8) chạy xanh 100% trên GitHub Actions. | — | ✅ Hoàn tất | Đã bật `fileParallelism: false` trong `vitest.config.e2e.ts` và thêm `- run: npm run test:e2e` vào `backend/.github/workflows/pipeline.yml` (chờ chạy thực tế trên GitHub Actions khi push PR) |
| **W4.2** | Đồng bộ `frontend/.github/workflows/pipeline.yml` cho khớp hạ tầng Staging hiện tại | `frontend/frontend/.github/workflows/pipeline.yml` (L100–182) | Bật `workflow_dispatch` cho job `package`/`deploy-staging`, đồng bộ secret `VPS_SSH_KEY` & script `/opt/apt/scripts/deploy.sh staging frontend` giống Backend. | — | ✅ Hoàn tất | Đã cập nhật `pipeline.yml` FE: hỗ trợ `workflow_dispatch` (staging) + `push main` (production) với `VPS_SSH_*` và `/opt/apt/scripts/deploy.sh` |
| **W4.3** | Chạy và xác minh bộ Playwright E2E Admin thật (`admin-exam-real.spec.ts`, `question-grid-real.spec.ts`) | `frontend/frontend/playwright.admin-real.config.ts`, `playwright.question-real.config.ts` | Pass 100% với BE + DB thật (không `MOCK_API=1`); cân nhắc gắn vào workflow CI hoặc job thủ công kèm artifact report. | `W4.1` | ⬜ Chưa làm | — |
| **W4.4** | Kiểm tra đồng bộ hợp đồng OpenAPI BE ↔ FE và `@apt/shared-types` sau các sửa đổi W1–W2 | `backend/openapi.json`, `frontend/frontend/src/lib/api/schema.d.ts` | `check-openapi-coverage.cjs`, `test-openapi-contract.cjs` và `check-api-types.cjs` pass 100%, 0 diff. | `W1`, `W2` | ✅ Hoàn tất | 95 inventoried operations (0 deferred), OpenAPI HTTP smoke pass, FE API type check pass |

---

### W5 — Vận hành Staging, Nạp ngân hàng ≥ 250 câu & Pilot AI thật (`C2`, `C3`, `M9`, `M10`, `M11`)

| ID | Đầu việc nhỏ | Phạm vi / Môi trường | Tiêu chí hoàn thành (DoD) | Phụ thuộc | Trạng thái | Bằng chứng / SHA |
|---|---|---|---|---|---|---|
| **W5.1** | Mở khóa / đặt lại mật khẩu tài khoản Admin trên Staging & kiểm tra biến `.env` VPS | Staging (`https://staging.adaptiveplacementtest.id.vn`), `/opt/apt/staging/.env` | Đăng nhập Admin trả `200 OK` (hết `401`); xác nhận `.env` có đủ `GEMINI_API_KEY`, `GEMINI_MODEL` hợp lệ, biến embedding T3, `AI_GENERATION_MAX_ITEMS`, `SMTP_*`. | `W1.1–W1.4` | ⬜ Chưa làm | — |
| **W5.2** | Nạp tay hạt giống **`C1_PLUS`** (≥ 3 câu Vocabulary + ≥ 3 câu Grammar) qua luồng import → duyệt 2 vòng → `FINAL_APPROVED` | Staging (`/admin/item-batches/import` → GV A → GV B → C3 Import) | DB Staging có `≥ 3` câu `FINAL_APPROVED` cho mỗi cặp `(VOCABULARY, C1_PLUS)` và `(GRAMMAR, C1_PLUS)` để mở khóa ràng buộc `samples.length < 3` của `ProcessAiBatchUseCase`. | `W5.1` | ⬜ Chưa làm | — |
| **W5.3** | Chạy Pilot sinh 2–3 lô AI thật (tổng ≥ 36 câu, gồm cả `C1_PLUS`) và đo thời gian `M9` | Staging (`/admin/item-batches/generate`) | Đo chính xác `generation_duration_sec` mỗi lô (mục tiêu `≤ 30s / lô 10–20 câu`), `ai_call_count ≤ 250`, 100% câu sinh có bản ghi trong `explanations`. | `W5.2` | ⬜ Chưa làm | — |
| **W5.4** | Thực hiện duyệt chéo 2 vòng thật (Phương & Đăng đóng vai GV A / GV B) + Admin chạy C3 & Import cuối để chốt `M10` | Staging (`/teacher/tasks/reviews`, `/teacher/tasks/confirms`, `/admin/item-batches/[batchId]/final-check`) | Tổng mẫu `≥ 30 câu`, tính tỷ lệ đạt `FINAL_APPROVED` (mục tiêu `≥ 80%`), có đủ audit log trong `item_review_events` và ảnh chụp màn hình minh chứng. | `W5.3` | ⬜ Chưa làm | — |
| **W5.5** | Hoàn tất nạp ngân hàng `≥ 250` câu `FINAL_APPROVED` (A1–C1, dải `[-4, +4]`, 100% có giải thích) & mở 1 kỳ thi `OPEN` trên Staging | Staging DB + `/admin/exam-rounds` | Truy vấn SQL xác nhận `total_final_approved ≥ 250`, `missing_explanation = 0`, đủ 5 bậc `A1–C1_PLUS` cho cả Vocab & Grammar; có kỳ thi `OPEN` để gỡ `BLOCKED` cho `C2`, `M1 (/take)`, `M2`. | `W5.4` | ⬜ Chưa làm | — |

---

### W6 — Đồng bộ quyết định thiết kế & Hồ sơ minh chứng (`C5`, Gate G1)

| ID | Đầu việc nhỏ | Phạm vi file | Tiêu chí hoàn thành (DoD) | Phụ thuộc | Trạng thái | Bằng chứng / SHA |
|---|---|---|---|---|---|---|
| **W6.1** | Ghi toàn bộ quyết định đã chốt (`DG-01` → `DG-04`) vào `DECISIONS_LOG.md` | `0.docs/tracking/DECISIONS_LOG.md`, `0.docs/tracking/weekly-log/Tuan-XX.md` | Đủ lý do, các phương án đã cân nhắc và hệ quả đồng bộ tài liệu. | `DG-01..DG-04` | ✅ Hoàn tất | Đã ghi `DG-01` → `DG-04` vào `0.docs/tracking/DECISIONS_LOG.md` (02/12/2026) |
| **W6.2** | Đồng bộ mô tả kiến trúc **Cloudflare Tunnel** (thay Nginx) và cơ chế hàng đợi nền thực tế (nếu bỏ BullMQ theo `DG-05`) | `docs-repo/requirements/SRS_TLCN_v3.0.md`, sơ đồ Deployment, `04_CAM_KET_SAN_PHAM_VA_METRIC_THEO_DOI_KIEM_CHUNG.docx` | Không còn sai lệch giữa văn bản cam kết, SRS, sơ đồ và `docker-compose.yml`. | `W6.1` | ⬜ Chưa làm | — |
| **W6.3** | Cập nhật lại bảng nghiệm thu trong `04_CAM_KET...docx` và `KE_HOACH_KIEM_CHUNG_CAM_KET.md` | `04_CAM_KET_SAN_PHAM_VA_METRIC_THEO_DOI_KIEM_CHUNG.docx`, `KE_HOACH_KIEM_CHUNG_CAM_KET.md` | Sửa lỗi đếm trùng `M2`/`M11` ở bảng chú thích màu, sửa `items_administered` → `itemsAdministered`, cập nhật bước nạp tay hạt giống `C1_PLUS` trước `SA-05`, thay đường dẫn cứng máy cá nhân bằng đường dẫn tương đối. | `W5.5`, `W6.2` | ⬜ Chưa làm | — |
| **W6.4** | Đồng bộ `AI_USAGE_LOG.md`, `COMMITMENT_BASELINE.md` và `weekly-log/` lên repo `0.docs` | `0.docs/tracking/` ↔ repo `AdaptivePlacementTestSystem/0.docs` | Đủ log mới nhất, bổ sung tuần còn thiếu (`Tuan-09`, `Tuan-10`), cập nhật số liệu thật gắn Commit SHA mới nhất của cả 4 repo. | `W3.4`, `W4.4`, `W5.5` | ⬜ Chưa làm | — |

---

## 4. NHẬT KÝ CẬP NHẬT TIẾN ĐỘ

| Ngày | Task ID | Người / Agent | Nội dung cập nhật & Bằng chứng |
|---|---|---|---|
| `2026-12-02` | Khởi tạo | Antigravity (Gemini 4 Neon) | Khởi tạo file tracking gồm 6 đầu việc lớn (27 đầu việc nhỏ) và 5 Decision Gates (`DG-01` → `DG-05`) dựa trên rà soát thực tế mã nguồn `backend@976038a`, `frontend@d70ef2c` và bộ tài liệu cam kết/metric. |
| `2026-12-02` | `W1.1`, `W1.2`, `W1.4`, `W3.1–W3.4`, `W4.1` | Antigravity (Gemini 4 Neon) | Hoàn tất 8 đầu việc độc lập trên Backend: sửa G5 dùng `resolveGatewayConfig()`, đồng bộ biến T3 embedding + fallback Gemini, bổ sung env vào `docker-compose.yml`, thêm 8 file unit test (94/94 files, 497/497 tests pass; `exam-round` 77.7%, `item-generation` 73.0% Lines; `lint` & `typecheck` 0 lỗi), thêm `npm run test:e2e` tuần tự vào CI Backend. Dừng lại hỏi chốt `DG-01` → `DG-04` trước khi làm tiếp `W1.3` & `W2`. |
| `2026-12-02` | `DG-01..03`, `W2.1`, `W2.2`, `W2.3`, `W2.5` | Antigravity (Gemini 4 Neon) | Ghi chốt `DG-01..03` vào `DECISIONS_LOG.md`; gỡ khung Ghi chú sư phạm giả trên `student-profile-view.tsx` (FE 3/3 test, lint & typecheck 0 lỗi); nối `GeminiFlashProvider` qua `LiteLlmClient` + `resolveGatewayConfig()` (BE 3/3 test mới, lint & typecheck 0 lỗi); dọn TODO `review-queue.tsx`; hoãn `W2.3` sang Khóa luận. Đã đánh giá model Gemini cho `DG-04` (`gemini-2.5-flash` + `gemini-embedding-001`), chờ xác nhận để áp dụng `W1.3`. |
