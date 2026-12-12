# Danh sách Defect & Báo cáo lỗi chi tiết (Rubric TC2.5 — Bảng 6.2)

- **Nguồn Bug Tracker:** GitHub Issues `AdaptivePlacementTestSystem/0.docs` (label `type:defect`)
- **Thời điểm tổng hợp:** 2026-12-12

## 1. Tổng hợp trạng thái Defect

| Tổng số Defect | Open | In Progress | Fixed (chờ verify) | Verified (đã đóng) | Blocker / Critical còn mở |
|---:|---:|---:|---:|---:|---:|
| **11** | 0 | 0 | 0 | 11 | **0** |

## 2. Bảng theo dõi Defect (Bug Tracker Summary)

| Defect ID | Issue | TestCase ID | Module | Summary | Severity | Priority | Reporter | Assigned To | Status | Fix PR / Commit | Regression Test Ref | Verified By & Date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DEF-001 | [#1](https://github.com/AdaptivePlacementTestSystem/0.docs/issues) | ADM_025 | FE | Không tải được danh sách câu hỏi tại /admin/item-bank dù dữ liệu ngân hàng có sẵn 591 câu Đã vào ngân hàng. | Critical | High | Phuong | Phuong | Verified | `frontend` PR `#14` (`72f16ca`, `src/features/admin-item-batches/admin-item-bank.tsx`) | `frontend/tests/unit/admin-item-bank.test.tsx :: hiển thị dữ liệu và lọc tìm kiếm` (mock `{ data: [...], total: 1 }`) | Phương — 2026-12-12 (Verified trực tiếp trên Staging `BE@44bd3d3`/`FE@855b4e8`: `/admin/item-bank` hiển thị `Tổng cộng: 611 câu hỏi`, 20 dòng/trang, không còn thông báo sai định dạng — `testing/evidence/20261212-final-acceptance/DEF_001_admin_item_bank.png`) |
| DEF-002 | [#2](https://github.com/AdaptivePlacementTestSystem/0.docs/issues) | ADM_026 | BE | Màn hình Nhập Excel lô câu hỏi thiếu nút tải file mẫu rõ ràng và file mẫu xuất ra chỉ có dòng tiêu đề, không có dòng ví dụ hướng dẫn giá trị hợp lệ. | Major | High | Phuong | Phuong | Verified | `backend` PR `#16` (`7f01922`, `parse-question-spreadsheet.use-case.ts`) + `frontend` PR `#14` (`72f16ca`, `import-batch.tsx`) | `backend/src/modules/item-generation/application/question-import.spec.ts :: tạo mẫu Excel đúng tiêu đề và chứa 2 dòng ví dụ hợp lệ` | Phương — 2026-12-12 (Verified trực tiếp trên Staging `BE@44bd3d3`/`FE@855b4e8`: có nút `Tải mẫu Excel (.xlsx)`; file `question-import-template.xlsx` có tiêu đề + 2 dòng ví dụ (VOCABULARY A2, GRAMMAR B1) — `testing/evidence/20261212-final-acceptance/DEF_002_import_page_template_button.png`, `testing/evidence/20261212-final-acceptance/DEF_002_template_downloaded.xlsx`) |
| DEF-003 | [#3](https://github.com/AdaptivePlacementTestSystem/0.docs/issues) | ADM_027 | BE | Không tạo được lô câu hỏi bằng AI dù môi trường đã cấu hình `GEMINI_API_KEY` và `GEMINI_MODEL`. | Critical | High | Phuong | Phuong | Verified | `backend` PR `#16` (`7f01922`, `openai-compatible-url.ts`, `create-ai-batch.use-case.ts`, `process-ai-batch.use-case.ts`, `deploy/docker-compose.yml`) | `backend/src/modules/item-generation/application/create-ai-batch.use-case.spec.ts :: falls back to Gemini OpenAI-compatible gateway when only GEMINI_API_KEY is configured (BUG-09)` | Phương — 2026-12-12 (Verified trực tiếp trên Staging `BE@44bd3d3`/`FE@855b4e8`: tạo lô AI qua giao diện thành công, không lỗi `503`, sau ~39 s lô chuyển `Chờ giao việc` (lô `587ace77…`, GENERATE 21,97 s) — `testing/evidence/20261212-final-acceptance/DEF_003_generate_form.png`, `testing/evidence/20261212-final-acceptance/DEF_003_generate_result.png`) |
| DEF-021 | [#21](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/21) | TCH_007 | BE | GV vai A sửa câu hỏi trùng hoàn toàn nội dung (hoặc toàn bộ câu + phương án + giải thích) với câu đã có trong ngân hàng/lô khác nhưng hệ thống vẫn trả 200 OK và cho lưu thay vì chặn lỗi 422 DUPLICATE_AFTER_EDIT. | Major | High | dangpham258 | Chưa gán | Verified | `backend` PR `#21` (`b3465de`, nhánh `fix/uat-student-teacher-bugs` `e5fe8bf`) | `backend/src/modules/item-bank/application/use-cases/review/teacher-review.spec.ts :: chặn trùng theo contentFingerprint chuẩn khi chỉnh sửa (Issue #21 / BR-27) & chặn trùng khi nội dung câu hỏi trùng nguyên văn dù contentHash khác (Issue #21 / BR-27)` | Phương — 2026-12-12 (Verified trực tiếp trên Staging `BE@44bd3d3`/`FE@855b4e8`: GV A sửa câu thành bản trùng hoàn toàn → `422 DUPLICATE_AFTER_EDIT`, UI hiện `Nội dung sau khi sửa bị trùng với câu đã có.` — `testing/evidence/20261212-final-acceptance/DEF_021_TCH_007_duplicate_after_edit_422.png`, `testing/evidence/20261212-final-acceptance/DEF_021_TCH_024_api_results.json`) |
| DEF-022 | [#22](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/22) | STU_010 | BE | Khi thí sinh đã trả lời đủ 8 câu và đồng hồ đếm ngược về 00:00, hệ thống chuyển sang trang Kết quả /student/results/[sessionId] nhưng API trả lỗi 400 "Phiên làm bài chưa hoàn thành" thay vì tự động chấm điểm TIMEOUT và hiển thị kết quả CEFR. | Major | High | dangpham258 | Chưa gán | Verified | `backend` PR `#21` (`b3465de`, nhánh `fix/uat-student-teacher-bugs` `e5fe8bf`) | `backend/src/modules/test-session/application/use-cases/get-session-result.use-case.spec.ts :: tự chốt COMPLETED + TIMEOUT khi hết giờ và đã làm >= 8 câu (Issue #22 / STU_010) & chốt ABANDONED + TIMEOUT và vẫn ném BadRequestException khi hết giờ nhưng < 8 câu (Issue #22 / STU_011)` | Phương — 2026-12-12 (Verified trực tiếp trên Staging `BE@44bd3d3`/`FE@855b4e8`: kỳ 5 phút, SV trả lời 8 câu rồi để hết giờ → phiên `7ce9bc30…` tự chốt `COMPLETED` + `TIMEOUT` (05:46:52Z), trang Kết quả hiện `Hết thời gian làm bài`, CEFR Pre-A1 (θ −2,30, SE 0,63), không còn lỗi `400` — `testing/evidence/20261212-final-acceptance/DEF_022_STU_010_step3_result_timeout.png`) |
| DEF-023 | [#23](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/23) | STU_016 | BE | Khi Sinh viên mở trực tiếp /student/exams/[roundId] của kỳ thi không thuộc danh sách thí sinh, Backend ném ForbiddenException thiếu mã lỗi NOT_IN_ROUND khiến giao diện chỉ hiện thông báo chung "Bạn không có quyền thực hiện thao tác này.". | Minor | Medium | dangpham258 | Chưa gán | Verified | `backend` PR `#21` (`b3465de`, nhánh `fix/uat-student-teacher-bugs` `e5fe8bf`) | `backend/src/modules/exam-round/application/use-cases/get-exam-round-detail.use-case.spec.ts :: chặn 403 NOT_IN_ROUND nếu sinh viên không thuộc danh sách kỳ thi (Issue #23)` | Đăng — 2026-12-12 (Verified trực tiếp trên Staging `BE@50eebc2`/`FE@b836cd8`: API trả `403 NOT_IN_ROUND`, UI hiển thị đúng `"Bạn không thuộc danh sách thi của kỳ này."` — `testing/evidence/20261212-staging-verify/DEF_023_STU_016_not_in_round.png`) |
| DEF-024 | [#24](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/24) | STU_002 | FE | Sau khi đồng bộ ngưỡng dừng CAT Rasch 1PL sang SE < 0.45 (PR #18 trên .docs), giao diện Frontend ở màn giới thiệu bài thi S03 và trang Kết quả S05 vẫn ghi cứng "SE < 0.35". | Minor | Medium | dangpham258 | Chưa gán | Verified | `frontend` PR `#18` (`6707202`, nhánh `fix/uat-student-teacher-ui` `f6fd787`) | `frontend/tests/unit/exam-intro.test.tsx :: hiển thị ngưỡng dừng SE < 0.45 nhất quán (Issue #24) & frontend/tests/unit/result-card.test.tsx :: hiển thị ngưỡng SE < 0.45 và enum MAX_ITEMS_REACHED/ITEM_BANK_BOUNDARY (Issue #24)` | Đăng — 2026-12-12 (Verified trực tiếp trên Staging `FE@b836cd8`: S05 hiển thị đúng `"Đạt SE < 0.45 (Hiện tại)"`, không còn `"SE < 0.35"` — `testing/evidence/20261212-staging-verify/DEF_024_S05_result.png`) |
| DEF-025 | [#25](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/25) | STU_013 | FE | Khi nhấn nút "Xem giải thích chi tiết đáp án" trên trang Kết quả /student/results/[sessionId], giao diện mở Dialog tại chỗ giữ nguyên URL thay vì điều hướng sang trang /student/results/[sessionId]/review theo chuẩn tuyến Q6. | Minor | Medium | dangpham258 | Chưa gán | Verified | `frontend` PR `#18` (`6707202`, nhánh `fix/uat-student-teacher-ui` `f6fd787`) | `frontend/tests/unit/result-view.test.tsx :: render nút 'Xem giải thích chi tiết đáp án' là Link điều hướng sang /student/results/[sessionId]/review thay vì mở Dialog (Issue #25)` | Đăng — 2026-12-12 (Verified trực tiếp trên Staging `FE@b836cd8`: bấm nút trên S05 điều hướng sang `/student/results/76515888-a89c-4428-9b6f-21166a24ef45/review`, đủ 4 tab lọc và giải thích AI — `testing/evidence/20261212-staging-verify/DEF_025_S06_review.png`) |
| DEF-026 | [#26](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/26) | STU_015 | BE | Nhánh Outlier Early Stop trong CheckStoppingCriterionUseCase dừng ngay tại câu thứ 8 khi θ > 1.5 hoặc θ < -2.5 mà không kiểm tra điều kiện hội tụ ΔSE < 0.01 trong 3 câu liên tiếp theo SRS Mục 4.5, đồng thời cấu hình mặc định CAT_SE_THRESHOLD trong mã nguồn vẫn là 0.35 thay vì 0.45 theo DC-46. | Major | High | dangpham258 | Chưa gán | Verified | `backend` PR `#21` (`b3465de`, nhánh `fix/uat-student-teacher-bugs` `05bd5a4`) | `backend/src/modules/cat-engine/application/services/cat-engine.service.spec.ts :: checkStoppingCriterion (SRS Mục 4.5, DC-46) & fallback mặc định` (19 tests) + `backend/src/modules/test-session/application/use-cases/submit-response.use-case.spec.ts :: truyền seHistory và kiểm tra dừng sớm Outlier Early Stop` (3 tests) | Phương — 2026-12-12 (Verified trực tiếp trên Staging `BE@44bd3d3`/`FE@855b4e8`: phiên trả lời sai hết `7d514574…`: θ < −2,5 từ câu 10 nhưng `|ΔSE|` ≥ 0,023 nên **không** dừng sớm ở câu 8; dừng `SE_THRESHOLD` ở câu 15 khi SE = 0,4488 (< 0,45, chứng tỏ ngưỡng mặc định không còn là 0,35) — `testing/evidence/20261212-final-acceptance/DEF_026_all_wrong_trajectory_readonly.out.txt`. Nhánh dừng sớm khi `ΔSE < 0.01` chưa tái hiện được trên ngân hàng Staging, chỉ có bằng chứng unit test CI) |
| DEF-028 | [#28](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/28) | ADM_035 | FE | Trang chi tiết kỳ thi ở trạng thái Bản nháp không có nút/giao diện thêm lẻ từng sinh viên, buộc Quản trị viên phải thao tác qua luồng Import file Excel. | Major | Medium | Hphuong01675 | Hphuong01675 | Verified | `backend` PR `#26` (`0a801de`) + `frontend` PR `#22` (`ef59715`) | `backend/src/modules/exam-round/application/use-cases/admin-exam-rounds.use-case.spec.ts` & `exam-round.controller.spec.ts` (43/43 pass) + `frontend/tests/unit/exam-round-detail.test.tsx` (5/5 pass) | Phương — 2026-12-12 (Verified trực tiếp trên Staging `BE@44bd3d3`/`FE@855b4e8`: kỳ `Bản nháp` có nút `Thêm thí sinh`, thêm MSSV 23110289 thành công — `testing/evidence/20261212-final-acceptance/DEF_028_draft_round_detail.png`, `testing/evidence/20261212-final-acceptance/DEF_028_add_participant_dialog.png`, `testing/evidence/20261212-final-acceptance/DEF_028_participant_added.png`) |
| DEF-029 | [#29](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/29) | ADM_029 | FE | Khi mở 'Xem chi tiết' câu hỏi trong trang chi tiết lô, kết quả kiểm tra hiển thị mã kỹ thuật tiếng Anh thô và bị lặp nhiều dòng giống nhau. | Minor | Medium | Hphuong01675 | Hphuong01675 | Verified | `frontend` PR `#19` (`ff5f312`, `src/features/admin-item-batches/check-reason-labels.ts`, `batch-detail.tsx`) | `frontend/tests/unit/check-reason-labels.test.ts` | Phương — 2026-12-12 (Verified trực tiếp trên Staging `BE@44bd3d3`/`FE@855b4e8`: chi tiết lô hiển thị nhãn tiếng Việt, không còn mã thô, không lặp dòng — `testing/evidence/20261212-final-acceptance/DEF_029_batch_detail.png`, `testing/evidence/20261212-final-acceptance/DEF_029_batch_detail_expanded.png`) |

## 3. Phiếu báo cáo lỗi chi tiết (14 trường chuẩn Bảng 6.2)

### DEF-001 — [BUG-04] Màn hình Ngân hàng câu hỏi (/admin/item-bank) luôn báo 'Dữ liệu ngân hàng câu hỏi không đúng định dạng'

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | ADM_025 |
| **Name** | [BUG-04] Màn hình Ngân hàng câu hỏi (/admin/item-bank) luôn báo 'Dữ liệu ngân hàng câu hỏi không đúng định dạng' |
| **Reporter** | Phuong |
| **Submit Date** | 2026-11-29 |
| **Summary** | Không tải được danh sách câu hỏi tại /admin/item-bank dù dữ liệu ngân hàng có sẵn 591 câu Đã vào ngân hàng. |
| **URL** | https://staging.adaptiveplacementtest.id.vn/admin/item-bank |
| **Screenshot** | Ảnh chụp UAT staging ngày 2026-11-29 (`staging-uat-bugfix-plan.md`, BUG-04) |
| **Platform** | Web (Next.js App Router + NestJS API) |
| **Operating System** | Windows 11 |
| **Browser** | Google Chrome |
| **Severity** | Critical |
| **Assigned to** | Phuong |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `frontend` PR `#14` (`72f16ca`, `src/features/admin-item-batches/admin-item-bank.tsx`) |
| **Regression Test Ref** | `frontend/tests/unit/admin-item-bank.test.tsx :: hiển thị dữ liệu và lọc tìm kiếm` (mock `{ data: [...], total: 1 }`) |
| **CI Run Link** | Đã merge `develop` (`frontend` PR `#14` `72f16ca`), chờ re-test trên Staging; Verified trực tiếp trên Staging `BE@44bd3d3`/`FE@855b4e8` (2026-12-12): `/admin/item-bank` hiển thị `Tổng cộng: 611 câu hỏi`, 20 dòng/trang, không còn thông báo sai định dạng — `testing/evidence/20261212-final-acceptance/DEF_001_admin_item_bank.png` |

**Description:** Khi Admin mở màn hình Ngân hàng câu hỏi, hệ thống trả về dữ liệu dạng `{ data: BankItem[], total: number }` nhưng component `AdminItemBank` (dòng 97) vẫn kiểm tra `!Array.isArray(q.data)` nên luôn rơi vào nhánh báo lỗi định dạng và chặn hiển thị bảng.

**Root Cause:** Điều kiện guard dòng 97 kiểm tra `!Array.isArray(q.data)` không tương thích với payload phân trang `{ data: BankItem[], total: number }` từ `GET /api/v1/items`.

**Steps to Reproduce:**
1. Đăng nhập tài khoản ADMIN (`admin@example.test`) trên staging.
2. Bấm mục 'Ngân hàng câu hỏi' trên Sidebar bên trái.
3. Quan sát khu vực bảng danh sách câu hỏi.

**Expected Result:** Hiển thị bảng danh sách các câu hỏi Đã vào ngân hàng kèm bộ lọc Kỹ năng, CEFR, Trạng thái và nút xem chi tiết.

**Actual Result:** Không hiển thị bảng câu hỏi; màn hình hiện dòng thông báo lỗi 'Dữ liệu ngân hàng câu hỏi không đúng định dạng.'

**Notes:** Phát hiện khi kiểm thử UAT trên môi trường staging (nhánh develop).

---

### DEF-002 — [BUG-06] Màn hình Nhập Excel lô câu hỏi (/admin/item-batches/import) thiếu nút tải file mẫu nổi bật và file mẫu chưa có dòng ví dụ

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | ADM_026 |
| **Name** | [BUG-06] Màn hình Nhập Excel lô câu hỏi (/admin/item-batches/import) thiếu nút tải file mẫu nổi bật và file mẫu chưa có dòng ví dụ |
| **Reporter** | Phuong |
| **Submit Date** | 2026-11-29 |
| **Summary** | Màn hình Nhập Excel lô câu hỏi thiếu nút tải file mẫu rõ ràng và file mẫu xuất ra chỉ có dòng tiêu đề, không có dòng ví dụ hướng dẫn giá trị hợp lệ. |
| **URL** | https://staging.adaptiveplacementtest.id.vn/admin/item-batches/import |
| **Screenshot** | Ảnh chụp UAT staging ngày 2026-11-29 (`staging-uat-bugfix-plan.md`, BUG-06) |
| **Platform** | Web (Next.js App Router + NestJS API) |
| **Operating System** | Windows 11 |
| **Browser** | Google Chrome |
| **Severity** | Major |
| **Assigned to** | Phuong |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR `#16` (`7f01922`, `parse-question-spreadsheet.use-case.ts`) + `frontend` PR `#14` (`72f16ca`, `import-batch.tsx`) |
| **Regression Test Ref** | `backend/src/modules/item-generation/application/question-import.spec.ts :: tạo mẫu Excel đúng tiêu đề và chứa 2 dòng ví dụ hợp lệ` |
| **CI Run Link** | Đã merge `develop` (`backend` PR `#16` `7f01922`, `frontend` PR `#14` `72f16ca`), chờ re-test trên Staging; Verified trực tiếp trên Staging `BE@44bd3d3`/`FE@855b4e8` (2026-12-12): có nút `Tải mẫu Excel (.xlsx)`; file `question-import-template.xlsx` có tiêu đề + 2 dòng ví dụ (VOCABULARY A2, GRAMMAR B1) — `testing/evidence/20261212-final-acceptance/DEF_002_import_page_template_button.png`, `testing/evidence/20261212-final-acceptance/DEF_002_template_downloaded.xlsx` |

**Description:** Khi Admin vào màn hình Nhập lô câu hỏi từ Excel, nút tải mẫu chỉ là chữ gạch chân nhỏ khó nhận biết và tệp mẫu xuất từ `ParseQuestionSpreadsheetUseCase.template()` chỉ có 1 dòng tiêu đề trống, thiếu 1–2 dòng ví dụ minh họa định dạng `Skill`, `CEFR`, `Topic`, `Answer`, `IRT`.

**Root Cause:** `ParseQuestionSpreadsheetUseCase.template()` chỉ sinh dòng tiêu đề trống chưa có dòng mẫu; màn hình `ImportBatch` chỉ render nút dạng text gạch chân nhỏ khó nhận biết.

**Steps to Reproduce:**
1. Đăng nhập tài khoản ADMIN trên staging.
2. Mở mục 'Lô câu hỏi' → bấm nút 'Nhập Excel'.
3. Tìm nút tải file mẫu (.xlsx) và mở tệp tải về.

**Expected Result:** Hiển thị nút 'Tải file mẫu (.xlsx)' nổi bật kèm biểu tượng tải xuống; tệp tải về có đầy đủ tiêu đề cột chuẩn và 2 dòng ví dụ hợp lệ (1 Từ vựng, 1 Ngữ pháp) có thể upload kiểm tra ngay.

**Actual Result:** Giao diện chưa có nút tải mẫu trực quan và tệp mẫu chỉ có dòng tiêu đề rỗng, không có dòng ví dụ.

**Notes:** Phát hiện khi kiểm thử UAT trên môi trường staging (nhánh develop).

---

### DEF-003 — [BUG-09] Bấm 'Tạo lô' AI (/admin/item-batches/generate) báo lỗi 503 'Chưa cấu hình dịch vụ AI cho tạo câu hỏi' dù đã cấu hình GEMINI_API_KEY

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | ADM_027 |
| **Name** | [BUG-09] Bấm 'Tạo lô' AI (/admin/item-batches/generate) báo lỗi 503 'Chưa cấu hình dịch vụ AI cho tạo câu hỏi' dù đã cấu hình GEMINI_API_KEY |
| **Reporter** | Phuong |
| **Submit Date** | 2026-11-29 |
| **Summary** | Không tạo được lô câu hỏi bằng AI dù môi trường đã cấu hình `GEMINI_API_KEY` và `GEMINI_MODEL`. |
| **URL** | https://staging.adaptiveplacementtest.id.vn/admin/item-batches/generate |
| **Screenshot** | Ảnh chụp UAT staging ngày 2026-11-29 (`staging-uat-bugfix-plan.md`, BUG-09) |
| **Platform** | Web (Next.js App Router + NestJS API) |
| **Operating System** | Windows 11 |
| **Browser** | Google Chrome |
| **Severity** | Critical |
| **Assigned to** | Phuong |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR `#16` (`7f01922`, `openai-compatible-url.ts`, `create-ai-batch.use-case.ts`, `process-ai-batch.use-case.ts`, `deploy/docker-compose.yml`) |
| **Regression Test Ref** | `backend/src/modules/item-generation/application/create-ai-batch.use-case.spec.ts :: falls back to Gemini OpenAI-compatible gateway when only GEMINI_API_KEY is configured (BUG-09)` |
| **CI Run Link** | Đã merge `develop` (`backend` PR `#16` `7f01922`), chờ re-test trên Staging; Verified trực tiếp trên Staging `BE@44bd3d3`/`FE@855b4e8` (2026-12-12): tạo lô AI qua giao diện thành công, không lỗi `503`, sau ~39 s lô chuyển `Chờ giao việc` (lô `587ace77…`, GENERATE 21,97 s) — `testing/evidence/20261212-final-acceptance/DEF_003_generate_form.png`, `testing/evidence/20261212-final-acceptance/DEF_003_generate_result.png` |

**Description:** `CreateAiBatchUseCase` và `ProcessAiBatchUseCase` yêu cầu cứng hai biến `LITELLM_BASE_URL` và `LITELLM_MODEL` mà không tự động fallback sang endpoint OpenAI-compatible của Gemini (`https://generativelanguage.googleapis.com/v1beta/openai`) + `GEMINI_MODEL` khi hệ thống đã cấu hình `GEMINI_API_KEY`; đồng thời `deploy/docker-compose.yml` cũng chưa truyền các biến `LITELLM_*`.

**Root Cause:** `CreateAiBatchUseCase` và `ProcessAiBatchUseCase` chỉ đọc `LITELLM_BASE_URL` & `LITELLM_MODEL` mà không fallback sang Gemini OpenAI-compatible endpoint khi môi trường chỉ cấu hình `GEMINI_API_KEY` + `GEMINI_MODEL`.

**Steps to Reproduce:**
1. Đăng nhập tài khoản ADMIN trên staging.
2. Mở mục 'Lô câu hỏi' → bấm nút 'Tạo lô AI'.
3. Nhập Tên lô = 'TEST', chọn Kỹ năng = 'Ngữ pháp', CEFR = 'A2', Số câu = 5.
4. Bấm nút 'Tạo lô'.

**Expected Result:** Hệ thống tạo lô thành công, chuyển trạng thái 'Đang sinh câu hỏi' và điều hướng sang trang chi tiết lô.

**Actual Result:** Giao diện báo lỗi màu đỏ 'Chưa cấu hình dịch vụ AI cho tạo câu hỏi' (Backend trả về 503 Service Unavailable).

**Notes:** Phát hiện khi kiểm thử UAT trên môi trường staging (nhánh develop).

---
### DEF-021 — [DEFECT][TCH_007] Lưu sửa câu hỏi trùng nội dung với câu đã tồn tại không bị chặn DUPLICATE_AFTER_EDIT

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | TCH_007 |
| **Name** | [DEFECT][TCH_007] Lưu sửa câu hỏi trùng nội dung với câu đã tồn tại không bị chặn DUPLICATE_AFTER_EDIT |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-04 |
| **Summary** | GV vai A sửa câu hỏi trùng hoàn toàn nội dung (hoặc toàn bộ câu + phương án + giải thích) với câu đã có trong ngân hàng/lô khác nhưng hệ thống vẫn trả 200 OK và cho lưu thay vì chặn lỗi 422 DUPLICATE_AFTER_EDIT. |
| **URL** | PATCH /api/v1/teacher/items/:id (/teacher/tasks/reviews/[batchId]) |
| **Screenshot** | D:\DaiHoc\TLCN\KiemThu\evidence\20261204\teacher\TCH_007_step4_dup_stem.png và TCH_007_step4_full_dup.png |
| **Platform** | API (Backend) |
| **Operating System** | Windows 11 |
| **Browser** | Chrome (Playwright Chromium) |
| **Severity** | Major |
| **Assigned to** | Chưa gán |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR `#21` (`b3465de`, nhánh `fix/uat-student-teacher-bugs` `e5fe8bf`) |
| **Regression Test Ref** | `backend/src/modules/item-bank/application/use-cases/review/teacher-review.spec.ts :: chặn trùng theo contentFingerprint chuẩn khi chỉnh sửa (Issue #21 / BR-27) & chặn trùng khi nội dung câu hỏi trùng nguyên văn dù contentHash khác (Issue #21 / BR-27)` |
| **CI Run Link** | Đã merge `develop` (`backend` PR `#21` `b3465de`), local lint/typecheck/format/test pass 100%, chờ verify trên Staging; Verified trực tiếp trên Staging `BE@44bd3d3`/`FE@855b4e8` (2026-12-12): GV A sửa câu thành bản trùng hoàn toàn → `422 DUPLICATE_AFTER_EDIT`, UI hiện `Nội dung sau khi sửa bị trùng với câu đã có.` — `testing/evidence/20261212-final-acceptance/DEF_021_TCH_007_duplicate_after_edit_422.png`, `testing/evidence/20261212-final-acceptance/DEF_021_TCH_024_api_results.json` |

**Description:** Đối chiếu mã nguồn phát hiện 2 nguyên nhân gốc ở backend/src/modules/item-bank/application/use-cases/review/edit-item.use-case.ts:
1. Hàm computeItemContentHash() tự định nghĩa bằng chuỗi ${normContent}######, **lệch hoàn toàn** với hàm chuẩn contentFingerprint() của module item-generation (JSON.stringify({ content, options, correctAnswer, explanation })). Do đó khi GV A sửa câu trùng hệt 100% với câu đã được import/sinh AI/seed theo contentFingerprint, hash không khớp và kiểm tra T1 bỏ lọt hoàn toàn.
2. Khi GV A sửa phần nội dung câu hỏi (content) trùng nguyên văn với một câu hỏi khác chưa bị loại (nhưng khác phương án hoặc giải thích), kiểm tra hiện tại chỉ so contentHash toàn phần nên không chặn DUPLICATE_AFTER_EDIT.

**Steps to Reproduce:**
1. Đăng nhập tài khoản Giảng viên vai A và mở chi tiết lô cần duyệt tại /teacher/tasks/reviews/[batchId].
2. Chọn một câu đang ở trạng thái chờ duyệt vòng 1 ([QA-A3]).
3. Sửa nội dung câu hỏi trùng hoàn toàn với câu đã tồn tại ([QA-A1]), hoặc sửa trùng cả nội dung + 4 phương án A–D + giải thích rồi nhấn nút "Lưu sửa".

**Expected Result:** Hệ thống từ chối lưu với mã lỗi 422 DUPLICATE_AFTER_EDIT và giao diện hiển thị "Lỗi kiểm tra bản sửa: Nội dung sau khi sửa bị trùng với câu đã có.", không lưu đè.

**Actual Result:** API PATCH /api/proxy/teacher/items/:id trả HTTP 200 OK, giao diện thông báo "Đã lưu bản sửa." và lưu thành công câu hỏi bị trùng lặp.

**Notes:** Phát hiện trong đợt UAT Student & Teacher ngày 2026-12-04 trên backend/develop (d86c7d9). Liên quan SRS F-26, BR-27, UCGV04.

---

### DEF-022 — [DEFECT][STU_010] Hết giờ làm bài khi đã trả lời >= 8 câu chuyển sang trang Kết quả bị báo lỗi 'Phiên làm bài chưa hoàn thành'

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | STU_010 |
| **Name** | [DEFECT][STU_010] Hết giờ làm bài khi đã trả lời >= 8 câu chuyển sang trang Kết quả bị báo lỗi 'Phiên làm bài chưa hoàn thành' |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-04 |
| **Summary** | Khi thí sinh đã trả lời đủ 8 câu và đồng hồ đếm ngược về 00:00, hệ thống chuyển sang trang Kết quả /student/results/[sessionId] nhưng API trả lỗi 400 "Phiên làm bài chưa hoàn thành" thay vì tự động chấm điểm TIMEOUT và hiển thị kết quả CEFR. |
| **URL** | GET /api/v1/sessions/:id/result (/student/results/[sessionId]) |
| **Screenshot** | D:\DaiHoc\TLCN\KiemThu\evidence\20261204\student\STU_010_at_0000.png |
| **Platform** | API (Backend) |
| **Operating System** | Windows 11 |
| **Browser** | Chrome (Playwright Chromium) |
| **Severity** | Major |
| **Assigned to** | Chưa gán |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR `#21` (`b3465de`, nhánh `fix/uat-student-teacher-bugs` `e5fe8bf`) |
| **Regression Test Ref** | `backend/src/modules/test-session/application/use-cases/get-session-result.use-case.spec.ts :: tự chốt COMPLETED + TIMEOUT khi hết giờ và đã làm >= 8 câu (Issue #22 / STU_010) & chốt ABANDONED + TIMEOUT và vẫn ném BadRequestException khi hết giờ nhưng < 8 câu (Issue #22 / STU_011)` |
| **CI Run Link** | Đã merge `develop` (`backend` PR `#21` `b3465de`), local lint/typecheck/format/test pass 100%, chờ verify trên Staging; Verified trực tiếp trên Staging `BE@44bd3d3`/`FE@855b4e8` (2026-12-12): kỳ 5 phút, SV trả lời 8 câu rồi để hết giờ → phiên `7ce9bc30…` tự chốt `COMPLETED` + `TIMEOUT` (05:46:52Z), trang Kết quả hiện `Hết thời gian làm bài`, CEFR Pre-A1 (θ −2,30, SE 0,63), không còn lỗi `400` — `testing/evidence/20261212-final-acceptance/DEF_022_STU_010_step3_result_timeout.png` |

**Description:** Khi đồng hồ tại ExamRunner (exam-runner.tsx) chạm 0:00, Frontend chuyển hướng ngay sang /student/results/[sessionId] để gọi GET /api/v1/sessions/:id/result. Tuy nhiên GetSessionResultUseCase (backend/src/modules/test-session/application/use-cases/get-session-result.use-case.ts) không gọi SessionCleanupService để chốt phiên quá hạn (K5/DC-20), mà kiểm tra thẳng session.status !== COMPLETED rồi ném 400 BadRequestException('Phiên làm bài chưa hoàn thành'). Ngoài ra, nếu thí sinh đã hết hạn expiresAt và chủ động sang trang Kết quả thì không nên bắt chờ thêm 60 giây ân hạn mới chấm điểm.

**Steps to Reproduce:**
1. Đăng nhập tài khoản Sinh viên và bắt đầu bài thi trong kỳ đang mở (/student/exams/[roundId]/take).
2. Trả lời và nộp đủ 8 câu hỏi.
3. Không nộp thêm câu nào, chờ đồng hồ đếm ngược chạm 0:00 để hệ thống tự chuyển sang /student/results/[sessionId].

**Expected Result:** Hệ thống tự động kết thúc phiên với lý do TIMEOUT, chấm điểm và hiển thị trang Kết quả gồm mức CEFR và lý do "Hết thời gian làm bài"; trên /student/history hiển thị trạng thái "Hết giờ (chấm điểm)".

**Actual Result:** Trang /student/results/[sessionId] hiển thị lỗi "Phiên làm bài chưa hoàn thành" kèm toast báo lỗi; nhấn "Thử lại" vẫn lỗi do phiên chưa được chốt.

**Notes:** Phát hiện trong đợt UAT Student & Teacher ngày 2026-12-04 trên backend/develop (d86c7d9). Liên quan SRS F-04, K5, DC-20.

---

### DEF-023 — [DEFECT][STU_016] Mở kỳ thi không thuộc danh sách trả lỗi chung FORBIDDEN thay vì mã NOT_IN_ROUND

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | STU_016 |
| **Name** | [DEFECT][STU_016] Mở kỳ thi không thuộc danh sách trả lỗi chung FORBIDDEN thay vì mã NOT_IN_ROUND |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-04 |
| **Summary** | Khi Sinh viên mở trực tiếp /student/exams/[roundId] của kỳ thi không thuộc danh sách thí sinh, Backend ném ForbiddenException thiếu mã lỗi NOT_IN_ROUND khiến giao diện chỉ hiện thông báo chung "Bạn không có quyền thực hiện thao tác này.". |
| **URL** | GET /api/v1/exam-rounds/:id (/student/exams/[roundId]) |
| **Screenshot** | D:\DaiHoc\TLCN\KiemThu\evidence\20261204\student\STU_016_notassigned.png |
| **Platform** | API (Backend) |
| **Operating System** | Windows 11 |
| **Browser** | Chrome (Playwright Chromium) |
| **Severity** | Minor |
| **Assigned to** | Chưa gán |
| **Priority** | Medium |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR `#21` (`b3465de`, nhánh `fix/uat-student-teacher-bugs` `e5fe8bf`) |
| **Regression Test Ref** | `backend/src/modules/exam-round/application/use-cases/get-exam-round-detail.use-case.spec.ts :: chặn 403 NOT_IN_ROUND nếu sinh viên không thuộc danh sách kỳ thi (Issue #23)` |
| **CI Run Link** | Đã merge `develop` (`backend` PR `#21` `b3465de`), đã Verified trực tiếp trên Staging `50eebc2` (2026-12-12, `testing/evidence/20261212-staging-verify/DEF_023_STU_016_not_in_round.png`) |

**Description:** Trong backend/src/modules/exam-round/application/use-cases/get-exam-round-detail.use-case.ts (dòng 60), khi kiểm tra thí sinh không có trong bảng exam_round_participants, hệ thống ném new ForbiddenException('Bạn không thuộc danh sách thí sinh của kỳ thi này') mà không gắn { code: ErrorCode.NOT_IN_ROUND, message: ... }. Frontend đã có bản dịch chuẩn vi.errors.NOT_IN_ROUND = "Bạn không thuộc danh sách thi của kỳ này." nhưng không nhận được mã NOT_IN_ROUND nên rơi vào thông báo chung của FORBIDDEN.

**Steps to Reproduce:**
1. Đăng nhập bằng tài khoản Sinh viên không thuộc danh sách của một kỳ thi đang mở.
2. Mở trực tiếp đường dẫn /student/exams/[roundId] của kỳ thi đó.

**Expected Result:** Hệ thống từ chối truy cập/bắt đầu phiên và hiển thị rõ thông báo "Bạn không thuộc danh sách thi của kỳ này." (mã lỗi NOT_IN_ROUND).

**Actual Result:** Giao diện hiển thị lỗi chung "Bạn không có quyền thực hiện thao tác này." (HTTP 403 không có code: NOT_IN_ROUND).

**Notes:** Phát hiện trong đợt UAT Student & Teacher ngày 2026-12-04 trên backend/develop (d86c7d9). Liên quan SRS F-04, UCSV02.

---

### DEF-024 — [DEFECT][STU_002] Giao diện giới thiệu kỳ thi S03 và trang Kết quả S05 vẫn hiển thị ngưỡng cũ 'SE < 0.35' thay vì 'SE < 0.45'

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | STU_002 |
| **Name** | [DEFECT][STU_002] Giao diện giới thiệu kỳ thi S03 và trang Kết quả S05 vẫn hiển thị ngưỡng cũ 'SE < 0.35' thay vì 'SE < 0.45' |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-04 |
| **Summary** | Sau khi đồng bộ ngưỡng dừng CAT Rasch 1PL sang SE < 0.45 (PR #18 trên .docs), giao diện Frontend ở màn giới thiệu bài thi S03 và trang Kết quả S05 vẫn ghi cứng "SE < 0.35". |
| **URL** | /student/exams/[roundId] và /student/results/[sessionId] |
| **Screenshot** | D:\DaiHoc\TLCN\KiemThu\evidence\20261204\student\STU_002_intro.png và STU_025_step1_result.png |
| **Platform** | Web (Frontend) |
| **Operating System** | Windows 11 |
| **Browser** | Chrome (Playwright Chromium) |
| **Severity** | Minor |
| **Assigned to** | Chưa gán |
| **Priority** | Medium |
| **Status** | **Verified** |
| **Fix PR / Commit** | `frontend` PR `#18` (`6707202`, nhánh `fix/uat-student-teacher-ui` `f6fd787`) |
| **Regression Test Ref** | `frontend/tests/unit/exam-intro.test.tsx :: hiển thị ngưỡng dừng SE < 0.45 nhất quán (Issue #24) & frontend/tests/unit/result-card.test.tsx :: hiển thị ngưỡng SE < 0.45 và enum MAX_ITEMS_REACHED/ITEM_BANK_BOUNDARY (Issue #24)` |
| **CI Run Link** | Đã merge `develop` (`frontend` PR `#18` `6707202`), đã Verified trực tiếp trên Staging `b836cd8` (2026-12-12, `testing/evidence/20261212-staging-verify/DEF_024_S05_result.png`) |

**Description:** Các chuỗi văn bản hiển thị ngưỡng sai số chuẩn dừng bài thi trên Frontend chưa được cập nhật đồng bộ với quyết định chốt ngưỡng SE < 0.45:
- frontend/src/features/exam/exam-intro.tsx dòng 113: Tối đa 25 câu hỏi (Dừng khi SE < 0.35)
- frontend/src/features/exam/exam-intro.tsx dòng 176: Bài thi có thể dừng sớm (từ câu 8) khi đạt độ tin cậy chuẩn (SE < 0.35).
- frontend/src/features/result/result-card.tsx dòng 151 & 305: "Đạt ngưỡng tin cậy (SE < 0.35)" và Đạt SE < 0.35 (đồng thời dòng 310/319 so sánh "MAX_ITEMS"/"BOUNDARY" thay vì hỗ trợ thêm enum BE "MAX_ITEMS_REACHED"/"ITEM_BANK_BOUNDARY").

**Steps to Reproduce:**
1. Đăng nhập tài khoản Sinh viên, mở /student/dashboard.
2. Nhấn "Bắt đầu bài thi" trên một kỳ thi đang mở để vào /student/exams/[roundId].
3. Kiểm tra dòng mô tả số câu tối đa và Lưu ý số 6 trên màn hình S03 (cũng như pill lý do dừng trên S05 sau khi thi xong).

**Expected Result:** Màn hình giới thiệu hiển thị "Tối đa 25 câu hỏi (Dừng khi SE < 0.45)" và lưu ý số 6 ghi "SE < 0.45"; trang Kết quả hiển thị "Đạt SE < 0.45" nhất quán với thuật toán backend.

**Actual Result:** Cả màn hình S03 lẫn trang Kết quả S05 đều hiển thị "SE < 0.35" dù bài thi dừng thực tế khi SE < 0.45 (ví dụ SE = 0.41).

**Notes:** Phát hiện trong đợt UAT Student & Teacher ngày 2026-12-04 trên frontend/develop (ce40c9f). Liên quan quyết định 20261203_QUYET_DINH_CHOT_NGUONG_SE_045.md.

---

### DEF-025 — [DEFECT][STU_013] Nút 'Xem giải thích chi tiết đáp án' trên S05 mở hộp thoại tại chỗ thay vì điều hướng sang /student/results/[sessionId]/review

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | STU_013 |
| **Name** | [DEFECT][STU_013] Nút 'Xem giải thích chi tiết đáp án' trên S05 mở hộp thoại tại chỗ thay vì điều hướng sang /student/results/[sessionId]/review |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-04 |
| **Summary** | Khi nhấn nút "Xem giải thích chi tiết đáp án" trên trang Kết quả /student/results/[sessionId], giao diện mở Dialog tại chỗ giữ nguyên URL thay vì điều hướng sang trang /student/results/[sessionId]/review theo chuẩn tuyến Q6. |
| **URL** | /student/results/[sessionId] -> /student/results/[sessionId]/review |
| **Screenshot** | D:\DaiHoc\TLCN\KiemThu\evidence\20261204\student\STU_013_dialog.png |
| **Platform** | Web (Frontend) |
| **Operating System** | Windows 11 |
| **Browser** | Chrome (Playwright Chromium) |
| **Severity** | Minor |
| **Assigned to** | Chưa gán |
| **Priority** | Medium |
| **Status** | **Verified** |
| **Fix PR / Commit** | `frontend` PR `#18` (`6707202`, nhánh `fix/uat-student-teacher-ui` `f6fd787`) |
| **Regression Test Ref** | `frontend/tests/unit/result-view.test.tsx :: render nút 'Xem giải thích chi tiết đáp án' là Link điều hướng sang /student/results/[sessionId]/review thay vì mở Dialog (Issue #25)` |
| **CI Run Link** | Đã merge `develop` (`frontend` PR `#18` `6707202`), đã Verified trực tiếp trên Staging `b836cd8` (2026-12-12, `testing/evidence/20261212-staging-verify/DEF_025_S06_review.png`) |

**Description:** ResultCard (frontend/src/features/result/result-card.tsx:621-632) đã có sẵn nút <Link href="/student/results//review"> và tuyến /student/results/[sessionId]/review/page.tsx đã được xây dựng hoàn chỉnh theo quyết định Q6. Tuy nhiên ResultView (frontend/src/features/result/result-view.tsx:48) đang truyền callback onOpenReview={(sid) => setReviewSessionId(sid)} để bật Dialog lồng tại chỗ thay vì điều hướng sang trang riêng /review.

**Steps to Reproduce:**
1. Đăng nhập Sinh viên và mở trang Kết quả /student/results/[sessionId] của một bài thi đã hoàn thành.
2. Nhấn nút "Xem giải thích chi tiết đáp án".
3. Quan sát thanh địa chỉ URL và màn hình hiển thị.

**Expected Result:** Điều hướng sang trang /student/results/[sessionId]/review hiển thị danh sách câu đã làm, đánh dấu lựa chọn, đáp án đúng, giải thích AI và 4 tab lọc.

**Actual Result:** URL giữ nguyên /student/results/[sessionId] và hiển thị hộp thoại Dialog tại chỗ (tuy 4 tab lọc bên trong hoạt động đúng).

**Notes:** Phát hiện trong đợt UAT Student & Teacher ngày 2026-12-04 trên frontend/develop (ce40c9f). Liên quan SRS F-05, Q6, UCSV05.

---

### DEF-026 — [DEFECT][STU_015] CheckStoppingCriterionUseCase thiếu điều kiện ΔSE < 0.01 trong 3 câu liên tiếp cho Outlier Early Stop (và mặc định CAT_SE_THRESHOLD vẫn là 0.35)

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | STU_015 |
| **Name** | [DEFECT][STU_015] CheckStoppingCriterionUseCase thiếu điều kiện ΔSE < 0.01 trong 3 câu liên tiếp cho Outlier Early Stop (và mặc định CAT_SE_THRESHOLD vẫn là 0.35) |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-04 |
| **Summary** | Nhánh Outlier Early Stop trong CheckStoppingCriterionUseCase dừng ngay tại câu thứ 8 khi θ > 1.5 hoặc θ < -2.5 mà không kiểm tra điều kiện hội tụ ΔSE < 0.01 trong 3 câu liên tiếp theo SRS Mục 4.5, đồng thời cấu hình mặc định CAT_SE_THRESHOLD trong mã nguồn vẫn là 0.35 thay vì 0.45 theo DC-46. |
| **URL** | POST /api/v1/sessions/:id/responses (CheckStoppingCriterionUseCase / SubmitResponseUseCase) |
| **Screenshot** | Audit trực tiếp mã nguồn `backend/src/modules/cat-engine/application/use-cases/check-stopping-criterion.use-case.ts` (dòng 5–66) và `backend/src/modules/test-session/application/use-cases/submit-response.use-case.ts` (dòng 94–99) ngày 2026-12-04. Trong đợt test hộp đen `STU_015`, phiên thi dừng ngay ở câu 8 với `θ = +2.1057, SE = 0.6505` dù SE chưa đi ngang. |
| **Platform** | API (Backend) |
| **Operating System** | Windows 11 |
| **Browser** | N/A |
| **Severity** | Major |
| **Assigned to** | Chưa gán |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR `#21` (`b3465de`, nhánh `fix/uat-student-teacher-bugs` `05bd5a4`) |
| **Regression Test Ref** | `backend/src/modules/cat-engine/application/services/cat-engine.service.spec.ts :: checkStoppingCriterion (SRS Mục 4.5, DC-46) & fallback mặc định` (19 tests) + `backend/src/modules/test-session/application/use-cases/submit-response.use-case.spec.ts :: truyền seHistory và kiểm tra dừng sớm Outlier Early Stop` (3 tests) |
| **CI Run Link** | Đã merge `develop` (`backend` PR `#21` `b3465de`), local lint/typecheck/build/prettier/test (520/520) pass 100%, chờ verify trên Staging; Verified trực tiếp trên Staging `BE@44bd3d3`/`FE@855b4e8` (2026-12-12): phiên trả lời sai hết `7d514574…`: θ < −2,5 từ câu 10 nhưng `|ΔSE|` ≥ 0,023 nên **không** dừng sớm ở câu 8; dừng `SE_THRESHOLD` ở câu 15 khi SE = 0,4488 (< 0,45, chứng tỏ ngưỡng mặc định không còn là 0,35) — `testing/evidence/20261212-final-acceptance/DEF_026_all_wrong_trajectory_readonly.out.txt`. Nhánh dừng sớm khi `ΔSE < 0.01` chưa tái hiện được trên ngân hàng Staging, chỉ có bằng chứng unit test CI |

**Description:** Đối chiếu `0.docs/requirements/SRS_TLCN_v3.0.md` Mục 4.5 (dòng 263, 281–292) và `0.docs/decisions/20261203_QUYET_DINH_CHOT_NGUONG_SE_045.md` (`DC-46` Mục 3 điểm 3) với mã nguồn `backend`:

1. `CheckStoppingParams` trong `backend/src/modules/cat-engine/application/use-cases/check-stopping-criterion.use-case.ts` (dòng 5–11) chỉ nhận `{ itemCount, standardError, currentTheta, expiresAt }`, chưa có lịch sử sai số chuẩn `seHistory`, và `SubmitResponseUseCase` (dòng 94–99) chưa truyền chuỗi `seAfter` của các câu đã trả lời.
2. Nhánh Outlier Early Stop (dòng 57–66) chỉ kiểm tra `itemCount >= 8 && (currentTheta < -2.5 || currentTheta > 1.5)`, bỏ qua hoàn toàn điều kiện `Math.abs(SE[k] - SE[k-1]) < 0.01 && Math.abs(SE[k-1] - SE[k-2]) < 0.01` trong 3 câu liên tiếp. Hệ quả là thí sinh có năng lực vượt mốc +1.5 hoặc -2.5 bị dừng ngay ở câu thứ 8 kể cả khi SE vẫn đang giảm đáng kể.
3. Giá trị fallback mặc định của `CAT_SE_THRESHOLD` trong `check-stopping-criterion.use-case.ts`, `src/config/configuration.ts`, `src/config/validation.schema.ts` và `.env.example` vẫn là `0.35` thay vì `0.45` theo `DC-46`.

**Steps to Reproduce:**
1. Bắt đầu một phiên thi CAT (`POST /api/v1/sessions`) hoặc gọi trực tiếp `CheckStoppingCriterionUseCase.execute(...)`.
2. Trả lời đúng liên tiếp 8 câu hỏi có độ khó cao sao cho `theta > 1.5` tại câu 8 trong khi `SE` vẫn đang giảm mạnh qua 3 câu gần nhất (ví dụ `SE = [..., 0.72, 0.68, 0.65]`, `dSE1 = 0.03 >= 0.01`, `dSE2 = 0.04 >= 0.01`).
3. Quan sát kết quả `shouldStop` và `stoppingReason` trả về.

**Expected Result:** - Khi `itemCount >= 8` và `theta > 1.5` hoặc `theta < -2.5`, hệ thống chỉ dừng với lý do `ITEM_BANK_BOUNDARY` khi đồng thời thỏa `|SE[k] - SE[k-1]| < 0.01` VÀ `|SE[k-1] - SE[k-2]| < 0.01` (SE đi ngang trong 3 câu liên tiếp).
- Nếu `ΔSE >= 0.01` (SE vẫn đang giảm đáng kể), phiên thi phải tiếp tục để đo chính xác hơn thay vì dừng sớm ở câu 8.
- Giá trị mặc định `CAT_SE_THRESHOLD` trong cấu hình backend và `.env.example` là `0.45` (đồng bộ `DC-46`).

**Actual Result:** Hệ thống trả `shouldStop: true, reason: "ITEM_BANK_BOUNDARY"` ngay tại câu thứ 8 ngay cả khi `SE` vẫn đang giảm mạnh (`ΔSE >= 0.01`), vì không kiểm tra `seHistory`. Ngoài ra khi không đặt biến môi trường `CAT_SE_THRESHOLD`, backend fallback về `0.35`.

**Notes:** Phát hiện khi rà soát đối chiếu mã nguồn `backend` (`develop` `d86c7d9` / `fix/uat-student-teacher-bugs` `e5fe8bf`) với `SRS_TLCN_v3.0.md` Mục 4.5 và `DC-46` (`20261203_QUYET_DINH_CHOT_NGUONG_SE_045.md`).

---

### DEF-028 — [DEFECT][ADM_035] Kỳ thi ở trạng thái Bản nháp (/admin/exam-rounds/[roundId]) chưa hỗ trợ thêm lẻ từng sinh viên trực tiếp trên giao diện

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | ADM_035 |
| **Name** | [DEFECT][ADM_035] Kỳ thi ở trạng thái Bản nháp (/admin/exam-rounds/[roundId]) chưa hỗ trợ thêm lẻ từng sinh viên trực tiếp trên giao diện |
| **Reporter** | Hphuong01675 |
| **Submit Date** | 2026-12-07 |
| **Summary** | Trang chi tiết kỳ thi ở trạng thái Bản nháp không có nút/giao diện thêm lẻ từng sinh viên, buộc Quản trị viên phải thao tác qua luồng Import file Excel. |
| **URL** | https://staging.adaptiveplacementtest.id.vn/admin/exam-rounds/[roundId] |
| **Screenshot** | Kết quả kiểm thử UAT Admin (`TLCN_TestCases.xlsx`, sheet `ADM_035`, ngày 2026-12-05).  <img width="1024" height="548" alt="issue-28-adm-035" src="https://github.com/user-attachments/assets/ea045e75-a405-47b2-8568-52d02fa55e3c" /> |
| **Platform** | Web (Next.js App Router + NestJS API) |
| **Operating System** | Windows 11 |
| **Browser** | Google Chrome |
| **Severity** | Major |
| **Assigned to** | Hphuong01675 |
| **Priority** | Medium |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR `#26` (`0a801de`) + `frontend` PR `#22` (`ef59715`) |
| **Regression Test Ref** | `backend/src/modules/exam-round/application/use-cases/admin-exam-rounds.use-case.spec.ts` & `exam-round.controller.spec.ts` (43/43 pass) + `frontend/tests/unit/exam-round-detail.test.tsx` (5/5 pass) |
| **CI Run Link** | Đã merge develop (2026-12-10), chờ re-test trên Staging; Verified trực tiếp trên Staging `BE@44bd3d3`/`FE@855b4e8` (2026-12-12): kỳ `Bản nháp` có nút `Thêm thí sinh`, thêm MSSV 23110289 thành công — `testing/evidence/20261212-final-acceptance/DEF_028_draft_round_detail.png`, `testing/evidence/20261212-final-acceptance/DEF_028_add_participant_dialog.png`, `testing/evidence/20261212-final-acceptance/DEF_028_participant_added.png` |

**Description:** Khi Quản trị viên mở trang chi tiết một kỳ thi đang ở trạng thái Bản nháp (`ExamRoundDetailView`), thanh nút thao tác chỉ có 'Sửa kỳ thi', 'Nhập danh sách thi', 'Công bố' và 'Hủy kỳ'. Không có nút hay hộp thoại cho phép bổ sung lẻ từng sinh viên theo MSSV trực tiếp trên màn hình chi tiết kỳ thi.

**Steps to Reproduce:**
1. Đăng nhập tài khoản Quản trị viên.
2. Mở mục 'Kỳ thi' (`/admin/exam-rounds`) và chọn một kỳ thi đang ở trạng thái 'Bản nháp'.
3. Quan sát thanh nút thao tác ở đầu trang và khu vực 'Theo dõi thí sinh' để tìm nút thêm lẻ từng sinh viên.

**Expected Result:** Hiển thị nút thêm lẻ từng sinh viên (ví dụ 'Thêm thí sinh' / 'Thêm sinh viên') bên cạnh nút 'Nhập danh sách thi' để Quản trị viên bổ sung trực tiếp một sinh viên mà không cần tạo file Excel.

**Actual Result:** Chỉ hiển thị các nút 'Sửa kỳ thi', 'Nhập danh sách thi', 'Công bố', 'Hủy kỳ'; không có nút hay giao diện thêm lẻ từng sinh viên, chỉ hỗ trợ thêm qua luồng Import file Excel.

**Notes:** Phát hiện khi kiểm thử UI thủ công phân hệ Admin (F-20, UCADM16, S22).

---

### DEF-029 — [DEFECT][ADM_029] Chi tiết lô câu hỏi (/admin/item-batches/[batchId]) hiển thị mã kỹ thuật tiếng Anh thô (C1: DUPLICATE_NEAR_SUSPECT, C1: INDEPENDENT_ANSWER_CHECKED) và bị lặp nhiều dòng

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | ADM_029 |
| **Name** | [DEFECT][ADM_029] Chi tiết lô câu hỏi (/admin/item-batches/[batchId]) hiển thị mã kỹ thuật tiếng Anh thô (C1: DUPLICATE_NEAR_SUSPECT, C1: INDEPENDENT_ANSWER_CHECKED) và bị lặp nhiều dòng |
| **Reporter** | Hphuong01675 |
| **Submit Date** | 2026-12-07 |
| **Summary** | Khi mở 'Xem chi tiết' câu hỏi trong trang chi tiết lô, kết quả kiểm tra hiển thị mã kỹ thuật tiếng Anh thô và bị lặp nhiều dòng giống nhau. |
| **URL** | https://staging.adaptiveplacementtest.id.vn/admin/item-batches/[batchId] |
| **Screenshot** | Kết quả kiểm thử UAT Admin (`TLCN_TestCases.xlsx`, sheet `ADM_029`, Bước 1 = Fail, ngày 2026-12-06).  <img width="1024" height="421" alt="issue-29-adm-029" src="https://github.com/user-attachments/assets/6c6dba22-0c56-4bf3-8ab5-239be19232be" /> |
| **Platform** | Web (Next.js App Router + NestJS API) |
| **Operating System** | Windows 11 |
| **Browser** | Google Chrome |
| **Severity** | Minor |
| **Assigned to** | Hphuong01675 |
| **Priority** | Medium |
| **Status** | **Verified** |
| **Fix PR / Commit** | `frontend` PR `#19` (`ff5f312`, `src/features/admin-item-batches/check-reason-labels.ts`, `batch-detail.tsx`) |
| **Regression Test Ref** | `frontend/tests/unit/check-reason-labels.test.ts` |
| **CI Run Link** | Đã merge develop (2026-12-10), chờ re-test trên Staging; Verified trực tiếp trên Staging `BE@44bd3d3`/`FE@855b4e8` (2026-12-12): chi tiết lô hiển thị nhãn tiếng Việt, không còn mã thô, không lặp dòng — `testing/evidence/20261212-final-acceptance/DEF_029_batch_detail.png`, `testing/evidence/20261212-final-acceptance/DEF_029_batch_detail_expanded.png` |

**Description:** Trên môi trường kiểm thử, màn hình chi tiết lô câu hỏi (`batch-detail.tsx`) hiển thị trực tiếp các mã kỹ thuật tiếng Anh (`C1: DUPLICATE_NEAR_SUSPECT`, `C1: INDEPENDENT_ANSWER_CHECKED`) kèm UUID câu nghi trùng và lặp lại nhiều dòng giống hệt nhau thay vì Việt hóa và khử lặp.

**Steps to Reproduce:**
1. Đăng nhập tài khoản Quản trị viên.
2. Mở mục 'Lô câu hỏi' (`/admin/item-batches`) và vào trang chi tiết 1 lô câu hỏi đã qua bước kiểm tra tự động (C1/C3).
3. Nhấn 'Xem chi tiết' trên câu hỏi có kết quả kiểm tra và quan sát danh sách kết quả kiểm tra hiển thị bên dưới.

**Expected Result:** Kết quả kiểm tra hiển thị bằng tiếng Việt dễ hiểu, không lặp dòng (VD: 'Kiểm tra sau sinh AI: AI đã kiểm tra đáp án độc lập (đạt)', 'Nghi trùng nội dung với câu hỏi khác', 'Nghi trùng ngữ nghĩa với câu hỏi khác', 'AI nghi ngờ đáp án hoặc lời giải chưa khớp'), không hiển thị mã kỹ thuật tiếng Anh thô.

**Actual Result:** Hiển thị mã kỹ thuật tiếng Anh thô và bị lặp nhiều dòng giống nhau:
- `C1: DUPLICATE_NEAR_SUSPECT · câu nghi trùng a0728b96-9e09-458b-9ebc-a9bc691171bd`
- `C1: INDEPENDENT_ANSWER_CHECKED`
(lặp lại nhiều lần trên cùng một câu hỏi).

**Notes:** Phát hiện khi kiểm thử UI thủ công phân hệ Admin (F-28, UCADM14, S32). Lưu ý: nhánh local FE `fix/admin-batch-popups-and-check-labels` (`b14d918`) đã bổ sung `formatCheckResults()` nhưng chưa merge/deploy lên staging.

---

## 4. Quan sát mới trong đợt nghiệm thu 12/12/2026 (chưa mở defect, chờ nhóm quyết định)

Nguồn: đợt nghiệm thu trên Staging `BE@44bd3d3`/`FE@855b4e8`, bằng chứng tại `testing/evidence/20261212-final-acceptance/`. Đây là quan sát, **chưa** có GitHub Issue; nhóm quyết định có mở defect hay không.

| Mã | Mô tả quan sát | Mức đề xuất | Bằng chứng / ghi chú |
|---|---|---|---|
| OBS-01 | Trang duyệt của GV A hiển thị kết quả G5 `PASS` ("AI giải độc lập (G5) trùng khớp đáp án") dưới tiêu đề "Cảnh báo mềm", dễ gây hiểu nhầm đây là cảnh báo | Minor (UI) | `TCH_024_soft_near_duplicate_flag.png` |
| OBS-02 | Lô "Pilot Batch 1": job `GENERATE` đã `FAILED` sau 3 lần thử (`PROCESSING_FAILED`) nhưng lô vẫn ở trạng thái `GENERATING`, không chuyển `FAILED` | Major (BE) | `r07_r08_final_readonly.out.txt` (truy vấn chỉ đọc); không sửa DB |
| OBS-03 | Lô seed "Dữ liệu giả để dev/test" (34 câu `FINAL_APPROVED`) có phương án ghi lộ đáp án, ví dụ `Correct choice B (present_perfect)`; CAT vẫn có thể chọn các câu này | Major (dữ liệu) | `STU_027_step1_question_no_answer.png`; gỡ khỏi ngân hàng là thao tác ghi DB, chưa thực hiện |
| OBS-04 | STU_026: sau khi hết 60 s ân hạn (05:55:20Z), `/student/history` vẫn hiện "Đang làm dở" + nút "Tiếp tục" và Trang chủ hiện "Tiếp tục làm bài" cho tới khi phiên được chốt lười (`completed_at` 05:55:25Z); tải lại sau đó hiển thị đúng "Hết giờ (hủy)" | Minor (BE/FE) | `STU_026_step4_history.png`, `STU_026_step4_history_after_finalize.png` |
| OBS-05 | Trang `/teacher/reports` của TEACHER gọi `GET /api/proxy/exam-rounds` và nhận `403` (console), dù bộ lọc kỳ vẫn hoạt động qua `/reports/exam-rounds` | Minor (FE) | console trình duyệt, không ảnh hưởng chức năng |

> **Đồng bộ với GitHub Issues (12/12):** 8 issue defect `#21–#26`, `#28`, `#29` đã đổi nhãn `status:fixed` → `status:verified`, đã đóng, và mỗi issue có bình luận `### Resolution & Regression` mới kèm ảnh bằng chứng (ảnh trỏ tới `testing/evidence/` trong repo này). `export_defect_log.py --repo` giờ cho 8 issue `Verified`. DEF-001…003 vẫn không có issue tương ứng (ghi trước khi dùng GitHub Issues), nên bản `DEFECT_LOG.md` này vẫn **giữ cập nhật thủ công**, không ghi đè bằng kết quả export.
