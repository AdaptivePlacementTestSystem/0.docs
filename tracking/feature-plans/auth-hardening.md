# Kế hoạch triển khai: Sửa lỗi bảo mật và độ bền module `auth`

- Slug: `auth-hardening`
- F-ID hoặc mô tả vấn đề: bugfix/hardening cho đổi mật khẩu, quên mật khẩu OTP, đăng nhập (nhánh `feat/auth-module`, commit b972977)
- Phạm vi: ☑ Tiểu luận (TL)  ☐ Đặc tả Khóa luận (KL)
- Ngày tạo kế hoạch: 2026-11-09
- Người phụ trách: (điền tên)
- Tuần thực hiện (link): `tracking/weekly-log/Tuan-XX.md` (điền)

## 1. Tham chiếu bắt buộc

- SRS: BR-14 (quên mật khẩu, không lộ email), Q-4 (độ dài mật khẩu), mật khẩu tạm 12 ký tự
- Sequence: SD_08 (quên/đặt lại mật khẩu)
- Kế hoạch chi tiết và hiện trạng đã xác minh: `docs-repo/drafts/KE_HOACH_SUA_LOI_AUTH_MODULE.md`
- Interface có sẵn cần tuân theo: `IUserRepository`, `IOtpCacheRepository`, `IMailPort`
- Tiêu chí rubric bị ảnh hưởng: TC2.1, TC2.3, TC5

## 2. Thiết kế OOP dự kiến

- Class/Interface mới hoặc sửa: `MustChangePasswordGuard` (mới), `IUserRepository.updatePassword` (mới), `RedisOtpCacheService` (bộ đếm atomic), `JwtStrategy.validate` (đọc DB/cache), decorator/hằng số chính sách mật khẩu dùng chung, cấu hình throttler Redis
- Pattern: Repository (bỏ `PrismaService` khỏi use-case), Port/Adapter (mail giữ nguyên)
- Điểm mở rộng cho KL: `IMailPort` cho phép thay adapter bằng hàng đợi BullMQ sau
- Rủi ro đã lường trước: thêm truy vấn mỗi request (giảm bằng cache ngắn); quy tắc mật khẩu vượt SRS (ghi nợ đồng bộ tài liệu)

## 3. Câu hỏi cần chốt & Quyết định

Đã chốt toàn bộ ngày 2026-11-09 tại `DECISIONS_LOG.md` #134.

| # | Câu hỏi | Quyết định | Ngày chốt |
|---|---|---|---|
| D1 | Cách ép đổi mật khẩu | Guard đọc DB/cache mỗi request | 2026-11-09 |
| D2 | Vô hiệu token cũ | `validate()` đọc DB/cache | 2026-11-09 |
| D3 | Rate-limit | Redis; login 5/phút/(IP+email), forgot 3/giờ/email | 2026-11-09 |
| D4 | Chính sách mật khẩu | ≥8, chữ thường + Hoa + số + ký tự đặc biệt | 2026-11-09 |
| D5 | Lỗi Redis/SMTP ở forgot-password | Luôn 202, chỉ log | 2026-11-09 |
| D6 | Gửi mail | Gửi ngay + try/catch; BullMQ hoãn (nợ kỹ thuật) | 2026-11-09 |
| D7 | Phạm vi refactor | Chỉ `updatePassword` + vá provider Redis trùng | 2026-11-09 |

## 4. Kế hoạch test

- Unit test: guard mới, `validate`, bộ đếm OTP, chính sách mật khẩu (từng nhóm ký tự), `login`, `verify-token`
- Integration/API test: rate-limit trả 429; OTP song song tối đa 5 lần xử lý (cần Redis)
- Case đặc biệt: token cũ sau đổi mật khẩu → 401; tài khoản khóa → bị chặn; cờ đổi mật khẩu bật gọi API khác → 403

## 5. Trạng thái

- [x] Đang lên kế hoạch (mọi câu hỏi mở đã chốt)
- [x] Đang code (commit 86591d7 và c12c98c, đã push lên `feat/auth-module`)
- [x] Test pass (vitest 76/76, typecheck, lint, build sạch; chưa chạy với Redis/Postgres thật)
- [ ] Đã merge — commit/PR:
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md`
- [ ] Đã nhắc trong `tracking/weekly-log/Tuan-XX.md`
