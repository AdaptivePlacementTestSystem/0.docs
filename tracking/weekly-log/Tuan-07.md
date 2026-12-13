# Tuần 7 (26/10 – 01/11) — ghi đến 26/10

## Thành viên tham gia & vai trò tuần này
- Phương: rà soát và gọn Class Diagram, cập nhật docs-repo, gán `topic_tag` cho dữ liệu CLOTH (AI hỗ trợ).

## Công việc đã hoàn thành
- [x] 2026-10-26: phân tích và gọn Class Diagram 3 trang (`Tuan7/PHAN_TICH_DANH_GIA_CLASS_DIAGRAM_GON.md`); thay `docs-repo/design/class/TLCN.drawio.xml`, ảnh xem trước và `Mo_ta_So_do_Lop_ClassDiagram.md`; bản cũ ở `_ARCHIVE_20261026/design/class/`; `CLAUDE.md` sửa câu về Admin.
- [x] 2026-10-26: gán `topic_tag` luật loại từ cho 81.903 câu CLOTH (`_data`, Mục 10 của README).
- [x] 2026-10-27: chỉnh lược đồ theo ghi chú rà soát (thêm `irtA`, `TestMetadata`, method Admin/Teacher), đánh giá `schema.prisma` (`Tuan7/DANH_GIA_PRISMA_SAU_CHINH_LUOC_DO.md`, #132).
- [x] 2026-10-27: sinh lại `ClassDiagram.puml/.mmd` bằng `Tuan7/scripts/gen_uml.py` (chưa dựng thử bằng PlantUML/Mermaid); mở rộng `Mo_ta_So_do_Lop_ClassDiagram.md` (Mục 8–12).
- [ ] Xuất lại PNG từ draw.io sau khi chỉnh đường nối.

## Đối chiếu với khối lượng cam kết (Bước 3 / `tracking/COMMITMENT_BASELINE.md`)
- % hoàn thành tuần so với kế hoạch: N/A (chưa ký cam kết).
- `COMMITMENT_BASELINE.md` dòng 13 (cụm sinh và duyệt đề AI) vẫn chờ GVHD xác nhận.

## Vướng mắc / rủi ro phát sinh
- Ảnh PNG dựng bằng script, chưa phải xuất từ draw.io.
- `ItemCheckResult.isPassed()`: quy tắc "đạt" (SOFT có tính đạt không) chưa xác nhận.

## Thay đổi thiết kế & lý do
- Xem `DECISIONS_LOG` #128–#131 (gọn Class Diagram; `ITEM_BANK_BOUNDARY`; bỏ thuộc tính khỏi lược đồ, DB giữ; `topic_tag` theo luật).

## Nợ đồng bộ tài liệu (chưa sửa, cần làm)
- `schema.prisma`: `UserRole.EDUZ_SERVICE` (chỉ là role API Key, không phải dòng `users`); có thể trùng nhau giữa `ItemReviewAssignment` và `ItemPackage`; xem lại ba cột `ItemBatch.skill/cefrTarget/requestedCount` theo #130.
- SRS, đặc tả UC, Sequence: đổi tên giá trị `StoppingReason` → `ITEM_BANK_BOUNDARY`, `CEFRConfidence` → `MEDIUM`, `exportForEduZ()`; thuộc tính suy ra `/testMetadata`, `/severity`.
- `docs-repo/tracking` (bản sao) chưa đồng bộ với `0.docs/tracking`.

- `schema.prisma`: `ItemReviewEvent.packageId` thiếu `@relation` (SRS DDL có khóa ngoại, migration `init` không có); đã sửa ở bản tham chiếu `docs-repo/design/class/schema.prisma` (27/10, `prisma validate` đạt); **chưa** áp vào `backend/backend/prisma` và chưa tạo migration.

- **Khoảng trống thiết kế (ghi nhận 2026-11-01, CHƯA quyết, chưa sửa Class Diagram/DB/SRS):** UCGV15, SRS (mục UCGV15, C3), kế hoạch sinh và duyệt đề AI, UI (C-DIFF, S10/S32/S35) yêu cầu GV B và Admin xem "bản gốc so với bản A đã sửa", nhưng `schema.prisma` không lưu bản gốc: `Item`/`Explanation` bị ghi đè khi A sửa; `ItemReviewEvent` không có payload và `ReviewAction` không có `EDIT`; `contentHash` chỉ là băm một chiều. Hiện chỉ suy ra được cờ "A đã sửa" (hash khác), không dựng được diff. Phương án đã nêu: (1) bảng `ItemRevision` (đề xuất), (2) cột `originalSnapshot Json?` ở `Item`, (3) `payload` ở `ItemReviewEvent` (thêm `EDIT`). Việc cần làm khi chốt: sửa schema, Class Diagram (+ md, puml/mmd, draw.io, PNG), SRS (DDL, API, BR), UC, UI, Sequence. Lựa chọn tạm: để mở, ghi nợ, quay lại sau khi hỏi GVHD về phạm vi cụm AI.

## Cập nhật AI Usage Log tuần này?
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` (dòng 2026-10-26)

## Kế hoạch tuần tiếp theo
- Nhóm duyệt bản Class Diagram gọn, xuất PNG từ draw.io, xử lý nợ đồng bộ trên; hỏi GVHD về phạm vi cụm AI.

## Xác nhận
- Sinh viên: _____________ Ngày: _______
- GVHD (chữ ký/email xác nhận): _____________ Ngày: _______
