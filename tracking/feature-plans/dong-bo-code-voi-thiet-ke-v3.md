# Kế hoạch triển khai: Đồng bộ mã backend/frontend hiện có với thiết kế v3.0

- Slug: `dong-bo-code-voi-thiet-ke-v3`
- Mô tả vấn đề (bugfix/đồng bộ): mã `backend/backend` và `frontend` còn theo mô hình cũ (Institution, ItemStatus APPROVED/PENDING_REVIEW, ItemSource, CRUD câu hỏi bằng form, phiên thi không gắn kỳ thi) trong khi `schema.prisma` và tài liệu đã v3.0.
- Phạm vi: ✅ Tiểu luận (TL)
- Ngày tạo kế hoạch: 2026-10-19
- Tuần thực hiện: `tracking/weekly-log/Tuan-05.md`

## 1. Tham chiếu bắt buộc
- SRS v3.0 (`Update/SRS_TLCN_v3.0.md`): Mục 4.5 (thứ tự dừng), 15.4; DC-19, DC-20, DC-23, DC-31, DC-32, DC-39, #62, #106.
- `Tuan5/DANH_SACH_MAN_HINH_THEO_ROLE.md` (S03, S09 đã bỏ, S12).
- `prisma/schema.prisma` là nguồn chân lý cho enum/trường.

## 2. Phạm vi đã chốt (AskUserQuestion, 2026-10-19)
- CHỈ sửa mâu thuẫn trong code hiện có; KHÔNG xây module mới (`exam-round`, `user-import`, `mail`, `item-generation`, `llm-gateway`, màn `/admin/*`, đổi/quên mật khẩu, Hộp việc A/B).
- CRUD câu hỏi bằng form: **vô hiệu hóa, giữ code** (BE: `item-bank/application/use-cases/_legacy/`, loại khỏi tsconfig/vitest; FE: route redirect, giữ `item-form.tsx`).

## 3. Việc đã làm
- BE: bỏ `institutionId` (auth, JWT, language-profile, reporting, test-session, config, `.env.example`); `ItemStatus` 6 giá trị, `ItemBatchSource`, `batchId/packageId/contentHash` trên `ItemEntity`, repo CAT lọc `FINAL_APPROVED`; `items` chỉ còn GET; `POST /sessions` nhận `examRoundId` (kiểm NOT_IN_ROUND / ROUND_NOT_OPEN / ROUND_ALREADY_COMPLETED), `expiresAt = min(startedAt + durationMinutes, closesAt)`, tiêu chí dừng TIMEOUT theo `expiresAt`; login argon2 + `isActive`; báo cáo lọc `examRoundId`, route `/reports/class-distribution`; bỏ OAuth config và `CAT_TIMEOUT_MINUTES`; `custom_migrations.sql` đồng bộ (FINAL_APPROVED, bỏ ràng buộc institution, thêm CHECK kỳ thi/giao việc, chỉ mục content_hash); sửa spec cat-engine.
- FE: enums mới, bỏ `institutionId`, thêm `examRoundId` cho báo cáo, vô hiệu CRUD, review-queue chỉ xem.

## 4. Quyết định AI tự diễn giải (cần xác nhận)
| # | Điểm | Cách làm | Ghi chú |
|---|---|---|---|
| 1 | `ROUND_ALREADY_COMPLETED` | Chỉ chặn khi SV đã có phiên `COMPLETED` trong kỳ; phiên `ABANDONED` vẫn được thi lại | Tài liệu chưa nói rõ; cần chốt |
| 2 | Trạng thái hiệu lực kỳ | Lazy: DRAFT/CLOSED hoặc ngoài [opensAt, closesAt) ⇒ `ROUND_NOT_OPEN` | Theo DC-10 |
| 3 | Mã lỗi phiên đang mở | Giữ `ACTIVE_SESSION_EXISTS` (tài liệu S03 ghi `SESSION_IN_PROGRESS`) | Giữ để không vỡ FE; cần chốt tên |
| 4 | CHECK `approved_by/at` | Giữ ràng buộc cũ nhưng áp cho `FINAL_APPROVED` | Cần xác nhận ai là `approved_by` khi Admin import |
| 5 | Thứ tự dừng | Giữ SE > Boundary > 25 câu > Timeout (đúng SRS 4.5); `CLAUDE.md` mô tả khác thứ tự | Sửa CLAUDE.md nếu cần, không sửa code |

## 5. Còn nợ (ngoài phạm vi lần này)
Module mới + màn admin; đổi/quên mật khẩu và chặn route khi `mustChangePassword`; GV chỉ thấy câu được giao (BR-21); route làm bài theo `roundId`; thẻ "Kỳ thi của tôi"; endpoint `error-patterns`; `prisma migrate` thật (hiện chỉ validate/generate); `TRACKING_BACKEND_SCAFFOLD.md` giữ làm lịch sử.

## 6. Lần 2 (2026-10-21): áp dụng lại lên bản mã của đồng đội
Đồng đội cập nhật `backend/backend` và `frontend/frontend` (bản chưa có các sửa ở mục 3). Rà soát thấy lệch; đã sao lưu bản của họ ở `D:\TLCN_ARCHIVE_cuan_cua_ban_20261021\` rồi sửa tại chỗ (người dùng: "Sửa lại theo ý kiến bản cũ").
- **BE:** `file:` trỏ `../../packages/shared-types`, thêm `argon2`; login dùng `argon2.verify` (trước đó so mật khẩu thô trong khi seed băm argon2); `start-session` bắt buộc `examRoundId` (bỏ tự chọn kỳ và tự thêm SV vào danh sách), thêm `NOT_IN_ROUND`, `ROUND_NOT_OPEN`, `ROUND_ALREADY_COMPLETED`, `SESSION_IN_PROGRESS` dùng `ErrorCode`; hết hạn phiên dùng `expiresAt` ở `check-stopping`, `get-active-session`, `submit-response`; bỏ `CAT_TIMEOUT_MINUTES`; CRUD câu hỏi chuyển `_legacy` (controller chỉ GET + generate-explanation); bỏ `Item.source`/`ItemSource`; bỏ `DEFAULT_INSTITUTION_SLUG`, OAuth config, ràng buộc `chk_users_institution_required`; sửa spec cat-engine, thêm test TIMEOUT.
- **FE:** `file:` trỏ `../../packages/shared-types`, `next.config.ts` nới root hai cấp; xóa `lib/enums.ts`; bỏ `institutionId`, `ItemSource`→`ItemBatchSource`; `ErrorCode` từ gói, bỏ `ACTIVE_SESSION_EXISTS`, `ITEM_*`; gỡ clone/xóa/duyệt/từ chối, mock endpoint ghi câu hỏi; `/teacher/items/new` và `/edit` chuyển hướng; `routeVerdict` chặn `/admin` với người không phải ADMIN; `startSession(examRoundId?)`.
- **Kiểm:** BE `tsc`, build, vitest (9) pass, lint chỉ cảnh báo cũ; FE `tsc`, eslint, vitest (34), `next build` pass.
- **Còn nợ:** FE chưa có màn chọn kỳ thi nên `startSession` chưa có `examRoundId` (BE sẽ trả 400); trang `/admin/*`, `/teacher/tasks/*`, `(auth)/*` mới là khung trống; module BE `exam-round`, `user-import`, `user-admin`, `mail`, `item-generation`, `llm-gateway` mới là `@Module({})`; `homeFor(ADMIN)` vẫn về `/teacher/items` (tài liệu: `/admin/dashboard`); `reporting.controller.ts` còn import thừa; chưa chạy e2e, `prisma migrate`, Docker.
