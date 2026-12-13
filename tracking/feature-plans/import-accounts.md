# Kế hoạch triển khai: Import tài khoản SV/GV bằng file (S19, UCADM08)

- Slug: `import-accounts`
- F-ID: **F-18** (Tạo tài khoản SV và GV: từng người hoặc import file) — phần import; phần tạo từng người đã xong ở `admin-user-management`
- Phạm vi: ☑ Tiểu luận (TL)
- Ngày tạo kế hoạch: 2026-11-14
- Nhánh: backend `feat/user-import` (từ `feat/user-admin`), frontend `feat/admin-users-dashboard` (nối tiếp)
- Tài liệu nguồn: SRS 9b.3 luồng L1, BR-01 đến BR-05, mục X (API import), mục VIII (khóa Redis `import:accounts:{adminId}:{kind}`); UI S19; SD_06

## 1. Tham chiếu bắt buộc
- Lưới tạm chỉ ở Redis (khóa theo adminId + kind, TTL ~30 phút, làm mới mỗi lần thêm file); bấm Lưu mới ghi DB trong MỘT transaction (BR-04); lưới rỗng → `IMPORT_GRID_EMPTY` (422); hết TTL → `IMPORT_GRID_EXPIRED` (410); file sai/quá cỡ/quá dòng → `IMPORT_FILE_INVALID` (400/413).
- BR-03: hợp lệ khi MSSV (SV) hoặc Mã GV (GV), Họ tên, Email không rỗng, email đúng định dạng, không trùng lưới, không trùng DB; dòng lỗi bị loại + popup; dòng trùng DB vào popup riêng "Tài khoản đã tồn tại" và không chặn Lưu; chỉ tạo mới, không cập nhật.
- BR-05: role STUDENT/TEACHER theo `kind`, LOCAL, `mustChangePassword = true`, mật khẩu tạm 12 ký tự (argon2), email chỉ sau khi Lưu thành công; gửi lỗi không rollback; #120: không lưu trạng thái gửi thư.
- Giới hạn: `.xlsx` ≤ 2 MB, ≤ 1000 dòng (cấu hình, không hardcode).

## 2. Thiết kế OOP
- Module `user-import` (đã chốt): `UploadImportFileUseCase`, `GetImportGridUseCase`, `RemoveImportRowUseCase`, `ClearImportGridUseCase`, `SaveImportUseCase` (khởi tạo job), `ImportSaveWorker` (chạy nền), `GetImportSaveStatusUseCase`, `DownloadImportTemplateUseCase`.
- Cổng (interface, DI qua token chuỗi): `IImportGridStore` (Redis), `IImportJobStore` (Redis), `IAccountSpreadsheet` (exceljs: đọc và sinh mẫu), cổng `IMailQueue` ở module `mail` (triển khai hàng đợi trong tiến trình, thay được bằng BullMQ), `ITemporaryPasswordGenerator` (dùng lại của `user-admin`), mở rộng `IUserRepository`: tra email/mã đã có theo lô, `createAccounts` một transaction.
- Lưu chạy nền, tất cả hoặc không có gì: băm argon2 song song (độ song song cấu hình) → một transaction → xóa lưới → xếp hàng email; trạng thái job (PROCESSING/DONE/FAILED, tiến độ) ở Redis; mật khẩu tạm chỉ ở bộ nhớ, không ghi Redis/log.
- Rủi ro: (1) 1000 tài khoản ≈ 47 giây băm nên không chạy đồng bộ (BFF timeout 15 giây); (2) mất hàng đợi mail nếu backend tắt giữa chừng, Admin dùng "Gửi lại mật khẩu tạm"; (3) Gmail miễn phí ~500 thư/ngày (Q-5 SMTP chưa chọn); (4) đọc file xlsx lạ: giới hạn dung lượng, kiểm chữ ký zip, giới hạn số dòng, chỉ đọc ô văn bản, không chạy công thức; (5) đua ghi giữa lúc Lưu: kiểm trùng lại trong job, trùng ⇒ job FAILED và giữ lưới.

## 3. Câu hỏi cần chốt & Quyết định
| # | Câu hỏi | Phương án & đánh đổi | Quyết định | Lý do | Ngày chốt |
|---|---|---|---|---|---|
| 1 | Module | `user-import` (có sẵn, rỗng) hay gộp `user-admin` | **`user-import`** | Tách trách nhiệm, dùng lại cho import danh sách thi và import đề | 2026-11-14 |
| 2 | Thư viện xlsx | exceljs (đọc + ghi) / read-excel-file (chỉ đọc) / xlsx SheetJS (có lỗ hổng, ngừng cập nhật) | **exceljs 4.4.0** | Một thư viện cho đọc và sinh file mẫu; backend có endpoint tải mẫu | 2026-11-14 |
| 3 | Lưu hàng loạt | đồng bộ / nền, tất cả hoặc không / nền, ghi từng lô | **Nền, tất cả hoặc không, có tiến độ** | ~47 giây cho 1000 dòng; giữ BR-04 | 2026-11-14 |
| 4 | Gửi email hàng loạt | hàng đợi trong tiến trình qua cổng / BullMQ | **Hàng đợi trong tiến trình qua `IMailQueue`** | Chưa có BullMQ, SMTP chưa chọn; cổng cho phép đổi sau | 2026-11-14 |
| 5 | Tên và hình dạng endpoint phụ ngoài SRS: `GET /users/import/save-status`, `GET /users/import/template` | do AI đề xuất | **đề xuất, chờ xác nhận** | SRS chưa có API xem tiến độ và tải mẫu | 2026-11-14 |
| 6 | Cắt dòng khi tải thêm file làm lưới vượt 1000 | từ chối cả file (400) / cắt bớt | **Từ chối cả file (400 IMPORT_FILE_INVALID)**; do AI chọn, cần xác nhận | Không âm thầm bỏ dữ liệu | 2026-11-14 |

## 4. Kế hoạch test
- Unit: đọc file (tiêu đề đúng/sai, dòng trống, email sai, thiếu cột, trùng trong file, quá 1000 dòng, không phải xlsx, quá 2 MB); gộp vào lưới (dòng trùng lưới bị bỏ qua và đếm `ignoredDuplicates`, trùng DB sang `existing`); xóa dòng/xóa cả lưới; Lưu (lưới thiếu → 410, rỗng → 422, job đang chạy → 409, tạo đủ role/hồ sơ, mật khẩu băm, xóa lưới, xếp hàng mail đúng số lượng, trùng lúc Lưu → job FAILED và giữ lưới, lỗi DB không để lại tài khoản); hàng đợi mail (thử lại, độ song song, không ghi mật khẩu vào log); controller (chỉ ADMIN, `kind` hợp lệ).
- Chạy thật với Redis + Postgres + SMTP trong Docker: file mẫu 2 dòng, file lỗi, tải 2 file cộng dồn, Lưu, kiểm DB và thư.

## 5. Trạng thái
- ☑ Backend (`apt-workspace/backend`, nhánh `feat/user-import`, commit `50a6d5a`, chưa push): module `user-import`, `IMailQueue` trong `mail`, mở rộng `IUserRepository`; 244 test đạt (72 test mới ở `user-import`/`mail`); chạy thật với Redis + Postgres + Gmail: 23/23 bước và kiểm tra hiệu năng 300 dòng (202 sau 16 ms, xong sau 15,3 giây, tiến độ quan sát được theo từng 25).
- ☑ Frontend S19 (`apt-workspace/frontend`, nhánh `feat/admin-import-accounts`, commit `98c2589`, chưa push): trang import, popup, tiến độ, BFF chuyển multipart nguyên byte, MSW, 31 + 14 test; chạy thật trên Edge 15/15 bước.
- ⚠ Đã sửa khi chạy thật: kết quả Lưu cũ còn trong Redis (1 giờ) hiện lại khi mở trang; nay chỉ hiện cho lần Lưu diễn ra trong phiên trang.
- ⬜ Còn lại: Gmail miễn phí ~500 thư/ngày (Q-5); hàng đợi mail mất nếu backend tắt giữa chừng; SD_06 cần cập nhật (Lưu chạy nền, `save-status`, `template`); `.docx` SRS và UC; bảng kiểm thử dữ liệu lớn 1000 dòng chưa chạy (chỉ 300).
