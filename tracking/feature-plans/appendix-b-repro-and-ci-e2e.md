# Kế hoạch triển khai: Tái lập số liệu CAT (R-02b, R-09) & Mở khóa E2E trên CI (Phụ lục B Mục 2–3)

- Slug: `appendix-b-repro-and-ci-e2e`
- F-ID (SRS Mục IX) hoặc mô tả vấn đề: Bổ sung minh chứng tái lập được cho `M2` (benchmark `ComputeEapUseCase`), `M6`/`M7` (mô phỏng CAT `N=200`), và gỡ 11 file E2E backend bị skip + tích hợp Playwright `flows.spec.ts` trên CI (`M3`) theo Phụ lục B Mục 2–3 (`20261211_CAM_KET_SAN_PHAM_VA_METRIC.md`).
- Phạm vi: ☑️ Tiểu luận (TL)  ⬜ Đặc tả Khóa luận (KL)
- Ngày tạo kế hoạch: `2026-12-12`
- Người phụ trách: Phạm Trần Thiên Đăng
- Tuần thực hiện (link): `tracking/weekly-log/Tuan-13.md`

## 1. Tham chiếu bắt buộc

- SRS: Mục IV (`F-03` CAT Engine — Rasch 1PL, EAP lưới đều 41 điểm `[-4, +4]` bước `0.2`, Randomized Top-5 b-matching, Outlier Early Stop `DC-46` `SE < 0.45`), Mục XV (NFR độ trễ & hiệu năng).
- Class Diagram liên quan: `CatEngineService`, `ComputeEapUseCase`, `CheckStoppingCriterionUseCase`, `PickNextSkillUseCase`, `SelectNextItemUseCase`, `ComputeResultUseCase` (`mapThetaToCEFR`).
- Interface/pattern có sẵn cần tuân theo:
  - `backend/src/config/configuration.ts` (đọc tham số CAT từ `ConfigService`, không hardcode ngưỡng).
  - `backend/test/integration/exam-round-postgres.e2e-spec.ts` (quy ước kiểm tra DB test cục bộ `localhost`/`127.0.0.1` + `apt_admin_test`).
  - `backend/.github/workflows/pipeline.yml` và `frontend/.github/workflows/pipeline.yml`.
- Tiêu chí rubric bị ảnh hưởng: `TC2.5` (Kiểm thử phần mềm — automation ≥ 70%, 100% test pass CI, ≥ 4 tầng test), `TC2.6` (CI/CD), `TC2.4` (0 lint error, duplication ≤ 3%), chống đạo văn V4 (mọi số liệu `M2`, `M6`, `M7` phải tái lập được từ mã nguồn repo).

## 2. Thiết kế OOP & cấu trúc dự kiến

- **Backend (`test/repro-cat-benchmark-and-ci-e2e`):**
  1. `src/modules/cat-engine/application/use-cases/compute-eap.benchmark.spec.ts` (`R-02b`):
     - Khởi tạo `ComputeEapUseCase` thật qua `ConfigService` (chuẩn DI, không viết lại công thức EAP).
     - Chạy 1.000 lượt × 25 câu với PRNG có seed cố định (`20261211`), đo `avg`/`p50`/`p95` bằng `performance.now()`, assert `avg < 50 ms` và `p95 < 50 ms`.
  2. `scripts/simulate-cat.ts` + npm script `"simulate:cat"` (`R-09`):
     - Khởi tạo `CatEngineService` thật (DI đầy đủ 4 use case: `PickNextSkillUseCase`, `SelectNextItemUseCase`, `ComputeEapUseCase`, `CheckStoppingCriterionUseCase`) cùng `ConfigService` đọc `configuration()`.
     - Tách rõ các hàm thuần (seeded PRNG, tạo ngân hàng 250 câu `[-4, +4]`, mô phỏng phản hồi Rasch 1PL, ánh xạ CEFR khớp `ComputeResultUseCase.mapThetaToCEFR`, tổng hợp chỉ số `avgItems`, `% SE_THRESHOLD`, `% ITEM_BANK_BOUNDARY`, `% MAX_ITEMS_REACHED`, `RMSE`, `CEFR exact / ±1`).
     - Hỗ trợ tham số `--seed`, `--students`, `--bank` để tái lập chính xác mọi đợt chạy.
  3. `test/support/isolated-test-env.ts` (gỡ 11 file E2E bị skip trên CI):
     - Helper dùng chung (SRP, tránh lặp regex ở 11 file để giữ `jscpd ≤ 3%`):
       - `isSafeIsolatedPostgresUrl(url)`: chỉ cho phép `postgresql://` tới `localhost`/`127.0.0.1` với DB `/apt_admin_test` (CI/local test chuẩn) hoặc `/apt_ai_review_<8 hex>` (disposable container). Chặn tuyệt đối DB thật/host từ xa.
       - `resolveIsolatedRedisPort(port)`: cho phép cổng test cục bộ `6379` (CI/local) hoặc `63657` (isolated container).
       - `resolveIsolatedRedisHost(host)`: chỉ cho phép `127.0.0.1` hoặc `localhost`.
     - Cập nhật 11 file `test/*.e2e-spec.ts` dùng chung helper này và rà soát dọn dữ liệu (`afterAll`) để không xung đột khi chạy tuần tự trên DB CI chung.
- **Frontend (`chore/ci-playwright-e2e`):**
  - Cập nhật `.github/workflows/pipeline.yml` thêm bước chạy Playwright E2E `tests/e2e/flows.spec.ts` (dùng sẵn `MOCK_API=1` trong `playwright.config.ts`) và upload `playwright-report` khi lỗi.
  - Giữ nguyên 2 spec cần backend thật (`admin-exam-real.spec.ts`, `question-grid-real.spec.ts`) chạy độc lập theo fixture riêng.
- **Điểm mở rộng cho KL:** Script mô phỏng nhận tham số qua CLI/env (`CAT_SE_THRESHOLD`, `CAT_MAX_ITEMS`, `CAT_TOP_N_ITEMS`) nên dễ tái sử dụng khi chuyển sang 2PL hoặc ngân hàng câu hỏi hiệu chuẩn thật ở `[KL]`.
- **Rủi ro đã lường trước & phòng tránh:**
  - *Rủi ro 1:* 11 file E2E backend chạy chung DB `apt_admin_test` trên CI có thể xung đột dữ liệu nếu có file quên cleanup hoặc dùng key/email cố định → kiểm tra toàn bộ 11 file dùng `randomUUID()` + `afterAll` cleanup triệt để.
  - *Rủi ro 2:* `flows.spec.ts` có thể đã lệch selector so với UI hiện tại sau Wave 2–3 → phải chạy kiểm chứng thật trước khi đưa vào CI.
  - *Rủi ro 3:* Lặp code regex ở 11 file làm vượt ngưỡng `jscpd ≤ 3%` → gom toàn bộ về `test/support/isolated-test-env.ts`.

## 3. Câu hỏi cần chốt & Quyết định

| # | Câu hỏi | Phương án đã đưa ra & đánh đổi (trade-off) | Quyết định | Lý do chọn | Ngày chốt | Đã nhắc ở báo cáo tuần nào |
|---|---|---|---|---|---|---|
| 1 | Xử lý `M9` (thời gian sinh lô AI) và `M10` (độ chính xác AI) trong bản nháp cam kết | **PA-1 (Khuyến nghị):** Giữ `M9` nhưng tách điều kiện đo `≤ 30 s` cho lượt gọi thành công không bị 503 free-tier (`attempts = 1`), ghi nhận riêng số liệu retry/fallback; giữ nguyên `M10`. **PA-2:** Bỏ `M9` sang chỉ số quan sát, giữ `M10`. **PA-3:** Bỏ cả `M9` và `M10` (dễ bị hội đồng hỏi về chất lượng AI). | **PA-1** | Phản ánh trung thực hiệu năng pipeline (7,88 s khi không nghẽn 503), không tự tạo rủi ro trượt vì giới hạn free-tier, vẫn giữ đủ minh chứng chất lượng AI (`M10`, `M11`). | `2026-12-12` | `Tuan-13.md` |
| 2 | Mở khóa điều kiện `safe` cho 11 file E2E backend trên CI | **PA-1 (Khuyến nghị):** Chấp nhận DB cục bộ `apt_admin_test` hoặc `apt_ai_review_<8 hex>` trên `localhost`/`127.0.0.1` và Redis `6379`/`63657` ở cả CI lẫn local (đồng bộ 6 file `test/integration/`). **PA-2:** Chỉ mở cho `apt_admin_test` khi `CI=true`, local vẫn khóa cứng `63655`/`63657`. | **PA-1** | Cả UAT/develop và local đều là dữ liệu giả; PA-1 cho phép chạy full 59/59 E2E cả trên CI lẫn local trước khi mở PR, vẫn chặn chạy nhầm DB chính/remote. | `2026-12-12` | `Tuan-13.md` |

## 4. Kế hoạch test

- Unit test: `npm test` backend (gồm `compute-eap.benchmark.spec.ts` mới), `npm test` frontend.
- Script mô phỏng: `npm run simulate:cat` trên backend (kiểm tra tính tất định khi chạy 2 lần cùng seed `20261211`, xác nhận đạt `M6 ≤ 20` và `M7 ≥ 85%`).
- Integration / E2E: `npm run test:e2e` backend (mục tiêu `0 skipped` khi chạy với Postgres `apt_admin_test` + Redis `6379` trên CI); `npx playwright test tests/e2e/flows.spec.ts` trên frontend.
- Chất lượng mã: `npm run lint`, `npm run dup`, `npm run typecheck`, `npm run format:check`, `npm run build` ở cả BE và FE.

## 5. Trạng thái

- [x] Đang lên kế hoạch (Mục 1–2 đã điền, mọi câu hỏi mở ở Mục 3 đã được hỏi và chốt)
- [x] Đang code (đã commit & push trên `backend@test/repro-cat-benchmark-and-ci-e2e` `2c480dd` và `frontend@chore/ci-playwright-e2e` `d6509c9`)
- [x] Test pass & Deep Audit (Neon) đã vá sạch 2 Major + 7 Minor:
  - Backend: `npm test` **122 files / 771 tests PASS** (gồm `compute-eap.benchmark.spec.ts` `avg ≈ 0.094–0.096 ms`, `p95 ≈ 0.148 ms < 50 ms`; `isolated-test-env.spec.ts` 13/13), `npm run simulate:cat` tất định (`seed=20261211`, `avgItems=17.91 ≤ 20`, `pctSeThreshold=98.5% ≥ 85%`, `pctOutlierEarlyStop=1.5%`, `pctMaxItems=0%`, `rmse=0.4524`, `cefrWithin1=99.5%`), `lint` 0 lỗi/0 cảnh báo, `dup` 2.98% (≤ 3%), `typecheck`/`format:check`/`build` PASS. *(E2E Postgres/Redis chưa chạy local do máy không bật Docker test — chờ chạy thật trên CI của PR.)*
  - Frontend: `npm test` **52 files / 380 tests PASS**, `npx playwright test tests/e2e/flows.spec.ts` **6/6 PASS** (cả local lẫn mô phỏng `CI=true`), `lint` 0 lỗi, `dup` 2.80% (≤ 3%), `typecheck`/`format:check`/`build` PASS.
- [x] Đã merge vào `develop` (`2026-12-12`) — `backend#31` (`44bd3d3`, CI `48930929521`), `frontend#26` (`855b4e8`, CI `48931041064`), `0.docs#38` (`9e5cab3`)
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md`
- [x] Đã nhắc trong `tracking/weekly-log/Tuan-13.md` và `tracking/DECISIONS_LOG.md`
