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
