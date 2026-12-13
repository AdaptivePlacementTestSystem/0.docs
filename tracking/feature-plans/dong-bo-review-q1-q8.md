# Kế hoạch triển khai: Đồng bộ quy trình duyệt câu và Role Admin Q1–Q8

- Slug: `dong-bo-review-q1-q8`
- F-ID: UCADM13, UCADM14, UCGV14, UCGV15; Q1–Q8 quyết định đồng bộ 25/11/2026
- Phạm vi: ☑ Tiểu luận (TL)  ☐ Đặc tả Khóa luận (KL)
- Ngày tạo kế hoạch: 2026-11-26
- Người phụ trách: Chưa xác định
- Tuần thực hiện: `tracking/weekly-log/Tuan-11.md`

## 1. Tham chiếu bắt buộc

- SRS: `requirements/SRS_TLCN_v3.0.md`, các phần Role/RBAC, 9b.6–9b.10, UCADM13–14, UCGV14–15, UCSV02/03/07.
- Quyết định: `decisions/20261125_QUYET_DINH_DONG_BO_8_DIEM_NGHIEP_VU.md`.
- Phân tích: `drafts/20261124_RASOAT_DONGBO_USECASE_CLASS.md`, `drafts/20261124_DE_XUAT_CAP_NHAT_USECASE_DUYET_CAU.md`.
- Class Diagram/schema: `design/class/{ClassDiagram.puml,ClassDiagram.mmd,TLCN.drawio.xml,Mo_ta_So_do_Lop_ClassDiagram.md,schema.prisma}`.
- Sequence: SD02, SD03, SD11, SD12.
- UI: `design/ui/20261017_MO_TA_LUONG_ROLE_VA_MAN_HINH_CHI_TIET_CHO_AI_AGENT.md`, `DANH_SACH_MAN_HINH_THEO_ROLE.md`.
- Mã: `D:\TLCN\apt-workspace\ai-generation-backend`, `D:\TLCN\apt-workspace\ai-generation-frontend`.
- Rubric: TC2.1 (đồng bộ thiết kế), TC2.3 (AI log), TC2.5 (test), TC2.4 (chất lượng).

## 2. Thiết kế OOP dự kiến

- `ItemBatch.confirmerId` là nguồn sự thật cho một GV B chung cấp lô.
- Chính sách trạng thái/assignment nằm ở application/domain policy, không dựa vào ẩn nút frontend.
- Audit dùng Repository/port qua DI; event cấp batch dùng `itemId = null`, details có phạm vi và số item.
- `CONFIRM_ALL` là transaction cấp batch, server tự lọc theo batch, confirmer và `FIRST_APPROVED`.
- `UPDATE_DUE_DATE` là audit cấp batch; không tạo event item riêng theo quyết định hiện tại.
- Comment: Approve/Confirm không bắt buộc; Reject/Remove/soft reject bắt buộc comment.
- GV A chỉ sửa item `DRAFT` được giao. Item `REJECTED`/`REMOVE` là kết thúc, không giao lại và không đưa về `DRAFT`. Item chưa bị loại có thể được Admin giao lại khi cần.
- Hết hạn bất thường: chỉ cảnh báo và để Admin xử lý thủ công; không tự reject, không tự import, không tự giao lại. Email nhắc lúc 08:00 ngày trước hạn.
- `PARTIALLY_IMPORTED` được phép; chỉ các item đủ điều kiện được import, batch không chuyển thành `DONE` nếu còn phần chưa hoàn tất.
- Route thi dùng `roundId`, lấy current session; không dùng `sessionId` trên URL trong khi làm bài.

## 3. Câu hỏi cần chốt & Quyết định

| # | Câu hỏi | Phương án đã đưa ra & đánh đổi | Quyết định | Lý do chọn | Ngày chốt | Đã nhắc ở báo cáo tuần nào |
|---|---|---|---|---|---|---|
| 1 | Nguồn sự thật cho GV B chung lô? | `ItemBatch.confirmerId`; giữ `Item.confirmerId` + invariant; bảng assignment riêng | `ItemBatch.confirmerId` | Biểu diễn trực tiếp nghiệp vụ, dễ kiểm tra một B/lô | 2026-11-26 | Tuan-11 (cần bổ sung) |
| 2 | Quá hạn bất thường xử lý tự động thế nào? | Tự động; khóa batch; cảnh báo + Admin xử lý | Cảnh báo + Admin xử lý; mặc định quy trình hoàn thành | Không tự thay đổi kết quả nghiệp vụ; vẫn có nhắc email trước hạn | 2026-11-26 | Tuan-11 (cần bổ sung) |
| 3 | Audit đổi hạn ở đâu? | Batch; item; cả hai | Batch, `item_id = null` | Đủ truy vết thay đổi chung, tránh log nhân bản | 2026-11-26 | Tuan-11 (cần bổ sung) |
| 4 | Import một phần? | `PARTIALLY_IMPORTED`; all-or-nothing; DONE + metadata | `PARTIALLY_IMPORTED` | Cho phép import item hợp lệ nhưng không che giấu phần chưa hoàn tất | 2026-11-26 | Tuan-11 (cần bổ sung) |
| 5 | `CONFIRM_ALL` scope? | Batch + GV B; toàn bộ batch; bỏ bulk | Batch đang mở + GV B hiện tại + `FIRST_APPROVED` | Giới hạn blast radius và đúng phân công | 2026-11-26 | Tuan-11 (cần bổ sung) |
| 6 | Comment khi loại? | Q1 cũ optional; bắt buộc khi loại; reason enum riêng | Ghi đè Q1: Reject/Remove/soft reject bắt buộc comment; Approve/Confirm optional | Cần giải thích lý do loại, nhưng không tăng thao tác ở approve/confirm | 2026-11-26 | Tuan-11 (cần bổ sung) |
| 7 | Quyền sửa của A? | Chỉ DRAFT; tới trước B; luôn sửa | Chỉ `DRAFT` được giao | Bảo toàn audit và không sửa câu đã quyết định | 2026-11-26 | Tuan-11 (cần bổ sung) |
| 8 | Route làm bài? | Route Q6 roundId; sessionId; cả hai | Giữ Q6 roundId/current-session | Không lộ sessionId trước khi hoàn thành | 2026-11-26 | Tuan-11 (cần bổ sung) |
| 9 | Package cũ? | Alias; deprecated; loại hoàn toàn | Loại khỏi tài liệu/code chính thức, giữ lịch sử/archive | Tránh hai mô hình nghiệp vụ cùng tồn tại | 2026-11-26 | Tuan-11 (cần bổ sung) |
| 10 | Item bị loại có giao lại/reset không? | Reset + giao lại; giao lại không reset; cấm giao lại mọi item | `REJECTED`/`REMOVE` là kết thúc, không giao lại/không reset; chỉ item chưa bị loại mới có thể giao lại | Giữ trạng thái một chiều và tránh sửa câu đã loại | 2026-11-26 | Tuan-11 (cần bổ sung) |
| 11 | Phạm vi giao lại khi A đã duyệt? | Chỉ đổi A cho DRAFT; đổi A cả FIRST_APPROVED; đổi B chung toàn lô | Chỉ đổi GV A cho câu DRAFT; giữ nguyên B và kết quả đã duyệt | Tránh thay người hoặc kết quả của quyết định đã hoàn thành | 2026-11-26 | Tuan-11 |

## 4. Kế hoạch test

- Unit: state transition Item, policy A edit, comment validation, B visibility, batch confirmer invariant, `CONFIRM_ALL` filter, deadline calculation, `UPDATE_DUE_DATE` event, final import eligibility.
- Integration/API: assign batch, approve one item → B inbox, confirm-all transaction, deadline update and reminder replacement, final check/import partial, RBAC/ownership exam route.
- Edge cases:
  - Reject/Remove không có comment → 422.
  - Approve/Confirm không có comment → pass.
  - CONFIRM_ALL không chạm batch khác hoặc item không thuộc B.
  - Item REJECTED/REMOVE không thể assign lại hoặc reset.
  - Item chưa bị loại có thể reassign theo policy.
  - Quá hạn chỉ cảnh báo; không tự import/reject/reassign.
  - `PARTIALLY_IMPORTED` không được hiển thị như `DONE`.
  - Hai request CONFIRM_ALL đồng thời.
  - Admin đổi hạn ghi một audit cấp batch.
  - Student route không lộ session của student khác; Admin không làm/tiếp tục bài thi.
- Documentation checks: tìm sạch thuật ngữ package trong bản chính thức; SRS MD/DOCX, UC, UML, SD, UI, OpenAPI dùng cùng trạng thái và tên.

## 5. Trạng thái

- [x] Đang lên kế hoạch — các quyết định chính đã hỏi/chốt ngày 26/11/2026.
- [x] Đang code
- [ ] Test pass
- [ ] Đã merge — commit/PR:
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` (sau khi hoàn tất phiên)
- [ ] Đã nhắc trong `tracking/weekly-log/Tuan-11.md`

> Trước khi sửa bản chuẩn/code, cần cập nhật DECISIONS_LOG và weekly-log; các thay đổi ảnh hưởng schema/API phải được review chéo giữa hai thành viên.

## 6. Tiến độ bổ sung 26/11/2026

- Đã sửa hộp việc B và xác nhận hàng loạt dùng `ItemBatch.confirmerId`; thêm kiểm thử audit cấp lô và comment khi loại.
- Người dùng chọn trường `reason` **bắt buộc** cho request đổi hạn. Backend ghi audit cấp lô và đặt lại cờ nhắc; frontend đã bổ sung ô lý do. Cần đồng bộ OpenAPI và tài liệu chuẩn.
- Bổ sung comment bắt buộc khi Admin loại cờ mềm, hiển thị B từ lô và giới hạn thao tác phiên thi cho STUDENT.
- Kiểm tra cục bộ: backend typecheck đạt; 60 test application item-generation và session IDOR đạt; frontend typecheck và một test chi tiết lô đạt. Chưa kiểm thử tích hợp PostgreSQL/Redis, email thực hay trình duyệt.
- **Còn nợ quan trọng:** đã thêm `PARTIALLY_IMPORTED`, import câu đủ điều kiện và test trường hợp còn cờ mềm; cần kiểm chứng các trạng thái/ca đồng thời và khả năng xử lý phần còn lại. Còn rà giao lại, reminder, API/OpenAPI, route thi, frontend và toàn bộ tài liệu/Word/UML/ảnh theo bàn giao. Chưa xác nhận migration trên PostgreSQL thật.
- Cần bổ sung DECISIONS_LOG, weekly-log và đồng bộ SRS/UC/diagram sau khi phần triển khai ổn định; chưa có review chéo.
- Đã bổ sung API và giao diện giao lại toàn bộ câu DRAFT của một GV A trong lô cho GV A khác theo lựa chọn của người dùng; giữ hạn hiện có và B chung, đổi hạn riêng khi cần. Audit `REASSIGN` cho từng câu, đặt lại cờ thông báo/nhắc cho A mới. Unit test BE/FE liên quan đạt; chưa thử PostgreSQL đồng thời hay trình duyệt.

## 7. Kiểm chứng tiếp theo ngày 26/11/2026

- Đã áp dụng đủ chín migration trên PostgreSQL 16 riêng, gồm `pg_trgm` được bổ sung sau khi thử import phát hiện thiếu hàm `similarity`; so sánh schema Prisma với DB không có chênh lệch.
- Backfill GV B cũ: một B được chuyển đúng; lô `IN_REVIEW` có nhiều B khiến migration dừng thay vì tự chọn. Đã kiểm trực tiếp trên hai cơ sở dữ liệu giả lập.
- Test tích hợp PostgreSQL `test/q1q8-postgres.e2e-spec.ts`: giao/duyệt/xác nhận, B thấy ngay, giao lại DRAFT, audit đổi hạn, hai `CONFIRM_ALL` đồng thời và import một phần rồi hoàn tất đều đạt. Chạy với `Q1Q8_TEST_DATABASE_URL` trỏ tới DB thử nghiệm đã migrate; không dùng DB thật.
- Toàn bộ test cục bộ gần nhất: BE 370 và FE 252; chưa thử SMTP/Redis, browser, staging hoặc review chéo. Các phần DOCX, OpenAPI và nội dung tài liệu còn sót tiếp tục là nợ đồng bộ.

## Bổ sung quyết định 27/11 — cần triển khai

- Nguồn ghi nhận: `decisions/20261127_BO_SUNG_Q1_Q8_VONG_DOI_LO_VA_API.md`; supersede phần trái ở kế hoạch lịch sử này. Bổ sung thay B/cancel-pending, chỉ import khi hết chờ A/B, FAILED khi lô rỗng do lỗi, quyết lại cờ sau C3 stale, khóa quyền B cũ, transactional outbox và giữ batchRevision.
- Cần đồng bộ SRS/Word/UC/Class/Sequence/UI/OpenAPI/shared-types và test HTTP, PostgreSQL đồng thời, C3 stale và thông báo; chưa triển khai hoặc review chéo. Không phát hành tag/đổi dependency nếu chưa yêu cầu riêng.
