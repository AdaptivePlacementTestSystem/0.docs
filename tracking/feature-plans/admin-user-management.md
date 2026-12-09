# Kế hoạch triển khai: Quản lý tài khoản SV/GV của Admin (lát cắt 1: tạo, danh sách, sửa)

- Slug: `admin-user-management`
- F-ID: **F-22** (Quản lý tài khoản SV & GV); lát cắt sau thuộc F-22: khóa/mở khóa, gửi lại mật khẩu tạm, nâng/thu hồi Admin; F-29 (tổng quan) làm riêng
- Phạm vi: ☑ Tiểu luận (TL)  ☐ Đặc tả Khóa luận (KL)
- Ngày tạo kế hoạch: 2026-11-14
- Người phụ trách: _(chưa điền)_
- Tuần thực hiện (link): `tracking/weekly-log/Tuan-08.md`
- Nhánh: `feat/user-admin` (từ `origin/feat/auth-module`, commit `c12c98c`), repo `D:\TLCN\apt-workspace\backend`
- Bản nháp nguồn: `docs-repo/drafts/20261114_KE_HOACH_ADMIN_DASHBOARD_VA_QUAN_LY_NGUOI_DUNG.md`; Quyết định #135 (số đang chờ xác nhận, xem Mục 3)

## 1. Tham chiếu bắt buộc

- SRS: IXb mục 9b.3 (L1b tạo từng tài khoản), BR-01, BR-02 (email, MSSV, mã GV duy nhất), BR-05 (mật khẩu tạm 12 ký tự, argon2, `mustChangePassword = true`, email sau khi lưu), BR-16, BR-17; Mục X (API): `GET|POST|PATCH /students`, `/teachers`; `PATCH` chỉ `{fullName, email}`.
- Class Diagram: `User`, `Student`, `Teacher` (mã GV ở `teacher_profiles.teacherCode`, MSSV ở `student_profiles.studentCode`); không đổi schema.
- UI: S24 (form tạo từng người: SV gồm MSSV, họ tên, email; GV gồm mã GV, họ tên, email; lỗi "Email đã tồn tại.", "MSSV đã tồn tại.", "Mã GV đã tồn tại.").
- Có sẵn: `IMailPort.sendTemporaryPassword`, `JwtStrategy` tra DB mỗi request, `RolesGuard`, `@Roles`, `argon2` đã cài, `password-policy.ts` (chính sách mật khẩu), `UserRole`.
- Rubric: TC2.1 (khớp thiết kế), TC2.3 (AI_USAGE_LOG), TC2.5 (test).

## 2. Thiết kế OOP dự kiến

- **Lớp mới (module `user-admin`, Clean Architecture):**
  - `CreateStudentUseCase`, `CreateTeacherUseCase` (hoặc một `CreateAccountUseCase` có tham số loại; xem câu hỏi 1), `ListAccountsUseCase`, `UpdateAccountUseCase`.
  - Cổng `IAccountRepository` (domain) + `PrismaAccountRepository`: tạo user + profile trong một transaction, tìm theo email/MSSV/mã GV, danh sách có tìm kiếm và phân trang.
  - Cổng `ITemporaryPasswordGenerator` + `CryptoTemporaryPasswordGenerator` (12 ký tự, thỏa chính sách).
  - `UserAdminController` (guard `JwtAuthGuard` + `RolesGuard`, chỉ `ADMIN`), DTO có `class-validator`.
- **Pattern:** Repository, Dependency Injection qua constructor (token chuỗi giống `IUserRepository`), Adapter (mail đã có), Value Object cho `Email` chuẩn hóa chữ thường nếu cần.
- **Điểm mở rộng:** gửi mail qua `IMailPort` nên thay bằng hàng đợi BullMQ sau mà không đổi use-case; `AuditPort` sẽ cắm vào khi quyết định nhật ký kiểm toán (đang hoãn).
- **Rủi ro:** (1) trùng email phân biệt hoa thường: chuẩn hóa chữ thường trước khi so; (2) mail thất bại không được rollback tài khoản (BR-05); (3) không để mật khẩu tạm lọt vào log hay response; (4) auth module do người khác đang sửa nên tránh sửa file của `auth`.

## 3. Câu hỏi cần chốt & Quyết định

| # | Câu hỏi | Phương án & đánh đổi | Quyết định | Lý do chọn | Ngày chốt | Đã nhắc ở báo cáo tuần nào |
|---|---|---|---|---|---|---|
| 1 | Cổng truy cập dữ liệu tài khoản đặt ở đâu? | (a) `IAccountRepository` riêng trong `user-admin` (không đụng `auth`, hai chỗ cùng đọc bảng `users`); (b) mở rộng `IUserRepository` của `auth` (một nơi nhưng sửa module người khác, dễ xung đột) | **(b) mở rộng `IUserRepository` của `auth`** (người dùng chọn, trái đề xuất của AI) | Một nơi truy cập bảng `users`; chấp nhận sửa module `auth` | 2026-11-14 | _(chưa)_ |
| 2 | Gửi mật khẩu tạm bằng cách nào? | (a) gọi `IMailPort.sendTemporaryPassword` ngay sau khi lưu, lỗi chỉ ghi log (BullMQ để sau); (b) cài BullMQ và đẩy job ngay (đúng kiến trúc đích nhưng thêm hạ tầng, SMTP Q-5 chưa chọn) | **(a)** | Chưa có BullMQ trong repo, SMTP chưa chọn; đổi sang hàng đợi sau mà không đổi use-case | 2026-11-14 | _(chưa)_ |
| 3 | Mã lỗi khi trùng email/MSSV/mã GV | (a) dùng `ErrorCode.CONFLICT` + `details.field` (không đổi repo `shared-types`); (b) thêm mã riêng (`EMAIL_ALREADY_EXISTS`…) vào `shared-types` (rõ nghĩa, nhưng phải phát hành tag mới ở repo khác) | **(a)** | Không phải phát hành `shared-types` mới. Hệ quả: `HttpExceptionFilter` nay chuyển thêm trường `details` (thay đổi hình dạng lỗi dùng chung, cần FE biết) | 2026-11-14 | _(chưa)_ |
| 4 | Số quyết định cho bản chốt 14/11 | Mã nguồn `feat/auth-module` đã dùng "DECISIONS_LOG #135" cho việc khác; DECISIONS_LOG ở máy này mới đến #134 | **Đổi nhóm quyết định 14/11 thành #136**, giữ #135 cho commit auth; cho phép `npm install` | Tránh trùng số | 2026-11-14 | _(chưa)_ |
| 5 | Một hay hai use-case tạo tài khoản? | (a) `CreateAccountUseCase` một lớp nhận `kind`; (b) hai lớp `CreateStudent…`/`CreateTeacher…` | **(a)** do AI chọn khi code (không có chỉ dẫn trong SRS/CD); dễ gộp lại hay tách sau | Ít lặp mã, quy tắc BR-02/05 một chỗ | 2026-11-14 | _(chưa; cần người dùng xác nhận)_ |

## 4. Kế hoạch test

- Unit (Vitest, mock port): tạo SV/GV thành công (mật khẩu băm argon2, `mustChangePassword = true`, role đúng, mail được gọi một lần); trùng email (kể cả khác hoa/thường) → CONFLICT; trùng MSSV; trùng mã GV; mail lỗi không làm hỏng tạo; mật khẩu tạm không có trong kết quả; sửa họ tên/email (đổi sang email đã có → CONFLICT); danh sách tìm theo MSSV/email, phân trang.
- Controller/e2e: `TEACHER`/`STUDENT` gọi → 403; chưa đăng nhập → 401.
- Cần Postgres thật cho kiểm transaction (chưa có môi trường; ghi rõ nếu chưa chạy).

## 5. Trạng thái

- ☑ Lát cắt 1 đã code trên `feat/user-admin` (chưa commit, chưa push): `GET/POST/PATCH /students` và `/teachers`; 32 test mới đạt (tổng 108 test đạt), `tsc` và `oxlint` sạch, `nest build` chạy.
- ⬜ Chưa chạy với Postgres/SMTP thật: transaction tạo user + hồ sơ, tìm không phân biệt hoa thường, map lỗi P2002 mới được kiểm bằng mock.
- ☑ Lát cắt 2 đã code (chưa commit): `POST /users/:id/lock|unlock|resend-temporary-password`, `PATCH /users/:id/role`; thêm 26 test (tổng 134 đạt). Quy tắc: không tự khóa, không khóa Admin khác, chỉ đổi role TEACHER↔ADMIN, không tự thu hồi (suy ra không mất Admin cuối), gửi lại mật khẩu cho SV/GV kể cả đã đổi mật khẩu.
- ☑ Lát cắt 3 đã code (chưa commit): `GET /reports/overview` (chỉ ADMIN, `examRoundId` tùy chọn) theo SRS 9b.19; `GetSystemOverviewUseCase` trong `reporting`; hàm `effectiveStatus` đặt ở `exam-round/domain/effective-status.ts` (nguồn duy nhất theo BR-10, module `exam-round` sẽ dùng lại); thêm 22 test (tổng 156 đạt).
- ☑ Đã kiểm chứng trên Postgres 16 + Redis 7 (Docker) + SMTP Gmail thật (14/11/2026): 36/37 bước đạt (bước lỗi là lỗi kịch bản). Xác nhận: khóa → 401 ngay, đặt lại mật khẩu tạm làm token cũ mất hiệu lực, nâng/thu hồi Admin có hiệu lực ngay, GV gọi API Admin bị 403, `/reports/overview` đúng 6 mức CEFR và 6 trạng thái; `POST /students` trả 201 và gửi thư thật.
- ☑ Frontend S24 và S36 đã làm (14/11/2026) trên nhánh `feat/admin-users-dashboard` (repo `apt-workspace/frontend`, nền `origin/feat/auth-screens`, chưa push): thanh bên Admin (L-SIDEBAR), `features/admin-overview`, `features/admin-users`, BFF cho PATCH và route mới, MSW cho khu Admin, 82 test mới (tổng 119 đạt), `typecheck` và `eslint` sạch; chạy thật trên trình duyệt (Edge) với backend thật: đăng nhập, dashboard, tạo/tìm/khóa/mở khóa SV, nâng/thu hồi Admin, gửi lại mật khẩu tạm đều đạt.
- ☑ Sửa backend phát hiện khi làm giao diện: danh sách giảng viên phải gồm cả Admin và trả `role` (commit `47e55f2`); trước đó Admin biến mất khỏi danh sách ngay khi được nâng nên không thu hồi được.
- ⬜ Còn lại: kiểm tổng quan với dữ liệu thật (phiên, hồ sơ, kỳ thi), bộ lọc kỳ thi chỉ liệt kê kỳ đang mở (chưa có `GET /exam-rounds`), nhật ký kiểm toán (hoãn), S19 import, ba SD và `.docx`.
