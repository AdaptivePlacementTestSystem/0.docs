# Tuần 8 (02/11 – 08/11) — ghi đến 04/11

## Thành viên tham gia & vai trò tuần này
- Phương (làm việc với Claude Code): đồng bộ bộ tài liệu thiết kế theo quyết định họp GVHD 03/11.
- Đăng (Antigravity): thêm `Item.originalSnapshot` và migration `20261102000000_add_item_original_snapshot` ở repo backend (02/11; nay được thay thế bởi quyết định 03/11).

## Công việc đã hoàn thành
- [x] Class Diagram: `TLCN.drawio.xml` (3 trang), `ClassDiagram.puml/.mmd` (sinh lại bằng `Tuan7/scripts/gen_uml.py`), `Mo_ta_So_do_Lop_ClassDiagram.md`, `schema.prisma` bản tham chiếu (`prisma validate` đạt).
- [x] SRS `.md`, kế hoạch sinh/duyệt đề AI, mô tả UI (2 file), SD_03, SD_11, cấu trúc dự án (2 file), `CLAUDE.md` (2 bản), tài liệu quyết định `20261103_...`.
- [ ] Ảnh `TLCN-Trang-1…3.png`: cần xuất lại từ draw.io; vị trí hộp và đường nối Trang 3 (hai hộp `<<DataType>>` đặt bên trái `Item`) cần chỉnh tay.

## Đối chiếu với khối lượng cam kết (Bước 3 / `tracking/COMMITMENT_BASELINE.md`)
- % hoàn thành tuần này so với kế hoạch: N/A (chưa đo)
- Lệch kế hoạch (nếu có) & lý do: N/A

## Vướng mắc / rủi ro phát sinh
- Nhiều chỗ nghiệp vụ chưa rõ sau khi bỏ gói, đã gắn "⚠ chờ xác nhận" trong tài liệu (mục "Câu hỏi mở" dưới đây).
- Mã `backend`/`frontend`/`shared-types` còn theo mô hình gói.

## Thay đổi thiết kế & lý do
- `DECISIONS_LOG` #133: bỏ `ItemPackage`; duyệt theo từng câu; `ExamRound ◆ TestSession`; bỏ `ItemReviewAssignment`, `ItemBatchAssignment`; `reviewerId`/`confirmerId` là cột FK trên `Item`; `ReviewAction` thêm `ASSIGN`, bỏ `EXTEND`/`FORCE_SEND`. Phân tích đánh đổi và lý do: xem #133 và `docs-repo/decisions/20261103_QUYET_DINH_THAY_DOI_THIET_KE_CLASS_DIAGRAM.md`.

## Câu hỏi mở (chưa quyết; đã gắn ⚠ trong tài liệu)
1. GV B thấy câu khi nào: ngay khi được giao, hay sau khi A duyệt câu đó, hay sau khi A xong hết phần được giao.
2. Mốc tính hạn vòng 2 (trước: ngày gửi gói + `confirmDays`) và vai trò của `reviewDays`/`confirmDays`.
3. Hành động ghi nhật ký khi Admin chỉnh hạn (`EXTEND` đã bỏ).
4. Ràng buộc nhóm A/B (`CONFIRMER_IN_REVIEW_GROUP`) và `ReviewDistributionService` (chia đều) còn dùng không; Admin có chỉnh tay từng câu sau khi chia đều không.
5. GV A có sửa lại được câu đã Duyệt không (trước: khóa sau khi gửi gói).
6. Phạm vi "Xác nhận tất cả" (theo lô hay toàn bộ hộp việc); tên route/API mới (`me/confirm-tasks`, `item-batches/:id/confirm-all`, route FE `[itemId]`/`[batchId]`) là tên đề xuất tạm.
7. Mã `DC-46` trong kế hoạch sinh/duyệt đề là số tạm, chưa cấp chính thức.

## Nợ đồng bộ tài liệu (chưa sửa, cần làm)
- `backend/backend/prisma/schema.prisma` + migration mới; thay migration `20261102000000_add_item_original_snapshot` của Đăng.
- `packages/shared-types` (`package-status.enum.ts`, `review-action.enum.ts`); mã `item-bank` và route FE `[packageId]`.
- `SRS_TLCN_v3.0.docx`, `20261016_MoHinhHoaYeuCau.docx` (UCADM13, UCGV14, UCGV15), Use Case Diagram (tên UC).
- Báo GVHD về việc `reviewerId`/`confirmerId` nằm trên `Item`.
- Chưa có người đọc lại các tài liệu do tác vụ con sửa (SRS, kế hoạch, UI, SD_03, SD_11): mới kiểm bằng grep.
- (14/11/2026, Quyết định #136) Admin Dashboard/quản lý tài khoản: `SRS_TLCN_v3.0.docx` chưa cập nhật (`.md` đã có F-29, mục 9b.19, BR-05/17/18/19, `/users/:id/...`; bản `.md` cũ lưu ở `_ARCHIVE_20261114/SRS_TLCN_v3.0_truoc_F29.md`); `20261016_MoHinhHoaYeuCau.docx` (UCADM05, UCADM09); Sequence Diagram mới SD_13 đến SD_15 và cập nhật SD_01 (chưa dựng XMI; nội dung ở mục G.9 của bản nháp kế hoạch); Class Diagram không đổi (không đổi schema); ảnh Stitch chưa sửa.
- (14/11/2026) Nhật ký kiểm toán (BR-18) chưa có nơi lưu, hoãn theo yêu cầu.
- ✅ Đã trả 14/11/2026: `SRS_TLCN_v3.0.docx` (F-29, mục 9b.19, BR-05/17/18/19, L1, API overview/lock/import, nhãn CEFR, hàng lịch sử vòng 5), `20261016_MoHinhHoaYeuCau.docx` (UCADM05, UCADM08, UCADM09), SD_13 đến SD_15 mới, SD_01 và SD_06 cập nhật (bản cũ ở `_ARCHIVE_20261114`). Còn nợ: Use Case Diagram `.xml` (chưa đổi tên UC), ghi chú `[cho xac nhan]` SD_03/SD_11, đối chiếu ảnh SD với EA khi có công cụ, Class Diagram không đổi (không đổi schema).
- ⚠ `.docx` được sửa bằng python-docx và chưa mở bằng Word (máy không có Word/LibreOffice): chỉ kiểm bằng đọc lại nội dung; cần người mở xem định dạng (đặc biệt mục 9b.19 mới, hàng F-29, hàng lịch sử vòng 5).

## Cập nhật AI Usage Log tuần này?
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` (dòng 2026-11-04)
- Tóm tắt phạm vi AI hỗ trợ tuần này: đồng bộ thiết kế theo quyết định họp GVHD.

## Kế hoạch tuần tiếp theo
- Xác nhận các câu hỏi mở; áp quyết định vào backend (schema, migration, shared-types); sửa `.docx`; xuất lại ảnh Class Diagram.

## Xác nhận
- Sinh viên: _____________ Ngày: _______
- GVHD (chữ ký/email xác nhận): _____________ Ngày: _______
