# CHƯƠNG 9. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN
## 9.1. KẾT QUẢ ĐẠT ĐƯỢC
Đề tài đã xây dựng và vận hành trên Staging một hệ thống kiểm tra xếp lớp tiếng Anh thích ứng CAT–Rasch gồm năm phân hệ cam kết, với 14 mô-đun máy chủ, 43 trang giao diện và ngân hàng 611 câu `FINAL_APPROVED`. Bảng 9.1 đối chiếu bảy KPI nghiệp vụ ở Mục 1.5 với kết quả đo. Trong 16 chỉ số cam kết (C1–C5, M1–M11), 13 chỉ số đạt và 3 chỉ số đạt một phần (C5, M3, M5); không có chỉ số nào không đạt.

TABLE: Bảng 9.1. Kết quả KPI nghiệp vụ so với mục tiêu {w=1.2/4.4/3.0/5.6/1.8, font=10.5}
| Mã | KPI | Mục tiêu | Kết quả | Đánh giá |
| K1 | Số câu trung bình của một bài thi | ≤ 20 câu | 17,91 câu (mô phỏng N = 200); 13,80 câu (5 phiên thật) | Đạt |
| K2 | Tỉ lệ phiên dừng do đạt độ chính xác | ≥ 85% | 98,5% (mô phỏng); 4/5 phiên thật | Đạt |
| K3 | Thời gian trả kết quả | p95 < 500 ms | Hồ sơ p95 251,46 ms; kết quả p95 116,99 ms | Đạt |
| K4 | Tỉ lệ câu có lời giải | 100% | 611/611 câu | Đạt |
| K5 | Quy mô ngân hàng câu hỏi | ≥ 250 câu | 611 câu, phủ đủ 6 bậc CEFR | Đạt (xem `OBS-03`) |
| K6 | Thời gian sinh lô 10 câu | ≤ 30 s | Trung vị 7,39 s; lâu nhất 21,97 s (4 lô) | Đạt |
| K7 | Tỉ lệ câu AI đạt kiểm định | ≥ 80% | 55/60 = 91,67% | Đạt |
NOTE: Nguồn: `testing/BAO_CAO_NGHIEM_THU_CAM_KET.md` v2.0 (12/12/2026). Số phiên thật còn ít (5 phiên, do thành viên thực hiện) nên K1, K2 trên phiên thật chỉ có giá trị minh họa.

So với hiện trạng ở Mục 1.3, số câu của bài thi giảm từ mức "trên 30 câu" mà 70% sinh viên được khảo sát phản ánh xuống dưới 18 câu, và kết quả được trả ngay sau khi nộp câu cuối. Tuy vậy, các con số này chưa được kiểm chứng trên người dùng thật; Mục 9.3 nêu rõ giới hạn này.

## 9.2. ĐÓNG GÓP VÀ KẾT QUẢ NỔI BẬT
Về **học thuật**, đề tài phân tích định lượng ràng buộc giữa mô hình Rasch 1PL với lượng thông tin tối đa 0,25 mỗi câu và ngưỡng dừng SE: ở 25 câu, cận dưới lý thuyết của SE là khoảng 0,37, nên ngưỡng 0,35 gốc không thể đạt được trong giới hạn bài thi. Phân tích này, cùng mô phỏng N = 200, là cơ sở của quyết định `DC-46` nâng ngưỡng lên 0,45 thay vì tăng số câu tối đa. Đề tài cũng làm rõ lựa chọn EAP trên lưới đều 41 điểm với prior N(0, 1), giúp ước lượng không phân kỳ khi thí sinh trả lời đúng hoặc sai toàn bộ.

Về **kỹ thuật**, đóng góp chính là quy trình sản xuất ngân hàng câu hỏi bằng AI có kiểm soát: kiểm định tự động ba tầng (định dạng, trùng lặp theo dấu vân tay, trigram và embedding, kiểm đáp án độc lập bằng một mô hình khác), hai vòng duyệt của giảng viên với nhật ký kiểm toán và trần chi phí cho mỗi lô. Phía vận hành phiên thi, cơ chế ghi PostgreSQL trước Redis, khôi phục trạng thái khi mất bộ đệm và khóa phân tán cho việc chọn câu giải quyết được các trường hợp biên phổ biến của thi trực tuyến.

Về **quy trình**, nhóm duy trì hệ thống tracking theo rubric: 80/80 PR có review chéo, nhật ký 388 lần dùng AI kèm 31 lỗi AI được ghi nhận, pipeline CI chặn lỗi trước khi hợp nhất, 101 ca UAT truy vết đến tiêu chí chấp nhận.

## 9.3. HẠN CHẾ
Các hạn chế dưới đây được nêu đầy đủ để người đọc đánh giá đúng mức độ tin cậy của kết quả:
- **Chưa hiệu chỉnh tham số câu hỏi.** Độ khó `irt_b` của câu hỏi được gán từ bậc CEFR ước lượng, chưa ước lượng từ dữ liệu trả lời thật. Ngưỡng SE 0,45, θ₀ = −0,5 và các ngưỡng kiểm định trùng lặp 0,85/0,65/0,90 vì vậy là giá trị đặt trước, chưa được hiệu chỉnh.
- **Chưa có thực nghiệm người dùng thật.** Không có số liệu SUS, tỉ lệ hoàn thành hay phản hồi của sinh viên, giảng viên ngoài nhóm (Chương 8).
- **Khảo sát hiện trạng chỉ một nhóm.** Khảo sát Mục 1.3 chỉ gồm 36 sinh viên; chưa khảo sát giảng viên hoặc bộ phận khảo thí.
- **Dữ liệu ngân hàng còn lỗi.** 34 câu dữ liệu giả có phương án lộ đáp án vẫn ở trạng thái `FINAL_APPROVED` (`OBS-03`); cần gỡ trước khi dùng cho kỳ thi thật.
- **Vận hành chưa đủ minh chứng.** Uptime 72 giờ (M5) chưa đo đủ; quay lui thủ công chưa chạy thật; chưa có kiểm thử tải.
- **Hồ sơ chưa đủ xác nhận.** Bản cam kết (G1) và các báo cáo tuần (G2) chưa có chữ ký hoặc xác nhận của giảng viên hướng dẫn; tên đề tài trong hai tệp SRS `.docx` Final chưa được cập nhật (C5).
- **Tài liệu thiết kế còn lệch.** Sơ đồ ca sử dụng chưa cập nhật theo quyết định duyệt từng câu ngày 03/11 (Mục 3.3.1, Bảng 4.2).
- **Nhật ký AI chưa đầy đủ.** Nhiều dòng thiếu tên thành viên hoặc mã commit liên quan.

## 9.4. HƯỚNG PHÁT TRIỂN
Các hướng sau đã được đánh dấu `[KL]` trong SRS và thiết kế, và đã có điểm mở rộng trong mã ở mức giao diện (interface) hoặc cấu hình. Chúng **chưa được triển khai** trong Tiểu luận:
- **Hiệu chỉnh và mô hình 2PL.** Thu dữ liệu trả lời thật, ước lượng tham số bằng py-irt hoặc catR chạy ngoài luồng xử lý yêu cầu; chuyển sang 2PL để lượng thông tin mỗi câu lớn hơn, cho phép ngưỡng SE 0,35 như mục tiêu ban đầu.
- **Kỹ năng Viết.** Bổ sung kỹ năng `WRITING` với chấm điểm có hỗ trợ của AI và giảng viên.
- **Kiểm soát lộ đề.** Thay chọn ngẫu nhiên Top-5 bằng phương pháp Sympson–Hetter [18] khi ngân hàng đủ lớn.
- **Tích hợp và mở rộng hạ tầng.** Đăng nhập một lần với EduZ, làm mới và thu hồi token, nhiều trường dùng chung (multi-tenant), hàng đợi BullMQ thay hàng đợi trên PostgreSQL, triển khai Production sau Nginx.

Trước các hướng trên, việc cần làm ngay là tổ chức thực nghiệm vòng 1 với người dùng thật, gỡ 34 câu dữ liệu giả, đo uptime 72 giờ và hoàn tất xác nhận của giảng viên hướng dẫn.
