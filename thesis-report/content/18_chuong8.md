# CHƯƠNG 8. THỰC NGHIỆM VỚI NGƯỜI DÙNG VÀ CẢI TIẾN
Chương này trình bày thiết kế thực nghiệm với người dùng thật, hiện trạng thực hiện và các cải tiến sản phẩm qua các vòng kiểm thử nội bộ trên Staging. Cần nói rõ ngay từ đầu: **đến ngày 12/12/2026, nhóm chưa tổ chức được vòng thực nghiệm nào với người dùng ngoài nhóm**. Số người dùng thật tham gia đánh giá khả năng sử dụng (SUS) là 0. Các số liệu "trước – sau" ở Mục 8.3 là kết quả của hai đợt nghiệm thu do chính hai thành viên thực hiện, không phải phản hồi của người dùng cuối.

## 8.1. THIẾT KẾ THỰC NGHIỆM
Thực nghiệm được thiết kế để trả lời ba câu hỏi: (1) sinh viên có hoàn thành được bài thi thích ứng mà không cần hướng dẫn trực tiếp không; (2) mức độ dễ sử dụng của hệ thống theo thang SUS [4] là bao nhiêu; (3) giảng viên có hoàn thành được quy trình duyệt hai vòng và đọc được báo cáo thống kê không. Thiết kế dự kiến như sau:
- **Đối tượng:** ít nhất 10 sinh viên năm nhất hoặc năm hai (chưa tham gia phát triển) và 2 giảng viên đóng vai GV A, GV B; tài khoản do Admin tạo, dữ liệu kết quả dùng tên giả khi đưa vào báo cáo.
- **Nhiệm vụ:** sinh viên đăng nhập lần đầu, đổi mật khẩu, làm một bài thi trong kỳ thi thử, xem kết quả và lời giải; giảng viên duyệt và xác nhận một lô 10 câu, xem báo cáo kỳ thi và xuất CSV.
- **Đo lường:** tỉ lệ hoàn thành nhiệm vụ; thời gian hoàn thành; số câu và lý do dừng của mỗi phiên (lấy từ CSDL); điểm SUS 10 câu thang Likert 5 mức; câu hỏi mở về điểm khó dùng.
- **Ngưỡng mong đợi:** tỉ lệ hoàn thành ≥ 90%, SUS trung bình ≥ 68 (mức trung bình chung của thang đo), không có lỗi mức Critical phát sinh.
- **Quy trình cải tiến:** gom phản hồi vòng 1 thành lỗi và đề xuất trên `0.docs`, sửa theo quy trình Mục 6.5, rồi đo lại ở vòng 2 với nhóm người dùng khác.

Kế hoạch này gắn với cổng G7 trong hướng dẫn tracking của nhóm (thực nghiệm người dùng thật nên xong trước Tuần 10 để kịp đo lại vòng 2). Nhóm đã không đáp ứng được mốc này: vòng 1 chưa được tổ chức trước thời điểm nộp báo cáo.

## 8.2. KẾT QUẢ VÒNG 1 VÀ CÁC CẢI TIẾN
Vì chưa có vòng thực nghiệm với người dùng thật, mục này không có số liệu SUS, tỉ lệ hoàn thành hay thời gian thao tác của người dùng. Nhóm không suy diễn hay ước lượng các con số này.

PLACEHOLDER: CẦN BỔ SUNG MINH CHỨNG THẬT – kết quả thực nghiệm vòng 1 với người dùng thật: danh sách người tham gia (ẩn danh), phiếu SUS, tỉ lệ hoàn thành, thời gian, phản hồi mở

Trong khi chờ thực nghiệm, sản phẩm đã được cải tiến qua vòng UAT nội bộ trên Staging, do hai thành viên đóng vai ba người dùng theo 101 ca kiểm thử. Các cải tiến có nguồn gốc rõ ràng từ lỗi hoặc quan sát trong UAT gồm:
- **Trung thực trên giao diện:** gỡ khung "ghi chú sư phạm" chỉ lưu tạm trên trình duyệt (`DG-01`); bỏ các giá trị dự phòng bịa như `0`, `0.35`, `'B1'` trên trang kết quả, thay bằng "Chưa có" khi thiếu dữ liệu; sửa chỗ còn ghi cứng "SE < 0.35" (DEF-024).
- **Luồng hết giờ:** phiên dưới 8 câu quá hạn được đưa về trang chủ với thông báo bỏ dở thay vì báo lỗi 400 ở trang kết quả (DEF-022, `Q-03`).
- **Duyệt câu hỏi:** chặn lưu khi GV A sửa thành câu trùng (DEF-021, `BR-27`); hiển thị kết quả kiểm định bằng tiếng Việt thay vì mã kỹ thuật thô (DEF-029); Admin thêm lẻ được thí sinh vào kỳ Bản nháp (DEF-028).
- **Thuật toán:** bổ sung điều kiện SE đi ngang cho Outlier Early Stop để không dừng sớm sai thí sinh yếu (DEF-026).
- **Báo cáo:** mỗi sinh viên chỉ được tính một hồ sơ mới nhất trong phân phối CEFR và thống kê lỗi (`Q-06`); nhãn `Pre-A1` thống nhất giữa giao diện, CSV và JSON EduZ (`Q-05`).

## 8.3. KẾT QUẢ ĐO LẠI VÀ SO SÁNH TRƯỚC – SAU
Bảng 8.1 so sánh trạng thái của sản phẩm giữa đợt nghiệm thu nội bộ thứ nhất (30/11–11/12/2026, báo cáo nghiệm thu v1.2) và đợt nghiệm thu cuối (12/12/2026, v2.0). Đây là so sánh kỹ thuật do nhóm tự đo, không thay thế được thực nghiệm với người dùng.

TABLE: Bảng 8.1. So sánh kết quả trước và sau cải tiến (nghiệm thu nội bộ) {w=3.6/5.6/5.0/1.8, font=10.5}
| Hạng mục | Trước (30/11–11/12) | Sau (12/12) | Ghi chú |
| Hoàn thiện chức năng (C2) | Bị chặn: 7 ca hồi quy chưa thực thi, còn lỗi mở | Đạt: luồng đầu–cuối thông suốt, 11/11 lỗi Verified | (1) |
| UAT | 101 ca; 7 ca hồi quy chưa thực thi | 101 ca: 99 Pass, 2 Suspended | (1) |
| Kiểm thử đơn vị BE / FE | 529 / 345 (10/12) | 771 / 380 | (1) |
| Độ phủ dòng lệnh BE | 79,70% (11/12) | 80,11% | |
| LCP `/student/dashboard` (M1) | 19.040 ms do nghẽn mạng IPv6/Cloudflare | 1.159 ms | (2) |
| Độ trễ API CAT (M2) | Chưa đo được (chưa có kỳ thi mở) | p95 176–241 ms | |
| Ngân hàng câu hỏi (C3) | 601 câu (11/12) | 611 câu | (3) |
| Sinh lô AI (M9) và kiểm định (M10) | Bị chặn: chưa chạy lô thật | Trung vị 7,39 s; 91,67% đạt C1 | |
| Số câu TB đến khi dừng (M6) | 17,29–17,64 câu (mô phỏng trước khi chốt) | 17,91 câu (mô phỏng); 13,80 câu (5 phiên thật) | |
NOTE: (1) Do bổ sung kiểm thử hồi quy và sửa lỗi; (2) chênh lệch chủ yếu do điều kiện mạng lúc đo, không phải do tối ưu mã; (3) thêm 10 câu từ lô AI đi qua đủ hai vòng duyệt. Nguồn: `_ARCHIVE_20261212/BAO_CAO_NGHIEM_THU_CAM_KET_v1.2.md` và `testing/BAO_CAO_NGHIEM_THU_CAM_KET.md` v2.0.

Ba điểm cần lưu ý khi đọc Bảng 8.1. Thứ nhất, cải thiện LCP của trang chủ sinh viên chủ yếu đến từ điều kiện mạng lúc đo, không nên xem là kết quả tối ưu hóa. Thứ hai, số câu trung bình tăng nhẹ từ 17,29–17,64 lên 17,91 vì số liệu sau được đo bằng script mô phỏng R-09 với cấu hình cuối, không phải cùng một thí nghiệm. Thứ ba, các cải tiến ở Mục 8.2 chưa được người dùng thật xác nhận là dễ dùng hơn; đây là phần việc ưu tiên đầu tiên trước buổi bảo vệ.
