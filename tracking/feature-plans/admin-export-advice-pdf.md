# Feature Plan — Chuẩn hóa đặt tên file xuất/mẫu, Gửi tư vấn học thuật & Xuất PDF Hồ sơ năng lực

- **Slug:** `admin-export-advice-pdf`
- **Ngày tạo:** 2026-12-25
- **Phạm vi:** Role Admin (và màn hình dùng chung với Teacher/Student trên hồ sơ năng lực) — Backend (`apt-workspace/backend`) + Frontend (`apt-workspace/frontend/frontend`).

## 1. Truy vết SRS & Hiện trạng

- **SRS liên quan:**
  - Import tài khoản (F-18 / UCADM08 / S19), Import danh sách thí sinh kỳ thi & Xuất kết quả kỳ thi (`exam-round`), Import lô câu hỏi (`item-generation`), Báo cáo & Xuất CSV (UCGV08 / S12), Hồ sơ năng lực sinh viên (`placement-profiles`, UCGV07 / UCSV06).
- **3 vấn đề thực tế đã rà soát:**
  1. **Tên file tải/xuất chưa nhất quán và trùng lặp:** `import-sinh-vien.xlsx`, `import-giang-vien.xlsx`, `danh-sach-thi.xlsx`, `question-import-template.xlsx`, `participants.xlsx`, `participants.csv`, `placement-test-report-{round}-{type}-{YYYYMMDD}.csv`. FE `apiDownload` fallback cứng `"export.csv"` và chưa đọc `filename*=UTF-8''`.
  2. **Nút "Gửi tư vấn học thuật"** ở `StudentProfileView` đang dùng `mailto:`, không soạn và gửi trực tiếp trong hệ thống.
  3. **Nút "Xuất phiếu báo"** ở `StudentProfileView` đang gọi `window.print()`, in nguyên giao diện web thiếu chuyên nghiệp.

## 2. Thiết kế OOP & Kiến trúc

1. **Chuẩn hóa đặt tên file (`src/shared/utils/export-filename.util.ts`):**
   - Tách helper thuần (pure functions): `slugifyFilenamePart`, `formatExportTimestamp` (UTC+7 `YYYYMMDD-HHmm`), `buildContentDisposition` (hỗ trợ cả `filename="..."` và `filename*=UTF-8''...`).
   - Áp dụng thống nhất cho toàn bộ 7 endpoint tải/xuất hiện có + endpoint PDF mới:
     - `mau-import-tai-khoan-sinh-vien.xlsx`
     - `mau-import-tai-khoan-giang-vien.xlsx`
     - `mau-import-thi-sinh-{slug-ky-thi}.xlsx`
     - `mau-import-ngan-hang-cau-hoi.xlsx`
     - `ket-qua-thi-sinh-{slug-ky-thi}[-{trang-thai}]-{YYYYMMDD-HHmm}.xlsx` / `.csv`
     - `bao-cao-ho-so-sinh-vien-{slug-ky-thi}-{YYYYMMDD-HHmm}.csv`
     - `bao-cao-phan-bo-cefr-{slug-ky-thi}-{YYYYMMDD-HHmm}.csv`
     - `phieu-ho-so-nang-luc-{MSSV}-{YYYYMMDD-HHmm}.pdf`
   - FE: nâng cấp `apiDownload` đọc đúng `filename*` + `filename`, fallback theo `content-type`, và dùng chung `saveBlob` từ `@/lib/download`.
2. **Gửi tư vấn học thuật (`SendAcademicAdviceUseCase` trong `language-profile`):**
   - `IMailPort`: mở rộng `SendMailOptions` hỗ trợ tùy chọn `replyTo?: string`, thêm method `sendAcademicAdvice(...)` vào `IMailPort` / `SmtpMailAdapter` tái dùng `wrapEmailLayout` + `escapeHtml`.
   - Endpoint `POST /api/v1/placement-profiles/:studentCode/advice` (Guards: `JwtAuthGuard`, `RolesGuard`, `ProfileAccessGuard`; `@Roles(UserRole.ADMIN, UserRole.TEACHER)`; `@Throttle` chống spam).
   - Không thêm bảng DB mới; gắn `replyTo` là email người gửi (Admin/Teacher đang đăng nhập) + chữ ký họ tên & vai trò người gửi.
   - FE: Modal `AcademicAdviceDialog` trên `StudentProfileView` tự điền gợi ý tiêu đề & nội dung dựa trên trình độ CEFR, θ, kỹ năng yếu của SV; cho phép chỉnh sửa và gửi trực tiếp.
3. **Xuất PDF Hồ sơ năng lực (`ExportProfilePdfUseCase` + `ProfilePdfGenerator`):**
   - Thiết kế theo Dependency Inversion: interface `IProfilePdfGenerator` + triển khai `PdfKitProfileGenerator` dùng `pdfkit` kèm font Unicode tiếng Việt (`src/assets/fonts/`).
   - Endpoint `GET /api/v1/placement-profiles/:studentCode/pdf` (Guards: `JwtAuthGuard`, `ProfileAccessGuard`) trả `application/pdf` + `Content-Disposition` chuẩn.
   - Layout A4 chuyên nghiệp: Banner hệ thống, thông tin SV, khung kết quả CEFR & Rasch (θ ± SE, 95% CI, độ tin cậy, kỳ thi), bảng phân tích theo kỹ năng Vocabulary/Grammar, chủ đề cần cải thiện, bảng lịch sử các phiên thi CAT, chân trang & ngày xuất.
   - FE: nút **"Xuất phiếu PDF"** gọi `downloadStudentProfilePdf(studentCode)` tải file `.pdf` trực tiếp.

## 3. Câu hỏi đã chốt & Quyết định (2026-12-25)

| # | Câu hỏi | Phương án đã cân nhắc | Quyết định |
|---|---|---|---|
| 1 | Quy ước đặt tên file | (A) Tiếng Việt không dấu `mau-import-*` / `ket-qua-*` / `bao-cao-*` / `phieu-ho-so-*` kèm ngữ cảnh & `YYYYMMDD-HHmm`. (B) Tiếng Anh `template-*` / `export-*`. | **A** |
| 2 | Gửi tư vấn học thuật | (A) Gửi trực tiếp qua SMTP (`IMailPort`) kèm `Reply-To`, không thêm bảng DB, cho cả Admin & Teacher. (B) Thêm bảng DB lưu lịch sử. (C) Chỉ cho Admin. | **A** |
| 3 | Phiếu xuất hồ sơ năng lực | (A) PDF chuẩn A4 sinh phía Backend (`pdfkit` + font Unicode tiếng Việt). (B) PDF + PNG phía FE (`html-to-image` + `jspdf`). (C) Chỉ ảnh PNG phía FE. | **A** |

## 4. Kế hoạch kiểm thử

- **Backend:** Unit test cho `export-filename.util.spec.ts`, cập nhật unit test `list-round-participants.use-case.spec.ts`, `download-import-template` / `export-csv`, thêm unit test `send-academic-advice.use-case.spec.ts` và `export-profile-pdf.use-case.spec.ts` (kiểm tra magic bytes `%PDF-`). Chạy `npm run typecheck`, `npm run lint`, `npm run test`, `npm run build`.
- **Frontend:** Cập nhật test `proxy-policy` / `client` / `student-profile-view` nếu có, chạy `npm run typecheck`, `npm run lint`, `npm run test`, `npm run build`.
