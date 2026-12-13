# Kế hoạch tổng hợp & sửa lỗi kiểm thử Staging (UAT)

- **Ngày tạo:** 2026-11-29
- **Môi trường kiểm thử:** `https://staging.adaptiveplacementtest.id.vn` (nhánh `develop`)
- **Mục tiêu:** Gom toàn bộ lỗi phát hiện trong quá trình kiểm thử thực tế trên `staging`, xác minh nguyên nhân gốc trong mã nguồn, sau đó xử lý tập trung trong 1 đợt fix trước khi merge lên `main` (`production`).

---

## Bảng tổng hợp lỗi

| Mã lỗi | Phân loại | Mức độ | Vai trò / Màn hình | Mô tả lỗi thực tế | Ghi chú TC2.5 | Trạng thái |
|---|---|---|---|---|---|---|
| **BUG-01** | UI / Điều hướng | **High** | `ADMIN` → `/admin/students` (Tra cứu hồ sơ sinh viên) | Bấm nút **"Xem chi tiết hồ sơ (S14) →"** hoặc **"Chuyển đến trang hồ sơ năng lực độc lập & lịch sử làm bài →"** bị chuyển sang layout Teacher (`/teacher/students/[id]`, Top Navbar cũ, mất Sidebar Admin). Bấm **"← Quay lại tra cứu"** lại trỏ về `/teacher/students`, khiến Admin **không thể quay lại bố cục Admin cũ**. | Sửa đợt UI | ✅ Đã sửa (`fix/staging-uat-ui`) |
| **BUG-02** | UI / Typography | **Low** | `ADMIN` / `TEACHER` → Chi tiết hồ sơ sinh viên (`/teacher/students/[id]`) | Một số đoạn chữ trên trang chi tiết hồ sơ bị hiển thị font serif mặc định thay vì font sans-serif đồng bộ của hệ thống; đồng thời nút **"Xem chi tiết hồ sơ (S14) →"** đang lộ mã màn hình nội bộ `(S14)` ra giao diện người dùng. | Sửa đợt UI | ✅ Đã sửa (`fix/staging-uat-ui`) |
| **BUG-03** | UI / Alignment | **Medium** | `ADMIN` → `/admin/exam-rounds/[id]` (Chi tiết kỳ thi) | (1) Hai nút **"Sửa kỳ thi"** và **"Đóng kỳ"** ở góc trên phải chênh lệch chiều cao và lệch hàng dọc; (2) Thanh lọc mục **"Theo dõi thí sinh"** gồm ô tìm kiếm + nút **"Tìm"** + dropdown **"Tất cả trạng thái"** bị lệch chiều cao (nút "Tìm" thấp hơn ô input & select), không thẳng 1 hàng. | Sửa đợt UI | ✅ Đã sửa (`fix/staging-uat-ui`) |
| **BUG-04** | **Chức năng / Dữ liệu** | **Critical** | `ADMIN` → `/admin/item-bank` (Ngân hàng câu hỏi) | Không tải được danh sách câu hỏi, luôn báo lỗi **"Dữ liệu ngân hàng câu hỏi không đúng định dạng."** dù API `GET /api/v1/items` trả về dữ liệu hợp lệ `{ data, total }`. | **⚠️ GHI VÀO DS TEST CASE & DEFECT LOG (TC2.5)** | ✅ Đã sửa (`fix/staging-uat-ui`, `DEF-001`) |
| **BUG-05** | UI / UX | **Medium** | `ADMIN` → `/admin/item-batches` (Lô câu hỏi) | Ba nút hành động (**"Thống kê AI loại"**, **"Nhập Excel"**, **"Tạo lô AI"**) bị trải đều quá xa nhau theo chiều ngang (`justify-between` không gom nhóm), nhìn rời rạc/lạc lõng và thiếu icon/hiệu ứng nổi bật. | Sửa đợt UI | ✅ Đã sửa (`fix/staging-uat-ui`) |
| **BUG-06** | **Chức năng / UX** | **High** | `ADMIN` → Nhập Excel lô câu hỏi (`/admin/item-batches/import`) | Thiếu chức năng **xuất / tải file mẫu (`.xlsx`)** rõ ràng và file mẫu thiếu dòng ví dụ để Admin biết đúng cấu trúc cột khi import ngân hàng câu hỏi. | **⚠️ GHI VÀO DS TEST CASE & DEFECT LOG (TC2.5)** | ✅ Đã sửa (`fix/staging-uat-bugs` + `fix/staging-uat-ui`, `DEF-002`) |
| **BUG-07** | UI / Nghiệp vụ hiển thị | **Low** | `ADMIN` → Quản lý tài khoản (`/admin/accounts` — tab Giảng viên) | Tài khoản Admin đang đăng nhập (`Admin1`) vẫn xuất hiện trong danh sách Quản lý tài khoản của chính mình. Mong muốn ẩn chính tài khoản Admin đang đăng nhập (`id !== currentUser.id`), chỉ hiển thị các GV và Admin khác. | Không ghi vào TC2.5 | ✅ Đã sửa (`fix/staging-uat-bugs`) |
| **BUG-08** | UI / UX + Tính năng | **Medium** | `ADMIN` → Tạo lô câu hỏi bằng AI (`/admin/item-batches/generate`) | (1) Card form lệch trái và hẹp → cần **căn giữa, mở rộng to rõ hơn**; (2) Ô **"Chủ đề (không bắt buộc)"** thiếu chữ mờ ví dụ (placeholder); (3) **Kỹ năng** và **CEFR** hiện chỉ chọn đơn (dropdown) → nâng cấp cho **chọn nhiều** (multi-select). | Đã chốt Phương án A (không đổi schema DB) | ✅ Đã sửa (`fix/staging-uat-bugs` + `fix/staging-uat-ui`) |
| **BUG-09** | **Chức năng / Cấu hình AI** | **High** | `ADMIN` → Tạo lô câu hỏi bằng AI (`/admin/item-batches/generate`) | Bấm **"Tạo lô"** báo lỗi 503 **"Chưa cấu hình dịch vụ AI cho tạo câu hỏi"** dù đã cấu hình `GEMINI_API_KEY` & `GEMINI_MODEL` trong `.env`. | **⚠️ GHI VÀO DS TEST CASE & DEFECT LOG (TC2.5)** | ✅ Đã sửa (`fix/staging-uat-bugs`, `DEF-003`) |
| **BUG-10** | UI / UX | **Low** | `ADMIN` → Tạo kỳ thi mới (`/admin/exam-rounds/new`) | Nút **"← Quay lại danh sách kỳ thi"** đang đặt ở góc trên bên phải, không đồng bộ với các màn hình khác → chuyển sang đặt **bên trái** (trên tiêu đề). | Sửa đợt UI | ✅ Đã sửa (`fix/staging-uat-ui`) |
| **BUG-11** | UI / Table Alignment | **Low** | `ADMIN` → Quản lý tài khoản (`/admin/users/students` & tab Giảng viên) | Các cột trong bảng danh sách tài khoản (`Trạng thái`, `Đã đổi mật khẩu`, `Hành động`, `MSSV`/`Mã GV`) căn lề chưa cân đối (tiêu đề `Hành động` lệch mép phải, chữ `Chưa`/`Rồi` tụt trái dưới tiêu đề dài) → **căn giữa** cho nhìn cân đối, dễ chịu mắt hơn. | Sửa đợt UI | ✅ Đã sửa (`fix/staging-uat-ui`) |
| **BUG-12** | UI / Notification UX | **Medium** | Toàn bộ luồng `ADMIN` (Tổng quan, Import, Tài khoản, Kỳ thi, Lô câu hỏi...) | (1) Toast thông báo (`sonner`) toàn hệ thống đang hiển thị nền siêu tối (nâu đậm/xanh đen) ở giữa đỉnh màn hình che nội dung và khó đọc; (2) Cần rà soát toàn bộ luồng Admin để mọi thông báo (thành công, lỗi, cảnh báo) đều hiển thị đồng bộ dạng **cửa sổ popup/toast sáng, rõ, dễ nhìn**. | Sửa đợt UI | ✅ Đã sửa (`fix/staging-uat-ui`) |
| **BUG-13** | UI / Layout | **Low** | `ADMIN` / `TEACHER` → Tra cứu sinh viên (`/admin/students`, `/teacher/students`) | Hai card **"Tra cứu sinh viên"** và **Kết quả tìm kiếm** bị bó hẹp ở giữa màn hình, thừa quá nhiều khoảng trống 2 bên → mở rộng **ra hết chiều ngang panel**, sắp xếp ô tìm kiếm + nút **"Tìm"** cùng hàng và bố cục kết quả to, rõ, dễ xem hơn. | Sửa đợt UI | ✅ Đã sửa (`fix/staging-uat-ui`) |
| **BUG-14** | UI / UX | **Medium** | Toàn hệ thống (nút **"Đổi MK"** ở menu Admin / Teacher / Student) | Bấm **"Đổi MK"** trong menu bị chuyển hẳn sang trang độc lập `/change-password` (mất bố cục menu hiện tại) → đổi thành **Modal Popup Đổi mật khẩu** ngay trên trang hiện tại; đổi xong đóng modal và hiện **popup thông báo đổi mật khẩu thành công** *(vẫn giữ `/change-password` riêng cho luồng bắt buộc đổi MK lần đầu BR-05)*. | Sửa đợt UI | ✅ Đã sửa (`fix/staging-uat-ui`) |
| **BUG-15** | UI / Branding | **Medium** | Toàn hệ thống (Sidebar Admin, Navbar Teacher/Student, Login, Auth...) | Thay thế toàn bộ khối logo icon + chữ cũ (*"Adaptive Placement Test / Kiểm tra xếp lớp tiếng Anh thích ứng"*) bằng **duy nhất ảnh logo mới** từ `D:\TLCN\Gemini_Generated_Image_4egnh24egnh24egn.png` (đổi tên chuẩn `public/images/apt-logo.png`), **không để thêm chữ nào bên cạnh**. | Sửa đợt UI | ✅ Đã sửa (`fix/staging-uat-ui`) |
| **BUG-16** | UI / Sidebar Layout | **Medium** | `ADMIN` → Sidebar Menu bên trái | Sidebar hiện hơi hẹp (tên user bị cắt `...`, phần header chật sát mép trên), bố cục và typography chưa thật dịu/thuận mắt → **tăng chiều rộng Sidebar** (`w-72` / `280px`), tinh chỉnh padding, phân nhóm menu rõ ràng, typography & màu hover/active thanh thoát, dễ chịu hơn. | Sửa đợt UI | ✅ Đã sửa (`fix/staging-uat-ui`) |
| **BUG-17** | UI / UX Buttons | **Medium** | Toàn bộ màn hình `ADMIN` | Các nút bấm hiện thiết kế quá đơn giản/thô, thiếu phân cấp, thiếu icon và hiệu ứng tương tác → chuẩn hóa & nâng cấp **UI/UX nút bấm toàn màn hình Admin** (icon trực quan, phân cấp Primary/Secondary/Danger/Table Action, hover/active/loading mượt, đồng nhất chiều cao). | Sửa đợt UI | ✅ Đã sửa (`fix/staging-uat-ui`) |
| **BUG-18** | **Nghiệp vụ (BE + FE)** | **Medium** | `ADMIN` → Chi tiết kỳ thi (`/admin/exam-rounds/[roundId]`) | Khi kỳ thi đang ở trạng thái **`OPEN` (Đang mở)** hiện bị chặn không cho thêm/import bổ sung sinh viên → **mở cho phép bổ sung danh sách thí sinh ở cả `DRAFT`, `SCHEDULED` và `OPEN`** (chỉ chặn khi `CLOSED`). | Đã ghi `DECISIONS_LOG.md` | ✅ Đã sửa (`fix/staging-uat-bugs` + `fix/staging-uat-ui`) |

---

## Chi tiết kỹ thuật & Phương án sửa từng lỗi

### BUG-01 — Admin bị chuyển sang layout Teacher và không quay lại được khi xem chi tiết hồ sơ sinh viên
- **Nguyên nhân gốc (đã kiểm chứng trong mã nguồn FE):**
  - Component dùng chung `apt-workspace/frontend/frontend/src/features/reports/student-lookup.tsx` (dòng `146`, `179`) đang **hardcode** đường dẫn `/teacher/students/...` thay vì phân biệt ngữ cảnh route hiện tại (`/admin/students` vs `/teacher/students`).
  - Component `apt-workspace/frontend/frontend/src/features/reports/student-profile-view.tsx` (dòng `80`, `97`, `133`) đang **hardcode** link quay lại `href="/teacher/students"`.
  - App Router hiện mới có route `/teacher/students/[id]`, chưa có route tương ứng nằm trong nhóm `(admin)` (`/admin/students/[id]`) để giữ nguyên Admin Sidebar layout.
- **Phương án sửa dự kiến:**
  1. Bổ sung route `src/app/(admin)/admin/students/[id]/page.tsx` tái sử dụng `StudentProfileView` với `basePath="/admin/students"` (giữ nguyên Admin Sidebar).
  2. Truyền prop `basePath` (hoặc tự nhận diện qua `usePathname()` bắt đầu bằng `/admin`) vào `StudentLookup` và `StudentProfileView`:
     - Khi ở `/admin/*` → xem chi tiết mở `/admin/students/[id]`, bấm **"← Quay lại tra cứu"** quay về `/admin/students`.
     - Khi ở `/teacher/*` → xem chi tiết mở `/teacher/students/[id]`, bấm **"← Quay lại tra cứu"** quay về `/teacher/students`.
  3. Kiểm tra lại toàn bộ các nút/link khác trong `(admin)` có bị hardcode `/teacher/*` tương tự không (ví dụ: Ngân hàng câu hỏi, Báo cáo thống kê).

### BUG-02 — Lỗi font chữ & lộ mã màn hình `(S14)` ở màn hình hồ sơ sinh viên
- **Vị trí:**
  - `apt-workspace/frontend/frontend/src/features/reports/student-lookup.tsx` (dòng `149` — nhãn nút chứa `(S14)`).
  - Layout `(teacher)` (`src/app/(teacher)/teacher/layout.tsx`) & `student-profile-view.tsx` — kiểm tra class font (`font-sans`) bị thiếu/ghi đè khiến rớt về serif.
- **Phương án sửa dự kiến:**
  1. Đổi nhãn nút thành **"Xem chi tiết hồ sơ →"** (bỏ `(S14)`).
  2. Đồng bộ `font-sans` và layout chung của `(teacher)` / `student-profile-view.tsx` với design system của `(admin)`.

### BUG-03 — Lệch chiều cao và không thẳng hàng ở trang Chi tiết kỳ thi (`/admin/exam-rounds/[id]`)
- **Vị trí (đã xác minh):** `apt-workspace/frontend/frontend/src/features/admin-exam-rounds/exam-round-detail-view.tsx` (quanh dòng `110–195`).
- **Biểu hiện:**
  1. Cụm nút góc trên phải **"Sửa kỳ thi"** và **"Đóng kỳ"** có kích thước/padding khác nhau (`Link` vs `Button` hoặc khác `size`/`h-*`) và thiếu `items-center` nên bị lệch hàng.
  2. Cụm lọc trong **"Theo dõi thí sinh"** (`input` tìm kiếm + nút **"Tìm"** + `select` **"Tất cả trạng thái"**) có chiều cao khác nhau (`h-9`/`h-10` không đồng nhất) nên nút "Tìm" bị nhỏ và lệch so với input & dropdown.
- **Phương án sửa dự kiến:**
  1. Chuẩn hóa cùng chiều cao cố định (ví dụ `h-10` hoặc `h-9`) và `inline-flex items-center` cho cả **"Sửa kỳ thi"** và **"Đóng kỳ"** trong flex container `flex items-center gap-2`.
  2. Chuẩn hóa cùng chiều cao (`h-10`) và `items-center` cho cả `input`, nút **"Tìm"** và `select` **"Tất cả trạng thái"** để thẳng 1 hàng tuyệt đối không chênh lệch.

### BUG-04 — Không tải được Ngân hàng câu hỏi (`/admin/item-bank`)
- **Nguyên nhân gốc (đã kiểm chứng trong mã nguồn FE):**
  - Tại `apt-workspace/frontend/frontend/src/features/admin-item-batches/admin-item-bank.tsx`:
    - API `GET /api/v1/items` trả về object `{ data: BankItem[], total: number }` (dòng `26` đã xử lý đúng `Array.isArray(q.data) ? q.data : (q.data?.data ?? [])`).
    - Tuy nhiên, dòng **`97`** lại quên cập nhật điều kiện guard, vẫn kiểm tra `!Array.isArray(q.data)` → luôn đúng với object `{ data, total }` nên chặn hiển thị bảng và báo *"Dữ liệu ngân hàng câu hỏi không đúng định dạng."*
- **Phương án sửa dự kiến:**
  1. Sửa điều kiện guard dòng `97` thành `!Array.isArray(q.data) && !Array.isArray(q.data?.data)`.
  2. Kiểm tra thêm giới hạn phân trang (`limit`/`page`) của `GET /api/v1/items` để hiển thị/phân trang đầy đủ khi ngân hàng có > 500 câu (hiện staging có 597 câu).
  3. Bổ sung unit test cho `AdminItemBank` với payload `{ data: [...], total: N }` để không tái diễn.

### BUG-05 — Cụm nút hành động trang Lô câu hỏi bị dàn xa nhau, thiếu điểm nhấn UX (`/admin/item-batches`)
- **Vị trí (đã xác minh):** `apt-workspace/frontend/frontend/src/features/admin-item-batches/batch-list.tsx` (quanh dòng `25–45`).
- **Nguyên nhân:** Tiêu đề `"Lô câu hỏi"` và 3 nút hành động đặt trực tiếp trong cùng 1 flex container `justify-between` mà không gom 3 nút vào một `div` nhóm riêng bên phải.
- **Phương án sửa dự kiến:**
  1. Gom 3 nút (`Thống kê AI loại`, `Nhập Excel`, `Tạo lô AI`) vào 1 nhóm sát nhau ở góc phải (`flex items-center gap-2.5`).
  2. Thêm icon (`lucide-react`) + phân cấp thị giác + hiệu ứng hover/transition mượt:
     - **Thống kê AI loại:** nút outline/secondary kèm icon `BarChart3`, hover đổi nền nhẹ.
     - **Nhập Excel:** nút outline kèm icon `FileSpreadsheet`, hover nổi viền xanh.
     - **Tạo lô AI:** nút primary nổi bật kèm icon `Sparkles`, có shadow nhẹ + hiệu ứng `hover:shadow-md hover:-translate-y-0.5 transition-all`.

### BUG-06 — Thiếu chức năng tải file mẫu (`.xlsx`) để import ngân hàng câu hỏi
- **Hiện trạng (đã kiểm chứng ở cả BE & FE):**
  - Backend `src/modules/item-generation/` (`parse-question-spreadsheet.use-case.ts`) đã có bộ parse file `.xlsx`, nhưng **chưa có endpoint** trả về file Excel mẫu (tương tự cơ chế tải file mẫu ở `user-import`).
  - Frontend `src/features/admin-item-batches/` chưa có nút **"Tải file mẫu (.xlsx)"** tại màn hình Nhập Excel câu hỏi.
- **Phương án sửa dự kiến:**
  1. **Backend:** Thêm endpoint (ví dụ `GET /api/v1/admin/item-batches/import-template`, role `ADMIN`) dùng `exceljs` sinh file `.xlsx` đúng danh sách cột mà `parse-question-spreadsheet.use-case.ts` yêu cầu, kèm 1–2 dòng ví dụ minh họa (1 câu Vocabulary, 1 câu Grammar) và ghi chú giá trị hợp lệ (`skill`, `cefr_target`, `correct_answer`, `irt_b`).
  2. **Frontend:** Thêm nút **"Tải file mẫu (.xlsx)"** (kèm icon `Download`) ngay cạnh khu vực chọn file trên màn hình Nhập Excel câu hỏi.
  3. Bổ sung unit test đảm bảo file mẫu xuất ra được `parse-question-spreadsheet.use-case.ts` đọc pass 100% không lỗi.

### BUG-07 — Ẩn chính tài khoản Admin đang đăng nhập khỏi danh sách Quản lý tài khoản (không ghi TC2.5)
- **Vị trí:**
  - Backend: `apt-workspace/backend/src/modules/user-admin/application/use-cases/list-accounts.use-case.ts` (và controller/repository truyền `excludeUserId = currentUser.id` để phân trang `total` khớp 100%).
  - Frontend: `apt-workspace/frontend/frontend/src/features/admin-accounts/` (cập nhật lại unit test `accounts-view.test.tsx` nếu có mock danh sách chứa self).
- **Phương án sửa dự kiến:**
  1. Truyền `excludeUserId: req.user.id` vào query `listAccounts` ở Backend (`where: { id: { not: excludeUserId } }`) để `Admin1` không thấy chính mình trong danh sách và `total` / phân trang chính xác (vẫn thấy `Admin2`, `Teacher` khác).
  2. Cập nhật unit test tương ứng cho `list-accounts.use-case.spec.ts`.

### BUG-08 — Nâng cấp UI/UX & Multi-select trang Tạo lô câu hỏi bằng AI (`/admin/item-batches/generate`)
- **Vị trí (đã xác minh):**
  - Frontend: `apt-workspace/frontend/frontend/src/features/admin-item-batches/generate-batch.tsx`.
  - Backend (cho phần multi-select): `apt-workspace/backend/src/modules/item-generation/` (`create-ai-batch` / worker sinh câu hỏi).
- **Yêu cầu chỉnh sửa:**
  1. **Bố cục căn giữa & mở rộng:** Căn giữa card (`mx-auto`), tăng độ rộng (`max-w-2xl` hoặc `max-w-3xl`), padding thoáng (`p-6 sm:p-8`), typography & nút **"Tạo lô"** to rõ hơn.
  2. **Placeholder cho ô Chủ đề:** Thêm chữ mờ ví dụ rõ ràng (vd. `Ví dụ: Mệnh đề quan hệ, Du lịch, Công nghệ...`).
  3. **Cho chọn nhiều Kỹ năng & Mức CEFR:** Thay dropdown đơn bằng cụm chip/checkbox multi-select (chọn 1 hoặc nhiều Kỹ năng: `Ngữ pháp`, `Từ vựng`; chọn 1 hoặc nhiều mức CEFR: `A1`, `A2`, `B1`, `B2`, `C1+`).
- **Điểm cần chốt trước khi code phần multi-select (do `ItemBatch.skill` và `ItemBatch.cefrTarget` hiện là cột đơn nullable trong `schema.prisma`):**
  - **Phương án A (Không đổi schema DB — khuyến nghị):** Cho phép `ItemBatch` mang `skill = null` / `cefrTarget = null` khi chọn >1 giá trị (giống lô `IMPORTED`), truyền danh sách `skills[]` & `cefrTargets[]` vào job sinh AI để chia đều số câu cho các tổ hợp và gắn đúng `skill`/`cefrTarget` trên từng `Item`.
  - **Phương án B (Tách lô tự động):** FE/BE tự tạo nhiều lô con (1 lô cho mỗi cặp `(skill, cefrTarget)` được chọn) rồi nhóm theo `importGroupId`.

### BUG-09 — Lỗi "Chưa cấu hình dịch vụ AI cho tạo câu hỏi" khi bấm Tạo lô AI (`/admin/item-batches/generate`)
- **Nguyên nhân gốc (đã kiểm chứng tại `backend/src/modules/item-generation/application/create-ai-batch.use-case.ts:48-59`):**
  - `CreateAiBatchUseCase` kiểm tra bắt buộc 3 biến `LITELLM_BASE_URL`, `LITELLM_MODEL` và `LITELLM_API_KEY` (hoặc `GEMINI_API_KEY`), nhưng `backend/.env.example`, `deploy/.env.example` và `deploy/docker-compose.yml` mới chỉ khai báo `GEMINI_API_KEY` & `GEMINI_MODEL`, chưa truyền `LITELLM_BASE_URL` / `LITELLM_MODEL` (endpoint OpenAI-compatible của Gemini: `https://generativelanguage.googleapis.com/v1beta/openai`).
- **Phương án sửa dự kiến:**
  1. Bổ sung `LITELLM_BASE_URL`, `LITELLM_MODEL`, `LITELLM_API_KEY` (và `LITELLM_EMBEDDING_MODEL` nếu dùng C1 semantic check) vào `deploy/docker-compose.yml`, `deploy/.env.example`, `backend/.env.example` và `/opt/apt/{staging,production}/.env`.
  2. Kiểm chứng end-to-end tạo lô AI thật trên `staging` với Gemini API key hợp lệ (lưu ý kiểm tra định dạng key AI Studio `AIza...` vs Vertex Express `AQ...`).

### BUG-10 — Chuyển nút "← Quay lại danh sách kỳ thi" sang bên trái (`/admin/exam-rounds/new`)
- **Vị trí:** `apt-workspace/frontend/frontend/src/features/admin-exam-rounds/create-exam-round-view.tsx` (kiểm tra thêm `edit-exam-round-view.tsx` cho đồng bộ).
- **Phương án sửa dự kiến:** Đưa nút **"← Quay lại danh sách kỳ thi"** sang **bên trái** ngay phía trên tiêu đề `"Tạo kỳ thi khảo thí mới"` để đồng bộ với trang chi tiết kỳ thi và chuẩn UX chung.

### BUG-11 — Căn giữa các cột bảng Quản lý tài khoản (`/admin/users/students` & tab Giảng viên)
- **Vị trí:** `apt-workspace/frontend/frontend/src/features/admin-accounts/` (`accounts-view.tsx` / component bảng tài khoản).
- **Phương án sửa dự kiến:** Căn giữa (`text-center` / `justify-center`) các cột phù hợp (`MSSV`/`Mã GV`, `Trạng thái`, `Đã đổi mật khẩu`, `Hành động`) đồng bộ cả `<th>` và `<td>` trên cả 2 tab **Sinh viên** và **Giảng viên** để bảng nhìn cân đối, dễ đọc.

### BUG-12 — Chuẩn hóa toàn bộ thông báo luồng Admin sang popup/toast sáng đẹp, dễ nhìn
- **Vị trí:** Component `<Toaster />` (`sonner`, nằm trong `src/app/layout.tsx` hoặc `src/components/providers.tsx`) và toàn bộ các feature Admin (`admin-dashboard`, `admin-item-batches`, `admin-exam-rounds`, `admin-accounts`, `admin-import`, `reports`).
- **Phương án sửa dự kiến:**
  1. Đổi `<Toaster />` toàn hệ thống sang `theme="light"`, `position="top-right"`, `richColors`, `closeButton` với style popup sáng sủa (nền sáng có viền màu + icon rõ + bóng đổ mềm, không che tiêu đề giữa trang như bản tối hiện tại).
  2. Rà soát toàn bộ các thao tác trong luồng Admin (làm mới số liệu, tạo/sửa/đóng kỳ thi, tạo/import lô câu hỏi, thêm/sửa/khóa/nâng quyền/import tài khoản...) đảm bảo mọi thông báo thành công/lỗi đều gọi popup/toast đồng nhất (và các hộp báo lỗi inline cũng có màu nền/viền nổi bật).

### BUG-13 — Mở rộng toàn chiều ngang panel và cải thiện bố cục màn hình Tra cứu sinh viên (`/admin/students`, `/teacher/students`)
- **Vị trí:** `apt-workspace/frontend/frontend/src/features/reports/student-lookup.tsx`.
- **Phương án sửa dự kiến:**
  1. Bỏ giới hạn độ rộng hẹp (`max-w-md`/`max-w-lg`), mở rộng 2 card ra hết chiều ngang panel nội dung (`w-full` / `max-w-5xl`).
  2. Đặt ô nhập MSSV và nút **"Tìm"** trên cùng 1 hàng ngang cân đối (`flex gap-3 items-center`).
  3. Mở rộng card kết quả sinh viên to rõ, sắp xếp thông tin thoáng, kết hợp đồng bộ với `BUG-01` & `BUG-02` (bỏ chữ `(S14)` và giữ nguyên layout Admin khi bấm xem chi tiết).

### BUG-14 — Đổi mật khẩu từ menu mở bằng Modal Popup ngay trong bố cục hiện tại
- **Vị trí:** Sidebar/Navbar của `(admin)`, `(teacher)`, `(student)` và form đổi mật khẩu (`src/features/auth/`).
- **Phương án sửa dự kiến:**
  1. Tách form đổi mật khẩu thành component dùng chung (`ChangePasswordDialog` / Modal) để khi bấm **"Đổi MK"** trong menu sẽ mở popup đè lên giao diện hiện tại mà không rời trang hay mất sidebar/menu.
  2. Khi đổi mật khẩu thành công → tự đóng modal, reset form và hiện toast/popup **"Đổi mật khẩu thành công."** sáng rõ (đồng bộ `BUG-12`).
  3. Giữ nguyên route `/change-password` độc lập cho trường hợp đăng nhập lần đầu bằng mật khẩu tạm bắt buộc đổi mật khẩu (`mustChangePassword = true`, BR-05).

### BUG-15 — Thay thế logo mới toàn hệ thống (chỉ hiển thị ảnh logo, không kèm text)
- **Ảnh nguồn (đã xác minh tồn tại):** `D:\TLCN\Gemini_Generated_Image_4egnh24egnh24egn.png` → sao chép & đổi tên chuẩn thành `apt-workspace/frontend/frontend/public/images/apt-logo.png`.
- **Phạm vi quét & thay thế toàn hệ thống:**
  - `src/features/auth/auth-logo.tsx` (dùng ở Login, Quên mật khẩu, Đặt lại mật khẩu, Đổi mật khẩu).
  - Sidebar `(admin)` (`src/components/layout/` hoặc `src/app/(admin)/layout.tsx`), Navbar `(teacher)`, Navbar `(student)` và mọi chỗ đang render `appName` + `tagline` làm logo.
- **Phương án sửa dự kiến:**
  1. Tạo 1 component dùng chung `<BrandLogo />` hiển thị duy nhất ảnh `/images/apt-logo.png` (`object-contain`, tự co gọn theo kích thước Sidebar/Navbar/Auth, `alt="Adaptive Placement Test System"`, không render thêm chữ bên cạnh).
  2. Quét toàn bộ repo Frontend để thay tất cả vị trí logo cũ sang `<BrandLogo />`, đảm bảo hiển thị sắc nét và không bị cắt mép.

### BUG-16 — Mở rộng chiều rộng & nâng cấp thẩm mỹ Sidebar Menu Admin
- **Vị trí:** Component Sidebar trong layout `(admin)` (`src/app/(admin)/layout.tsx` / `src/components/layout/`).
- **Phương án sửa dự kiến:**
  1. Tăng chiều rộng Sidebar lên thoáng hơn (`w-72` / `280px` trên desktop) để tên người dùng và mục menu rộng rãi, không bị cắt chữ.
  2. Khu vực đầu Sidebar căn giữa ảnh logo mới (`apt-logo.png`, kết hợp `BUG-15`) với padding thoáng, không sát mép trên.
  3. Tinh chỉnh typography (font weight vừa phải, tracking/line-height dịu mắt), phân nhóm rõ 2 cụm (*"Quản trị hệ thống"* & *"Báo cáo & Tra cứu"*), trạng thái hover/active mềm mại hơn.
  4. Làm gọn khu vực User ở chân Sidebar (card nền nhẹ + 2 nút **"Đổi MK"** & **"Thoát"** cân đối, kết hợp modal đổi MK của `BUG-14`).

### BUG-17 — Nâng cấp UI/UX hệ thống nút bấm trên toàn bộ màn hình Admin
- **Phạm vi:** Toàn bộ các feature Admin (`admin-dashboard`, `admin-item-batches`, `admin-exam-rounds`, `admin-accounts`, `admin-import`, `reports`).
- **Phương án sửa dự kiến:**
  1. Chuẩn hóa theo 4 cấp độ nút rõ ràng dùng chung (`src/components/ui/button.tsx` hoặc variant đồng nhất):
     - **Primary** (*Tạo lô AI, Tạo kỳ thi, Thêm sinh viên/GV, Lưu...*): nền xanh chủ đạo, shadow nhẹ, icon `lucide-react`, `hover:brightness-105 hover:shadow-md active:scale-[0.98] transition-all`.
     - **Secondary / Outline** (*Nhập Excel, Import, Export, Sửa kỳ thi, Làm mới...*): nền trắng, viền mềm `border-slate-200`, icon đi kèm, `hover:bg-slate-50 hover:border-slate-300`.
     - **Danger / Destructive** (*Đóng kỳ, Khóa tài khoản, Xóa cả bảng...*): tông đỏ dịu rõ ngữ nghĩa, hover chuyển đỏ đậm/nền đỏ nhạt.
     - **Table Row Actions** (*Sửa, Khóa, Gửi lại mật khẩu tạm, Nâng lên Admin...*): chuyển từ chữ trơn sang nút pill/ghost nhỏ có nền hover nhẹ + icon/tooltip rõ ràng.
  2. Đồng nhất chiều cao (`h-10` cho toolbar/form, `h-8` cho nút trong bảng), thêm `cursor-pointer` và trạng thái loading spinner khi đang gọi API.

### BUG-18 — Cho phép bổ sung/import sinh viên khi kỳ thi đang `OPEN` (chỉ chặn khi `CLOSED`)
- **Vị trí (đã xác minh):**
  - Backend: `apt-workspace/backend/src/modules/exam-round/application/use-cases/roster-grid.use-case.ts` (dòng `35–39` và `241–245`) — hiện chỉ cho `DRAFT` và `SCHEDULED`.
  - Frontend: `apt-workspace/frontend/frontend/src/features/admin-exam-rounds/exam-round-detail-view.tsx` (dòng `129`) — hiện chỉ hiện nút **"Nhập danh sách thi"** khi `DRAFT` hoặc `SCHEDULED`.
- **Phương án sửa dự kiến:**
  1. **Backend:** Đổi điều kiện kiểm tra sang chặn duy nhất `status === ExamRoundStatus.CLOSED` (cho phép thêm bổ sung sinh viên ở `DRAFT`, `SCHEDULED`, `OPEN`; vẫn giữ nguyên idempotency, không trùng lặp và không ảnh hưởng thí sinh đã/đang thi). Cập nhật thông báo lỗi thành *"Không thể nhập danh sách khi kỳ thi đã đóng."* và cập nhật unit test liên quan.
  2. **Frontend:** Hiện nút **"Nhập danh sách thi"** khi `round.effectiveStatus !== "CLOSED"`.
  3. **Đồng bộ tài liệu khi chốt/sửa:** Ghi nhận thay đổi nghiệp vụ này vào `DECISIONS_LOG.md` và `SRS_TLCN_v3.0.md` (F-23).

---

## Danh sách lỗi chức năng cần đưa vào DS Test Case & Defect Log (TC2.5)
> Mục này tách riêng các lỗi chức năng / không tải được dữ liệu phát hiện khi test thực tế trên `staging` để bạn tạo GitHub Issue trên `AdaptivePlacementTestSystem/0.docs`, ghi `DEFECT_LOG.md` và bổ sung/đánh dấu Test Case hồi quy (TC2.5).

- [x] **BUG-04** → Đã biên soạn **`ADM_029`** (`Fail`, 2026-11-29) trong `docs-repo/testing/cases/admin.yaml` — `/admin/item-bank` không load được danh sách câu hỏi (`admin-item-bank.tsx:97` check `!Array.isArray(q.data)` dù BE trả `{ data, total }`).
- [x] **BUG-06** → Đã biên soạn **`ADM_030`** (`Fail`, 2026-11-29) trong `docs-repo/testing/cases/admin.yaml` — Thiếu chức năng xuất/tải file mẫu `.xlsx` ở màn hình Import ngân hàng câu hỏi (`item-generation` chưa có endpoint template + FE chưa có nút tải mẫu).
- [x] **BUG-09** → Đã biên soạn **`ADM_031`** (`Fail`, 2026-11-29) trong `docs-repo/testing/cases/admin.yaml` — Bấm "Tạo lô" AI báo 503 *"Chưa cấu hình dịch vụ AI cho tạo câu hỏi"* do `create-ai-batch.use-case.ts` đòi `LITELLM_BASE_URL` & `LITELLM_MODEL` chưa được khai báo/truyền vào `docker-compose.yml` và `.env`.

---

## Kế hoạch triển khai (sau khi bạn test xong toàn bộ staging)
1. Gom đủ danh sách `BUG-01..BUG-N` vào file này.
2. Phân nhóm theo repo (`frontend` / `backend`) và mức độ ưu tiên (`Critical` → `High` → `Medium` → `Low`).
3. Tạo 1 nhánh fix tập trung (`fix/staging-uat-bugs`), sửa từng lỗi kèm unit test hồi quy, đẩy PR vào `develop` → test lại trên `staging` → merge `main` lên `production`.
