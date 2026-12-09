# Kế hoạch triển khai: Gói `@apt/shared-types` (enum + mã lỗi dùng chung BE/FE)

- Slug: `shared-types`
- Mô tả vấn đề: enum tồn tại ở 3 nơi (BE, `frontend/src/lib/enums.ts`, gói `packages/packages/shared-types` chưa dùng); mã lỗi API không có nguồn chung; BE trả `ACTIVE_SESSION_EXISTS` còn SRS ghi `SESSION_IN_PROGRESS`.
- Phạm vi: ✅ Tiểu luận (TL)
- Ngày tạo kế hoạch: 2026-10-20
- Tuần thực hiện: `tracking/weekly-log/Tuan-05.md`

## 1. Tham chiếu bắt buộc
- Quyết định #122 (mô hình C); #12 bị thay; #34, #48, #51 giữ nguyên.
- `Update/PHAN_TICH_SHARED_TYPES_DTO_ENUM_VA_GIAI_PHAP.md` (F1–F9, Q1–Q4).
- SRS v3.0: bảng mã lỗi (`SESSION_IN_PROGRESS`, 409), Mục L4; `prisma/schema.prisma` là nguồn chân lý cho enum.

## 2. Phạm vi đã chốt (người dùng, 2026-10-20)
1. Ghi quyết định vào DECISIONS_LOG (mô hình C).
2. Chuyển `packages/packages/shared-types` về `packages/shared-types`; thêm `tsconfig.json` để build thành thư viện TS/JS thuần.
3. Bổ sung `ReviewAction`, `CheckPoint`, `CEFRConfidence`; thêm `ErrorCode` và `ApiError`.
4. Đổi `ACTIVE_SESSION_EXISTS` → `SESSION_IN_PROGRESS` ở BE và FE.
5. Nối vào BE và FE bằng `file:`; xóa `frontend/src/lib/enums.ts`.

## 3. Việc đã làm
- Gói: 14 enum, `ErrorCode` (31 mã), `ApiError`, `SessionInProgressDetails`, `values.ts` (mảng giá trị + kiểu literal `XxxValue` cho FE/zod). `tsconfig.json` (`module/moduleResolution: node16`, TS 6 không còn nhận `node10`). `npm run build` ra `dist/`. Không có `dto/`.
- BE: dependency `file:../../packages/shared-types`; 5 file enum domain (`UserRole`, `CEFRLevel`, `Skill`, `ItemStatus`, `ItemBatchSource`) và `SessionStatus`/`StoppingReason` re-export từ gói; `start-session` và `get-session-review` dùng `ErrorCode`; `SESSION_IN_PROGRESS` trả `details: { sessionId }` (FE đọc `details.sessionId`; trước đây BE trả `activeSessionId` ngoài `details` nên FE không bắt được).
- FE: dependency `file:../packages/shared-types`; xóa `lib/enums.ts`; import đổi sang gói (kiểu dùng alias `UserRoleValue as UserRole`…); `ApiErrorCode = ErrorCode | NETWORK | TIMEOUT | UNKNOWN`; `vi.errors` bỏ `ITEM_NOT_EDITABLE`/`ITEM_CANNOT_DELETE` (DC-32) và thêm 18 thông điệp cho mã mới; `next.config.ts` nới `turbopack.root` và `outputFileTracingRoot` lên thư mục cha.
- Kiểm: BE `tsc`, `lint`, `build`, vitest (9) pass; FE `typecheck`, vitest (34), eslint, `next build` pass.

## 4. Quyết định AI tự diễn giải (cần xác nhận)
1. **Q2 (kiểu DTO)** chưa được hỏi riêng; coi mô hình C nghĩa là không đặt DTO trong gói.
2. **`ErrorCode` gồm 31 mã**, không chỉ 19 mã mới ở F5: gộp thêm 12 mã FE/BE đang dùng (`INVALID_CREDENTIALS`, `REVIEW_DISABLED`…); bỏ `ITEM_NOT_EDITABLE`, `ITEM_CANNOT_DELETE` (CRUD form đã bỏ); `NETWORK`/`TIMEOUT`/`UNKNOWN` giữ ở FE vì chỉ phát sinh phía client.
3. **Gói dùng enum TS** (giữ nguyên các file có sẵn) cộng `values.ts` cho FE, thay vì đổi sang `as const`.
4. **`SESSION_IN_PROGRESS` trả `details.sessionId`** thay cho `activeSessionId` (khớp SRS "kèm sessionId" và mã FE).

## 5. Còn nợ
- Phải `npm run build` trong `packages/shared-types` trước khi cài hoặc biên dịch BE/FE (chưa có script gốc). Gói chưa có test.
- Dockerfile FE và BE chưa sửa: context build phải ở gốc repo để thấy `packages/`; thư mục standalone của FE giờ là `.next/standalone/frontend/` (đổi `CMD`).
- Mock FE `handlers.ts` còn trả `ITEM_NOT_EDITABLE`/`ITEM_CANNOT_DELETE` ở các handler sửa/xóa câu (sẽ rơi về `CONFLICT`); dọn cùng đợt module lô câu hỏi.
- BE chưa dùng `ErrorCode` ở các exception khác (auth dùng message thuần); `AuthProviderType` giữ ở BE.
- Sinh DTO từ OpenAPI (BE-X2, FE2.3) chưa làm.
