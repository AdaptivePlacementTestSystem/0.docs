# Kế hoạch giao diện quản lý kỳ thi

- F-19, UCADM15–17; phạm vi TL. Ngày 2026-11-22.
- Tham chiếu SRS 9b.5, BR-07/08, schema ExamRound; SD_07; use case AdaptivePlacementTest.
- Áp dụng giao diện S21 và danh sách trong khu Admin hiện có; không thay schema, API, shared-types. Các trường mã, ghi chú và ngân hàng trong mẫu không thuộc ExamRound.
- Backend hiện chưa có API danh sách/tạo kỳ quản trị: hiển thị rõ chưa khả dụng; không giả lập lưu hoặc số liệu.
- Kiểm tra: typecheck, lint các file thay đổi; đối chiếu thông báo và điều kiện thời gian. BR-08 sau công bố đang chờ xác nhận.

## Bổ sung 2026-11-22: dữ liệu thực
- Thực hiện POST/GET `/exam-rounds` theo SRS X và S20/S21; ADMIN, lưu DRAFT; tên, opensAt, closesAt, durationMinutes; kiểm tra thời lượng không vượt khung mở theo đặc tả UI. Danh sách trả số thí sinh và trạng thái hiệu lực, không sửa schema.
- Kiểm tra: test tạo/list, điều kiện thời gian, quyền controller; FE gọi API qua BFF, không dùng số liệu demo. Import và công bố thuộc S22/S23 chưa triển khai nên điều hướng về danh sách sau khi tạo.

## Quyết định BR-08 ngày 27/11/2026

Người dùng chốt sau công bố chỉ sửa opensAt/closesAt, không sửa tên. Khi hiệu lực SCHEDULED, trước lúc mở, cho sửa cả hai, giữ opensAt < closesAt và cửa sổ đủ durationMinutes. Khi OPEN chỉ kéo dài closesAt, không sửa opensAt; CLOSED không sửa; DRAFT giữ quy tắc hiện hành. Không thay expiresAt của phiên đã bắt đầu. Tránh OPEN quay lại SCHEDULED và tránh rút ngắn kỳ dưới hạn phiên đang chạy. Điều kiện thời điểm publish và biên thời điểm mới khi SCHEDULED chưa được quyết định, cần xác nhận trước phần phụ thuộc. Cần đồng bộ SRS, UC, diagram, API và UI; chưa có bằng chứng code/test.

### Điều kiện thời gian bổ sung 27/11/2026

Người dùng chốt: công bố chỉ khi opensAt còn ở tương lai; khi sửa kỳ SCHEDULED, opensAt mới cũng phải còn ở tương lai. Giữ điều kiện có ít nhất một thí sinh theo SRS. Cần test biên đúng thời điểm và cạnh tranh cùng thay đổi.

### BR-12 chốt 27/11/2026

Đóng thủ công chặn phiên bắt đầu mới; phiên đang chạy tiếp tục đến expiresAt đã cấp. Cần test trạng thái và cạnh tranh đóng/bắt đầu, không sửa hạn phiên.

## Cập nhật 16/12/2026 — Nới lỏng BR-08 khi công bố kỳ nháp, sửa `errorMessage()` và thêm nhiều MSSV (`A1`, `A2`)

### 1. Truy vết SRS & Phạm vi
- **SRS v3.0:** Mục `IX` (`F-19`), `IXb` (`9b.5` Máy trạng thái kỳ thi, `BR-08`), Mục `X` (`POST /api/v1/exam-rounds/:id/participants/bulk`); đồng bộ `SRS_TLCN_v3.0.docx`, `20261016_MoHinhHoaYeuCau.docx` (`UCADM15`, `UCADM16`), `SD_07_ImportDanhSachThi.xml/.png` và 2 tài liệu `design/ui/`.
- **Quyết định liên quan:** `DECISIONS_LOG.md` mục `2026-12-16` (`A1`, `A2`), `backend#34` (`8686f98`), `frontend#32` (`a2f7991`).

### 2. Thiết kế & Tổ chức mã nguồn
- **Backend (`exam-round`):**
  - `AdminExamRoundsUseCase.publish(id)`: tách riêng kiểm tra `DRAFT` và `closesAt <= now`; nếu `opensAt <= now < closesAt` thì chuyển sang `ExamRoundStatus.OPEN`, ngược lại sang `ExamRoundStatus.SCHEDULED`. Rút helper riêng `lockOpenRoundForRoster()` dùng chung cho `addParticipant`, `addParticipantsBulk`, `removeParticipant` để tránh lặp logic khóa dòng và kiểm tra kỳ `CLOSED`.
  - `AddParticipantsBulkDto` + `AdminExamRoundsUseCase.addParticipantsBulk(roundId, dto)` + `POST /api/v1/exam-rounds/:id/participants/bulk`: chạy trong 1 transaction PostgreSQL, nhận tối đa 200 MSSV (`string[]`), khử trùng giữ thứ tự, thực hiện thêm từng phần (`createMany`) và trả về `{ added, alreadyInRound, notFound }`. Giữ nguyên endpoint đơn lẻ `POST /api/v1/exam-rounds/:id/participants` để bảo toàn tương thích ngược OpenAPI.
- **Frontend (`admin-exam-rounds` & `lib/api`):**
  - `src/lib/api/error-message.ts`: ưu tiên thông điệp cụ thể từ backend cho `VALIDATION_FAILED`, `CONFLICT`, `NOT_FOUND` (lọc thông điệp chung/kỹ thuật), giữ nguyên `vi.errors.FORBIDDEN` cho `403`.
  - `src/features/admin-exam-rounds/parse-student-codes.ts`: hàm thuần `parseStudentCodes()` tách MSSV theo dấu `,` hoặc xuống dòng, cắt khoảng trắng, bỏ rỗng và khử trùng giữ nguyên thứ tự; không phụ thuộc UI.
  - `src/features/admin-exam-rounds/exam-round-detail-view.tsx`: hộp thoại "Thêm thí sinh" dùng `<textarea>` gọi `addParticipantsBulk`, hiển thị tổng hợp kết quả từng phần và xác nhận rõ khi công bố kỳ nháp đã qua `opensAt` sẽ mở ngay.

### 3. Kế hoạch kiểm thử
- **Backend:** Unit test cho `publish()` (`SCHEDULED` vs `OPEN` vs `closesAt <= now`), `addParticipantsBulk()` (partial success, all-error không gọi `createMany`, whitespace, `CLOSED`, `NotFound`), controller `@Roles(ADMIN)` + DTO bounds (`1..200`, `1..50` ký tự), và `check-openapi-breaking.cjs`.
- **Frontend:** Unit test cho `errorMessage()` (`CONFLICT`/`NOT_FOUND` cụ thể vs chung, `FORBIDDEN`), `proxy-policy` (`/participants/bulk`), `ExamRoundDetailView` (thêm 1 mã, thêm nhiều mã ngăn cách dấu `,`, partial success, all-failed, vượt ngưỡng 200/50 ký tự, publish khi quá `opensAt`), cùng `check-api-types.cjs`, `lint`, `typecheck`, `dup`, `build`.
