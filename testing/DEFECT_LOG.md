# Danh sách Defect & Báo cáo lỗi chi tiết (Rubric TC2.5 — Bảng 6.2)

- **Nguồn Bug Tracker:** GitHub Issues `AdaptivePlacementTestSystem/0.docs` (label `type:defect`)
- **Thời điểm tổng hợp:** 2026-11-30 00:14

## 1. Tổng hợp trạng thái Defect

| Tổng số Defect | Open | In Progress | Fixed (chờ verify) | Verified (đã đóng) | Blocker / Critical còn mở |
|---:|---:|---:|---:|---:|---:|
| **4** | 0 | 0 | 4 | 0 | **0** |

## 2. Bảng theo dõi Defect (Bug Tracker Summary)

| Defect ID | Issue | TestCase ID | Module | Summary | Severity | Priority | Reporter | Assigned To | Status | Fix PR / Commit | Regression Test Ref | Verified By & Date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DEF-001 | [#1](https://github.com/AdaptivePlacementTestSystem/0.docs/issues) | ADM_025 | FE | Không tải được danh sách câu hỏi tại /admin/item-bank dù dữ liệu ngân hàng có sẵn 591 câu Đã vào ngân hàng. | Critical | High | Phuong | Phuong | Fixed | `frontend` nhánh `fix/staging-uat-ui` (`src/features/admin-item-batches/admin-item-bank.tsx`) | `frontend/tests/unit/admin-item-bank.test.tsx :: hiển thị dữ liệu và lọc tìm kiếm` (mock `{ data: [...], total: 1 }`) | Phương — 2026-11-29 (unit test pass 321/321, chờ re-test trên staging sau merge) |
| DEF-002 | [#2](https://github.com/AdaptivePlacementTestSystem/0.docs/issues) | ADM_026 | BE | Màn hình Nhập Excel lô câu hỏi thiếu nút tải file mẫu rõ ràng và file mẫu xuất ra chỉ có dòng tiêu đề, không có dòng ví dụ hướng dẫn giá trị hợp lệ. | Major | High | Phuong | Phuong | Fixed | `backend` nhánh `fix/staging-uat-bugs` (`parse-question-spreadsheet.use-case.ts`) + `frontend` nhánh `fix/staging-uat-ui` (`import-batch.tsx`) | `backend/src/modules/item-generation/application/question-import.spec.ts :: tạo mẫu Excel đúng tiêu đề và chứa 2 dòng ví dụ hợp lệ` | Phương — 2026-11-29 (unit test BE 476/476 & FE 321/321 pass, chờ re-test trên staging) |
| DEF-003 | [#3](https://github.com/AdaptivePlacementTestSystem/0.docs/issues) | ADM_027 | BE | Không tạo được lô câu hỏi bằng AI dù môi trường đã cấu hình `GEMINI_API_KEY` và `GEMINI_MODEL`. | Critical | High | Phuong | Phuong | Fixed | `backend` nhánh `fix/admin-staging-uat-bugs` (`openai-compatible-url.ts`, `deploy/docker-compose.yml`) + cập nhật `GEMINI_MODEL=gemini-3.8-flash` trên staging | `backend/src/modules/item-generation/application/create-ai-batch.use-case.spec.ts :: falls back to Gemini OpenAI-compatible gateway when only GEMINI_API_KEY is configured (BUG-09)` | Phương — 2026-11-30 (đã đổi model `gemini-3.8-flash` và khởi động lại backend staging) |
| DEF-004 | [#4](https://github.com/AdaptivePlacementTestSystem/0.docs/issues) | ADM_028 | FE | Màn hình Ngân hàng câu hỏi chỉ hiển thị 10 câu hỏi mặc định của trang 1 và thiếu phân trang cũng như lọc phía máy chủ. | Major | High | Phuong | Phuong | Fixed | `frontend` nhánh `fix/admin-uat-round2` (`src/features/admin-item-batches/admin-item-bank.tsx`) | `frontend/tests/unit/admin-item-bank.test.tsx :: hiển thị dữ liệu và lọc tìm kiếm` | Phương — 2026-11-30 (unit test FE 321/321 pass, chờ re-test trên staging sau merge) |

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
| **Status** | **Fixed** |
| **Fix PR / Commit** | `frontend` nhánh `fix/staging-uat-ui` (`src/features/admin-item-batches/admin-item-bank.tsx`) |
| **Regression Test Ref** | `frontend/tests/unit/admin-item-bank.test.tsx :: hiển thị dữ liệu và lọc tìm kiếm` (mock `{ data: [...], total: 1 }`) |
| **CI Run Link** | Chờ push PR vào `develop` |

**Description:** Khi Admin mở màn hình Ngân hàng câu hỏi, hệ thống trả về dữ liệu dạng `{ data: BankItem[], total: number }` nhưng component `AdminItemBank` (dòng 97) vẫn kiểm tra `!Array.isArray(q.data)` nên luôn rơi vào nhánh báo lỗi định dạng và chặn hiển thị bảng.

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
| **Status** | **Fixed** |
| **Fix PR / Commit** | `backend` nhánh `fix/staging-uat-bugs` (`parse-question-spreadsheet.use-case.ts`) + `frontend` nhánh `fix/staging-uat-ui` (`import-batch.tsx`) |
| **Regression Test Ref** | `backend/src/modules/item-generation/application/question-import.spec.ts :: tạo mẫu Excel đúng tiêu đề và chứa 2 dòng ví dụ hợp lệ` |
| **CI Run Link** | Chờ push PR vào `develop` |

**Description:** Khi Admin vào màn hình Nhập lô câu hỏi từ Excel, nút tải mẫu chỉ là chữ gạch chân nhỏ khó nhận biết và tệp mẫu xuất từ `ParseQuestionSpreadsheetUseCase.template()` chỉ có 1 dòng tiêu đề trống, thiếu 1–2 dòng ví dụ minh họa định dạng `Skill`, `CEFR`, `Topic`, `Answer`, `IRT`.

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
| **Status** | **Fixed** |
| **Fix PR / Commit** | `backend` nhánh `fix/admin-staging-uat-bugs` (`openai-compatible-url.ts`, `deploy/docker-compose.yml`) + cập nhật `GEMINI_MODEL=gemini-3.8-flash` trên staging |
| **Regression Test Ref** | `backend/src/modules/item-generation/application/create-ai-batch.use-case.spec.ts :: falls back to Gemini OpenAI-compatible gateway when only GEMINI_API_KEY is configured (BUG-09)` |
| **CI Run Link** | Chờ merge PR vào `develop` |

**Description:** `CreateAiBatchUseCase` và `ProcessAiBatchUseCase` yêu cầu cứng hai biến `LITELLM_BASE_URL` và `LITELLM_MODEL` mà không tự động fallback sang endpoint OpenAI-compatible của Gemini (`https://generativelanguage.googleapis.com/v1beta/openai`) + `GEMINI_MODEL` khi hệ thống đã cấu hình `GEMINI_API_KEY`; đồng thời `deploy/docker-compose.yml` cũng chưa truyền các biến `LITELLM_*`.

**Steps to Reproduce:**
1. Đăng nhập tài khoản ADMIN trên staging.
2. Mở mục 'Lô câu hỏi' → bấm nút 'Tạo lô AI'.
3. Nhập Tên lô = 'TEST', chọn Kỹ năng = 'Ngữ pháp', CEFR = 'A2', Số câu = 5.
4. Bấm nút 'Tạo lô'.

**Expected Result:** Hệ thống tạo lô thành công, chuyển trạng thái 'Đang sinh câu hỏi' và điều hướng sang trang chi tiết lô.

**Actual Result:** Giao diện báo lỗi màu đỏ 'Chưa cấu hình dịch vụ AI cho tạo câu hỏi' (Backend trả về 503 Service Unavailable).

**Notes:** Phát hiện khi kiểm thử UAT trên môi trường staging (nhánh develop).

---

### DEF-004 — [BUG-19] Ngân hàng câu hỏi (/admin/item-bank) chỉ hiển thị 10 câu đầu tiên và thiếu phân trang cho toàn bộ 591 câu

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | ADM_028 |
| **Name** | [BUG-19] Ngân hàng câu hỏi (/admin/item-bank) chỉ hiển thị 10 câu đầu tiên và thiếu phân trang cho toàn bộ 591 câu |
| **Reporter** | Phuong |
| **Submit Date** | 2026-11-30 |
| **Summary** | Màn hình Ngân hàng câu hỏi chỉ hiển thị 10 câu hỏi mặc định của trang 1 và thiếu phân trang cũng như lọc phía máy chủ. |
| **URL** | https://staging.adaptiveplacementtest.id.vn/admin/item-bank |
| **Screenshot** | Ảnh chụp UAT staging ngày 2026-11-30 (BUG-19) |
| **Platform** | Web (Next.js App Router + NestJS API) |
| **Operating System** | Windows 11 |
| **Browser** | Google Chrome |
| **Severity** | Major |
| **Assigned to** | Phuong |
| **Priority** | High |
| **Status** | **Fixed** |
| **Fix PR / Commit** | `frontend` nhánh `fix/admin-uat-round2` (`src/features/admin-item-batches/admin-item-bank.tsx`) |
| **Regression Test Ref** | `frontend/tests/unit/admin-item-bank.test.tsx :: hiển thị dữ liệu và lọc tìm kiếm` |
| **CI Run Link** | Chờ push PR vào `develop` |

**Description:** Component `AdminItemBank` gọi danh sách câu hỏi không truyền tham số `page`, `limit`, `skill`, `cefr`, `q` nên máy chủ trả mặc định 10 câu đầu tiên; giao diện cũng không hiển thị tổng số câu hỏi và thanh phân trang.

**Steps to Reproduce:**
1. Đăng nhập tài khoản Quản trị viên trên staging.
2. Mở mục 'Ngân hàng câu hỏi' trên thanh điều hướng bên trái.
3. Kiểm tra số lượng câu hỏi hiển thị và tìm nút chuyển trang.

**Expected Result:** Hiển thị tổng số 591 câu hỏi, mỗi trang 20 câu kèm thanh phân trang (Trước / Trang X / Y / Sau) và bấm vào bất kỳ dòng nào mở hộp thoại chi tiết ở giữa màn hình.

**Actual Result:** Chỉ hiển thị 10 câu đầu tiên, không có thanh phân trang và không xem được các câu hỏi còn lại.

**Notes:** Phát hiện khi kiểm thử UAT đợt 2 trên môi trường staging.

---
