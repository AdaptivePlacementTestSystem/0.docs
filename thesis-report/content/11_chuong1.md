# CHƯƠNG 1. ĐỀ CƯƠNG ĐỀ TÀI
Chương này trình bày lại đề cương của đề tài và bản cam kết sản phẩm cuối cùng cùng bộ chỉ số đánh giá mà nhóm đã chốt. Nội dung gồm bối cảnh và nhu cầu thực tế, phân tích các giải pháp hiện có, mục tiêu và chỉ số hiệu quả trọng yếu (Key Performance Indicator – KPI), ranh giới phạm vi giữa Tiểu luận chuyên ngành và Khóa luận tốt nghiệp, phương pháp thực hiện, kế hoạch, phân công và các thay đổi so với đề cương trong quá trình làm. Các chương sau được đối chiếu với những cam kết nêu tại đây.

## 1.1. THÔNG TIN CHUNG CỦA ĐỀ TÀI
Thông tin chung của đề tài theo phiếu đăng ký được tóm tắt trong Bảng 1.1. Tên đề tài trong toàn bộ hồ sơ được thống nhất theo phiếu đăng ký từ ngày 12/12/2026; tên gọi kỹ thuật nội bộ của sản phẩm là *Adaptive Placement Test* (APT).

TABLE: Bảng 1.1. Thông tin chung của đề tài {w=4.5/11.5}
| Mục | Nội dung |
| Tên đề tài | Xây dựng hệ thống chẩn đoán năng lực ngôn ngữ toàn diện cho sinh viên tích hợp trí tuệ nhân tạo tự thích ứng |
| Tên sản phẩm | Adaptive Placement Test System – hệ thống kiểm tra xếp lớp tiếng Anh thích ứng CAT–Rasch |
| Loại đề tài | Tiểu luận chuyên ngành Công nghệ Thông tin – đề tài ứng dụng, sản phẩm là phần mềm web |
| Sinh viên thực hiện | Huỳnh Hoài Phương – 23110289; Phạm Trần Thiên Đăng – 23110203 |
| Giảng viên hướng dẫn | TS. Mai Anh Thơ |
| Đơn vị | Bộ môn Công nghệ Phần mềm, Khoa Công nghệ Thông tin, Trường Đại học Công nghệ Kỹ thuật TP. Hồ Chí Minh |
| Thời gian thực hiện | 15 tuần, từ 09/09/2026 đến 18/01/2027 (theo đề cương) |
| Kho mã nguồn | Tổ chức GitHub `AdaptivePlacementTestSystem`: `backend`, `frontend`, `shared-types`, `0.docs` |
| Môi trường vận hành | Staging HTTPS công khai qua Cloudflare Tunnel |
NOTE: Nguồn: phiếu đăng ký đề tài; `tracking/COMMITMENT_BASELINE.md` Mục 1.

## 1.2. BỐI CẢNH VÀ TÍNH CẤP THIẾT
Tại phần lớn các trường cao đẳng và đại học, sinh viên năm nhất phải làm bài kiểm tra tiếng Anh đầu vào để được xếp lớp theo trình độ hoặc để xác định mức độ đáp ứng chuẩn đầu vào của chương trình. Trình độ của tân sinh viên phân hóa rất rộng, từ dưới mức A1 đến B2 hoặc cao hơn theo Khung tham chiếu trình độ ngôn ngữ chung châu Âu (Common European Framework of Reference for Languages – CEFR) [5]. Trong khi đó, hình thức kiểm tra phổ biến vẫn là đề tuyến tính cố định (*fixed-form test*) khoảng 40–50 câu trắc nghiệm, tổ chức trên giấy hoặc trên phần mềm thi trực tuyến.

Hình thức đề cố định có bốn hạn chế cố hữu. Thứ nhất, mọi thí sinh làm cùng một tập câu hỏi nên thí sinh yếu gặp nhiều câu quá khó, thí sinh giỏi mất thời gian ở các câu quá dễ; các câu nằm xa năng lực thí sinh hầu như không mang thêm thông tin đo lường, dẫn tới hiệu ứng trần và hiệu ứng sàn ở hai biên năng lực. Thứ hai, kết quả chỉ là điểm thô, không có sai số chuẩn của từng thí sinh nên không biết kết quả tin cậy đến đâu. Thứ ba, các ca thi nối tiếp nhau với cùng bộ đề dễ dẫn đến lộ đề. Thứ tư, đầu ra không đủ thông tin chẩn đoán: người học không biết mình yếu ở kỹ năng hay chủ điểm nào, giảng viên không có hồ sơ năng lực để cá nhân hóa giảng dạy.

Lý thuyết ứng đáp câu hỏi (Item Response Theory – IRT) và phương pháp kiểm tra thích ứng trên máy tính (Computerized Adaptive Testing – CAT) giải quyết trực tiếp các hạn chế trên: năng lực được ước lượng lại sau mỗi câu trả lời và câu kế tiếp được chọn sát năng lực hiện tại, nhờ đó rút ngắn bài thi mà vẫn giữ độ chính xác [20], [22]. Tuy nhiên, CAT đòi hỏi một ngân hàng câu hỏi đủ lớn, phủ đều các mức độ khó và được kiểm duyệt chất lượng. Chi phí biên soạn và thẩm định ngân hàng này là rào cản lớn nhất đối với một trường đơn lẻ. Sự phát triển của mô hình ngôn ngữ lớn (Large Language Model – LLM) mở ra khả năng sinh câu hỏi và lời giải hàng loạt, nhưng câu do máy sinh có thể sai đáp án, trùng lặp hoặc lệch mức độ, nên bắt buộc phải có cơ chế kiểm định tự động kết hợp kiểm duyệt của con người (*human-in-the-loop*).

Từ bối cảnh đó, đề tài đặt bài toán: xây dựng một hệ thống kiểm tra xếp lớp thích ứng, rút ngắn bài thi xuống trung bình không quá 20 câu, trả kết quả tức thời theo sáu bậc CEFR kèm hồ sơ năng lực và lời giải từng câu, đồng thời có quy trình sản xuất ngân hàng câu hỏi bằng AI được kiểm định và duyệt hai vòng trước khi đưa vào thi.

## 1.3. KHẢO SÁT NHU CẦU VÀ CÁC BÊN LIÊN QUAN
Để có căn cứ thực tế, nhóm khảo sát trực tuyến 36 sinh viên cao đẳng, đại học bằng biểu mẫu Google Form phân nhánh (công cụ tạo biểu mẫu được lưu tại `tracking/survey/KHAO_SAT_TaoGoogleForm.gs`). Biểu mẫu tách hai luồng: 23 sinh viên (64%) đã từng thi tiếng Anh đầu vào trên phần mềm được hỏi về chất lượng kỹ thuật, cách chọn câu và mức độ hữu ích của kết quả; 13 sinh viên (36%) chưa từng thi trên phần mềm được hỏi về kỳ vọng đối với một hệ thống lý tưởng. Kết quả được tổng hợp bằng thống kê mô tả (tần suất, tỉ lệ) trong Bảng 1.2.

TABLE: Bảng 1.2. Tổng hợp khảo sát nhu cầu của sinh viên (N = 36) {w=3.4/7.4/2.6/2.6}
| Nhóm | Chỉ báo khảo sát | Kết quả | Hàm ý thiết kế |
| Toàn mẫu (N = 36) | Không biết trình độ bản thân theo CEFR | 10/36 (28%) | Cần quy đổi kết quả sang CEFR |
| Đã thi trên phần mềm (n = 23) | Hài lòng giao diện / đăng nhập / hướng dẫn | 83% / 78% / 74% | Thao tác không phải rào cản chính |
| Đã thi trên phần mềm | Đề cố định hoặc ngẫu nhiên cùng độ khó | 20/23 (87%) | Thiếu thích ứng |
| Đã thi trên phần mềm | Bài thi trên 30 câu / trên 45 phút | 16/23 (70%) / 11/23 (48%) | Cần rút ngắn bài thi |
| Đã thi trên phần mềm | Chưa tin kết quả phản ánh đúng trình độ | 10/23 (43%) | Cần sai số chuẩn, độ tin cậy |
| Đã thi trên phần mềm | Nghi ngờ đề bị biết trước | 13/23 (57%) | Cần chống lộ đề |
| Đã thi trên phần mềm | Mất kết nối / không khôi phục được bài | 10/23 (43%) / 5/23 (22%) | Cần phục hồi phiên thi |
| Đã thi trên phần mềm | Chỉ nhận điểm tổng / chờ kết quả từ 1 ngày | 14/23 (61%) / 14/23 (61%) | Cần kết quả tức thời, chẩn đoán |
| Đã thi trên phần mềm | Được xếp CEFR / xem giải thích / gợi ý học | 22% / 13% / 9% | Cần lời giải, gợi ý |
| Chưa thi trên phần mềm (n = 13) | Muốn gợi ý học tập dựa trên lỗi sai | 11/13 (85%) | Hồ sơ lỗi theo chủ điểm |
| Chưa thi trên phần mềm | Muốn bài ngắn hơn mà vẫn chính xác | 9/13 (69%) | Ủng hộ CAT |
| Chưa thi trên phần mềm | Tin lời giải AI nếu có giảng viên duyệt | 9/13 (69%) | Mô hình AI + giảng viên duyệt |
NOTE: Nguồn: kết quả khảo sát của nhóm; tệp phản hồi gốc (đã ẩn danh) đính kèm tại Phụ lục D.

Kết quả cho thấy ba nhóm vấn đề cùng một nguyên nhân gốc: bài thi không thích ứng theo năng lực và đầu ra dừng ở điểm tổng. Giao diện phần mềm thi được đánh giá tích cực (83% hài lòng), nên nhóm tập trung nguồn lực vào lõi đo lường thích ứng, cơ chế phục hồi phiên thi và quy trình kiểm định ngân hàng câu hỏi có AI hỗ trợ. Tỉ lệ 69% sinh viên chỉ tin lời giải AI khi có giảng viên duyệt là cơ sở trực tiếp cho quy trình duyệt hai vòng ở Chương 3.

Ngoài sinh viên, hệ thống có hai nhóm bên liên quan khác là giảng viên (dùng báo cáo thống kê và tham gia duyệt câu hỏi) và quản trị viên của trường (tổ chức kỳ thi, quản lý tài khoản và ngân hàng câu hỏi). Nhu cầu của hai nhóm này được nhóm suy ra từ đặc tả yêu cầu SRS v3.0 và các buổi trao đổi với GVHD, chưa có biên bản phỏng vấn riêng.

PLACEHOLDER: CẦN BỔ SUNG MINH CHỨNG THẬT – tệp phản hồi gốc của 36 phiếu khảo sát và biên bản phỏng vấn giảng viên/quản trị viên (nếu có) để đính kèm Phụ lục D

## 1.4. PHÂN TÍCH CÁC GIẢI PHÁP HIỆN CÓ
Nhóm so sánh bốn nhóm giải pháp đang được dùng cho bài toán xếp lớp với giải pháp đề xuất trên cùng một bộ tiêu chí: (1) thi giấy đề cố định; (2) biểu mẫu trực tuyến tĩnh như Google Forms hoặc Microsoft Forms; (3) hệ thống khảo thí thích ứng thương mại như Duolingo English Test, các bài thi của ETS hoặc Cambridge/Pearson; (4) hệ thống quản lý học tập mã nguồn mở có mô-đun Quiz như Moodle hoặc Canvas. Kết quả so sánh rút gọn được trình bày trong Bảng 1.3; bản phân tích đầy đủ mười tiêu chí lưu tại `requirements/SO_SANH_GIAI_PHAP_HIEN_CO.md`.

TABLE: Bảng 1.3. So sánh các giải pháp hiện có {w=2.6/2.4/2.4/2.8/2.6/3.2, font=11}
| Tiêu chí | Thi giấy | Biểu mẫu trực tuyến | CAT thương mại | LMS mở (Moodle Quiz) | Giải pháp đề xuất |
| Thích ứng IRT/CAT | Không | Không | Có (đóng kín) | Không có sẵn | Rasch 1PL + EAP + Top-5 |
| Số câu | 40–50 cố định | Cố định | Ngắn, thích ứng | Cố định | Tối đa 25, TB ≤ 20 |
| Sai số chuẩn từng thí sinh | Không | Không | Có | Không | Có, kèm mức tin cậy |
| Chống lộ đề | Kém | Kém | Rất tốt | Trung bình | Khá (Top-5 ngẫu nhiên) |
| Kiểm duyệt ngân hàng câu | Thủ công | Không | Do hãng | Có phân loại, không duyệt 2 vòng | Kiểm định AI + duyệt 2 vòng |
| Lời giải từng câu | Không | Phản hồi tĩnh | Ít | Phản hồi tĩnh | Có, sinh cùng câu hỏi |
| Chi phí vận hành | In ấn, nhân công | Gần 0 | Cao, tính theo lượt | Máy chủ LMS | Thấp, trần chi phí AI theo lô |
| Tự chủ dữ liệu | Có, rời rạc | Phụ thuộc nền tảng | Không | Có | Có |
| Xuất hồ sơ năng lực qua API | Không | CSV thủ công | Không theo chuẩn nội bộ | Cần plugin | JSON v1 qua API khóa |
NOTE: Nguồn: `requirements/SO_SANH_GIAI_PHAP_HIEN_CO.md`.

Không giải pháp hiện có nào đáp ứng đồng thời bốn yêu cầu của một trường đơn lẻ: thích ứng có sai số chuẩn, chi phí thấp và tự chủ dữ liệu, quy trình kiểm duyệt ngân hàng câu hỏi có vết, và đầu ra là hồ sơ năng lực có cấu trúc. Hệ thống thương mại đáp ứng tốt mặt đo lường nhưng đóng kín và tính phí theo lượt thi; LMS mã nguồn mở tự chủ được dữ liệu nhưng không có lõi IRT/CAT và quy trình duyệt câu hỏi hai vòng. Đề tài tập trung vào khoảng trống này. Đề tài không đặt mục tiêu vượt hệ thống thương mại về độ tin cậy tâm trắc, vì ngân hàng câu hỏi của đề tài chưa được hiệu chỉnh tham số bằng dữ liệu thi thật (xem Mục 9.3).

## 1.5. MỤC TIÊU VÀ KPI NGHIỆP VỤ
Mục tiêu tổng quát của đề tài là xây dựng và vận hành trên môi trường Staging một hệ thống kiểm tra xếp lớp tiếng Anh thích ứng CAT–Rasch cho hai kỹ năng Từ vựng và Ngữ pháp, rút ngắn bài thi, trả kết quả tức thời theo CEFR kèm hồ sơ năng lực, và có quy trình sinh, kiểm định, duyệt ngân hàng câu hỏi bằng AI có kiểm soát. Các mục tiêu cụ thể được lượng hóa thành bảy KPI nghiệp vụ trong Bảng 1.4; mỗi KPI ánh xạ tới một cam kết hoặc chỉ số đo lường ở Mục 1.8 và được báo cáo kết quả ở Chương 9.

TABLE: Bảng 1.4. KPI nghiệp vụ của đề tài {w=1.3/4.2/3.6/2.9/2.4/1.6}
| Mã | KPI | Cách đo | Hiện trạng | Mục tiêu | Liên kết |
| K1 | Số câu trung bình của một bài thi | Mô phỏng N = 200 và đếm câu trên phiên thật | 70% bài thi > 30 câu (khảo sát) | ≤ 20 câu, tối đa 25 | M6 |
| K2 | Tỉ lệ phiên dừng do đạt độ chính xác | % phiên dừng vì SE < 0,45 | Không đo được (điểm thô) | ≥ 85% | M7 |
| K3 | Thời gian trả kết quả sau khi nộp | p95 API hồ sơ, kết quả | 61% chờ ≥ 1 ngày | Tức thời, p95 < 500 ms | M11 |
| K4 | Tỉ lệ câu có lời giải | % câu đã phát hành có lời giải | 13% được xem giải thích | 100% | M11 |
| K5 | Quy mô ngân hàng câu hỏi | Số câu `FINAL_APPROVED`, phủ 6 bậc CEFR | Chưa có | ≥ 250 câu | C3 |
| K6 | Thời gian sinh một lô 10 câu bằng AI | Trung vị trên ≥ 3 lô | Soạn tay | ≤ 30 s | M9 |
| K7 | Tỉ lệ câu AI đạt kiểm định tự động | % câu đạt C1 trên ≥ 30 câu, ≥ 3 lô | Chưa có | ≥ 80% | M10 |
NOTE: Hiện trạng lấy từ khảo sát Mục 1.3; mục tiêu lấy từ bản cam kết v2.1 (`tracking/COMMITMENT_BASELINE.md`).

## 1.6. ĐỐI TƯỢNG VÀ PHẠM VI ĐỀ TÀI
Đối tượng nghiên cứu là mô hình đo lường Rasch một tham số áp dụng cho kiểm tra thích ứng, kiến trúc phần mềm của một hệ thống thi trực tuyến có khả năng phục hồi phiên, và quy trình sản xuất ngân hàng câu hỏi bằng LLM có kiểm định tự động và kiểm duyệt của giảng viên. Đối tượng sử dụng gồm ba vai trò tài khoản: sinh viên (`STUDENT`), giảng viên (`TEACHER`) và quản trị viên của trường (`ADMIN`), cùng một tác nhân máy là hệ sinh thái học tập EduZ (`EDUZ_SERVICE`) chỉ đọc hồ sơ năng lực qua khóa API.

### 1.6.1. Trong phạm vi
Phạm vi cam kết hoàn thành 100% gồm năm phân hệ, ràng buộc chung là hai kỹ năng `VOCABULARY`/`GRAMMAR`, hệ thống đơn trường theo quyết định `DC-19` và ba vai trò tài khoản:
- **Xác thực và tài khoản (F-01, F-18, F-21, F-22):** đăng nhập email và mật khẩu băm argon2, mật khẩu tạm 12 ký tự bắt buộc đổi lần đầu, quên mật khẩu bằng mã OTP 6 số, giới hạn tần suất; import và quản lý tài khoản sinh viên, giảng viên; nâng và thu hồi quyền Admin.
- **Kỳ thi và danh sách thi (F-19, F-20):** tạo, công bố, đóng kỳ thi (`ExamRound`) với trạng thái chuyển tự động theo thời gian; import danh sách thi qua lưới tạm Redis, chỉ ghi cơ sở dữ liệu khi bấm Lưu.
- **Ngân hàng câu hỏi và quy trình sinh, duyệt AI (F-02, F-05, F-10, F-23…F-28):** tạo lô câu hỏi bằng AI hoặc import tệp; kiểm định tự động tại ba điểm C1/C2/C3; giao việc và duyệt hai vòng theo từng câu (GV A duyệt, GV B xác nhận); Admin kiểm tra cuối và import thành `FINAL_APPROVED`; lời giải sinh cùng câu hỏi.
- **CAT Engine và phiên thi (F-03, F-04):** Rasch 1PL, EAP trên lưới 41 điểm, chọn câu Randomized Top-5, dừng đa điều kiện; ghi kép Redis–PostgreSQL và khôi phục khi mất bộ đệm; khóa chống cấp hai câu khi gọi đồng thời.
- **Kết quả, hồ sơ năng lực và báo cáo (F-06…F-09, F-29):** kết quả tức thời theo sáu bậc CEFR, mức tin cậy, xem lại bài kèm lời giải, hồ sơ năng lực `LanguageProfile`, báo cáo thống kê và xuất CSV.

Điểm mở rộng không tính vào cam kết 100%: endpoint `exportForEduZ` trả hồ sơ năng lực JSON v1 cho EduZ, bảo vệ bằng `EduzApiKeyGuard` theo nguyên tắc từ chối khi chưa cấu hình (*fail-closed*); hệ thống chưa tích hợp với EduZ thật.

### 1.6.2. Ngoài phạm vi
Các hạng mục dưới đây được xác định rõ là ngoài phạm vi Tiểu luận và để dành cho Khóa luận tốt nghiệp (ký hiệu `[KL]`); kiến trúc đã chừa điểm mở rộng cho các hạng mục này (Mục 4.6 và 9.4).

TABLE: Bảng 1.5. Các hạng mục ngoài phạm vi Tiểu luận {w=10.5/5.5}
| Hạng mục `[KL]` | Mã quyết định / nguồn |
| Kỹ năng Viết (`Writing`) và chấm bài viết bằng AI | #22, SRS Mục 8 |
| Đa trường (`Institution`, multi-tenant), EduZ SSO, bảng tài khoản dịch vụ EduZ | `DC-19`, #97 |
| Mô hình IRT 2PL với ngưỡng `SE < 0,35`; hiệu chỉnh tham số bằng py-irt; kiểm soát phơi bày Sympson–Hetter | `DC-46`, SRS Mục XIV |
| Phương án dự phòng MLE cho ước lượng năng lực | Quyết định ngày 11/12/2026 |
| Hàng đợi phân tán `BullMQ` (Tiểu luận dùng hàng đợi PostgreSQL và hàng đợi email trong tiến trình) | `DG-05` / `C-2` |
| Làm mới và thu hồi phiên phía máy chủ (`POST /auth/refresh`, `POST /auth/logout`) | `Q-04` |
| Bảng kiểm toán riêng cho thao tác nâng/thu hồi quyền Admin | `DG-03` |
| Sinh dư 25%, sinh bù lời giải bằng AI khi import, trạng thái lô đạt một phần mở rộng | `Q-06` |
| Thông báo thời gian thực, webhook EduZ, chống gian lận trình duyệt | #117, SRS Mục 8 |
| Thẩm định sư phạm hàng loạt bởi giảng viên chuyên ngành Ngôn ngữ Anh | Quyết định `M10` ngày 12/12/2026 |
NOTE: Nguồn: `tracking/20261212_CAM_KET_SAN_PHAM_VA_METRIC.md` Mục 2.3; `tracking/DECISIONS_LOG.md`.

## 1.7. PHƯƠNG PHÁP THỰC HIỆN
Nhóm phát triển theo mô hình lặp với chu kỳ một tuần, bám theo các cổng kiểm soát của rubric đánh giá đồ án [1]. Mỗi tuần có một nhật ký tiến độ (`tracking/weekly-log/Tuan-XX.md`) ghi việc đã làm, thay đổi thiết kế kèm lý do, vướng mắc và kế hoạch tuần sau, kèm một báo cáo tình trạng dự án dạng Word gửi GVHD. Trước khi lập trình một chức năng hoặc sửa một lỗi không tầm thường, thành viên lập tệp kế hoạch tính năng (`tracking/feature-plans/<slug>.md`) truy vết tới mã chức năng trong SRS, thiết kế hướng đối tượng dự kiến và kế hoạch kiểm thử.

Về kỹ thuật, máy chủ được tổ chức theo kiến trúc sạch (*Clean Architecture*) bốn tầng trong khung NestJS, giao diện theo mô hình Backend for Frontend (BFF) trên Next.js; hợp đồng giữa hai phía được sinh tự động từ đặc tả OpenAPI. Mã nguồn quản lý trên GitHub theo mô hình nhánh `feat|fix|docs/*` → `develop` → `main`, mỗi thay đổi đi qua Pull Request (PR) và các kiểm tra tự động. Mọi quyết định thiết kế chưa được SRS hoặc sơ đồ lớp quy định đều được ghi vào nhật ký quyết định (`tracking/DECISIONS_LOG.md`) kèm các phương án đã cân nhắc. Việc dùng LLM và công cụ AI tác tử (*agentic AI*) được kiểm soát bằng nhật ký sử dụng AI (`tracking/AI_USAGE_LOG.md`) và quy tắc "không tự quyết định thay người dùng" (Mục 5.6).

## 1.8. SẢN PHẨM CAM KẾT VÀ BỘ METRIC ĐÁNH GIÁ
Bản cam kết sản phẩm cuối cùng và bộ chỉ số đánh giá được chốt ở phiên bản v2.1 ngày 12/12/2026, hai thành viên đã đồng thuận nội dung. Bản cam kết gồm năm cam kết trạng thái sản phẩm (C1–C5) và mười một chỉ số định lượng (M1–M11), mỗi chỉ số có ngưỡng, công cụ đo và thủ tục đo tái lập được (runbook R-00…R-12). Tại thời điểm viết báo cáo, bản cam kết **chưa có chữ ký xác nhận của GVHD** (Gate G1); bản scan có chữ ký sẽ được đính kèm Phụ lục A khi hoàn tất.

TABLE: Bảng 1.6. Năm cam kết sản phẩm và mười một chỉ số đánh giá {w=1.3/4.0/5.6/5.1}
| Mã | Hạng mục | Ngưỡng cam kết | Công cụ / nguồn đo |
| C1 | Môi trường vận hành | Staging HTTPS; CI tự build, test, đóng gói, triển khai | GitHub Actions, `/api/v1/health`, `/api/v1/ready` |
| C2 | Hoàn thiện chức năng | 100% năm phân hệ, 3 vai trò; luồng đầu–cuối; 0 lỗi Blocker/Critical | UAT trên Staging, `DEFECT_LOG.md` |
| C3 | Ngân hàng câu hỏi | ≥ 250 câu `FINAL_APPROVED`, phủ 6 bậc CEFR, đủ lời giải, không lộ đáp án khi thi | SQL chỉ đọc R-03, ca STU_027 |
| C4 | An toàn dữ liệu và kiểm toán | RBAC và quyền sở hữu ở máy chủ, argon2, OTP băm, giới hạn tần suất, M2M fail-closed, nhật ký duyệt; 0 secret | Kịch bản R-11, gitleaks, CodeQL |
| C5 | Hồ sơ đồng bộ và minh chứng | Mã ↔ SRS ↔ sơ đồ ↔ OpenAPI ↔ test ↔ nhật ký AI ↔ báo cáo tuần | Rà soát chéo tài liệu |
| M1 | LCP 3 trang chính | p75 < 2,5 s | Lighthouse desktop, 1 lần làm nóng + 5 lần đo |
| M2 | Độ trễ API CAT và EAP | API p95 < 300 ms; EAP < 50 ms | Script đo trên Staging, benchmark trong repo |
| M3 | Kiểm thử tự động và lỗi tồn đọng | 100% pass CI cuối; 0 Blocker/Critical; 101 TC đã thực thi | GitHub Actions, `TLCN_TestCases.xlsx` |
| M4 | Độ phủ 7 mô-đun lõi | Lines ≥ 70% từng mô-đun | `lcov.info` từ artifact CI |
| M5 | Uptime Staging | ≥ 99% trong cửa sổ 72 giờ | UptimeRobot, probe 5 phút |
| M6 | Số câu trung bình đến khi dừng | ≤ 20 câu | `npm run simulate:cat`, SQL R-10 |
| M7 | Hội tụ SE < 0,45 và 3 ca SRS 4.3 | ≥ 85% phiên dừng `SE_THRESHOLD` | Unit test, mô phỏng, R-10 |
| M8 | Phục hồi Redis và khóa `next-item` | 100% khôi phục; không cấp 2 câu | E2E trên CI, R-12 |
| M9 | Thời gian sinh lô AI | Trung vị ≤ 30 s, ≥ 3 lô | SQL R-07 trên `item_batch_jobs` |
| M10 | Tỉ lệ câu AI đạt kiểm định C1 | ≥ 80% trên ≥ 30 câu, ≥ 3 lô | SQL R-08 |
| M11 | Độ phủ lời giải và độ trễ hồ sơ | 100%; p95 < 500 ms | SQL R-03, script đo |
NOTE: Nguồn: `tracking/COMMITMENT_BASELINE.md` v2.1 và `tracking/20261212_CAM_KET_SAN_PHAM_VA_METRIC.md` Mục 3–5.

## 1.9. KẾ HOẠCH THỰC HIỆN VÀ PHÂN CÔNG CÔNG VIỆC
Kế hoạch thực hiện theo đề cương gồm 15 tuần, chia thành bốn giai đoạn: đặc tả và thiết kế (Tuần 1–7), xây dựng các phân hệ (Tuần 8–11), kiểm thử và nghiệm thu trên Staging (Tuần 12–13), hoàn thiện báo cáo và bảo vệ (Tuần 14–15). Kế hoạch chi tiết được trình bày trong Bảng 1.7.

TABLE: Bảng 1.7. Kế hoạch thực hiện theo tuần {w=1.7/3.3/6.4/4.6}
| Tuần | Thời gian | Công việc trọng tâm | Ghi chú / minh chứng |
| 1 | 09/09 – 15/09/2026 | Khởi động đề tài, thống nhất định hướng và mô hình CAT–Rasch 1PL | Chốt quy tắc chọn kỹ năng luân phiên |
| 2 | 16/09 – 22/09/2026 | Thiết kế biểu mẫu khảo sát phân nhánh, thu thập và thống kê mẫu 36 sinh viên | 23 đã thi / 13 chưa thi |
| 3 | 23/09 – 29/09/2026 | Nghiên cứu nguồn dữ liệu CLOTH [24] và CEFR-J [19]; thiết kế phân rã mô-đun | Phương án lai giữ bản quyền |
| 4 | 30/09 – 06/10/2026 | Viết script lọc CLOTH (99.433 → 81.903 câu), xuất biểu đồ thống kê | `hardfilter_v2.py` |
| 5 | 07/10 – 13/10/2026 | Duyệt SRS nền, thiết kế Use Case Diagram và cấu trúc repository | Tách repo Backend, Frontend, Shared-Types |
| 6 | 14/10 – 20/10/2026 | SRS v3.0 (đơn trường, kỳ thi, sinh/duyệt AI hai vòng), gán nhãn CEFR-J | Chốt phạm vi tăng |
| 7 | 21/10 – 27/10/2026 | Class, Component, Deployment Diagram; dựng khung NestJS và Next.js | Đồng bộ schema Prisma và OpenAPI |
| 8 | 28/10 – 03/11/2026 | Phân hệ xác thực, quản trị và import tài khoản; họp GVHD rà soát | Bỏ mô hình gói, duyệt theo câu (03/11) |
| 9 | 04/11 – 10/11/2026 | Lõi CAT–Rasch 1PL/EAP 41 điểm, phiên thi ghi kép, hồ sơ năng lực | 3 ca kiểm thử bắt buộc CAT |
| 10 | 11/11 – 17/11/2026 | Đồng bộ 15 Sequence Diagram, quản lý kỳ thi, màn hình sinh viên | Chuẩn hóa nhãn CEFR |
| 11 | 18/11 – 24/11/2026 | Sinh lô AI, `llm-gateway`, kiểm định ba điểm, duyệt A/B | Vòng đời câu 6 bước |
| 12 | 25/11 – 01/12/2026 | Đồng bộ Q1–Q8, chốt phạm vi 27/11, nghiệm thu Staging 30/11 | Đo C1–C5, M1–M11 lần đầu |
| 13 | 02/12 – 15/12/2026 | Bổ sung kiểm thử, xử lý tồn đọng, nghiệm thu cuối, viết báo cáo | Nghiệm thu 12/12 |
| 14 | 16/12/2026 – 04/01/2027 | Rà soát đồng bộ tài liệu – mã nguồn, chuẩn bị bảo vệ | Kế hoạch |
| 15 | 05/01 – 18/01/2027 | Nộp báo cáo và bảo vệ | Kế hoạch |
NOTE: Nguồn: đề cương chi tiết của nhóm; tiến độ thực tế từng tuần xem Phụ lục C. Nhật ký tuần trong repo đánh số Tuần 1–13 theo mốc riêng, lệch khoảng một tuần so với đề cương.

Nhóm có hai thành viên, phân công theo phân hệ ngay từ đầu và chịu trách nhiệm đo các chỉ số tương ứng (Bảng 1.8). Mỗi PR của một thành viên được thành viên còn lại rà soát trước khi hợp nhất vào nhánh `develop`.

TABLE: Bảng 1.8. Phân công công việc {w=3.2/6.6/4.4/1.8}
| Thành viên | Phân hệ / mô-đun phụ trách chính | Chỉ số chịu trách nhiệm đo | Khối lượng |
| Huỳnh Hoài Phương | Phân hệ Admin: `user-admin`, `user-import`, `exam-round`, `item-generation`, `llm-gateway`, `ai-explainer`; CI/CD và VPS Staging; UAT Auth/Admin; hồ sơ cam kết và tracking | C1, C3, M1, M5, M9, M10 (chạy R-08), M11 (độ phủ) | 50% |
| Phạm Trần Thiên Đăng | Phân hệ Student và Teacher: `auth`, `cat-engine`, `test-session`, `language-profile`, `reporting`, `item-bank` (duyệt 2 vòng); thuật toán CAT (`DC-46`); UAT Student/Teacher; kiểm thử phục hồi Redis | C2, M2, M3, M4, M6, M7, M8, M10 (đối chiếu), M11 (độ trễ) | 50% |
NOTE: Nguồn: `tracking/COMMITMENT_BASELINE.md` Mục 5.

## 1.10. THEO DÕI TIẾN ĐỘ VÀ CÁC THAY ĐỔI SO VỚI ĐỀ CƯƠNG
Nhóm duy trì đủ 13 nhật ký tuần liên tục (`tracking/weekly-log/Tuan-01.md` đến `Tuan-13.md`) và 13 tệp báo cáo tình trạng dự án dạng Word trong `tracking/status-reports/`. Các nhật ký có mục xác nhận của GVHD nhưng đến ngày 12/12/2026 chưa có xác nhận nào (chữ ký, email trả lời hoặc bình luận trên tài liệu) được lưu trong repo, nên tần suất báo cáo có xác nhận theo quy tắc G2 chưa tính được.

PLACEHOLDER: CẦN BỔ SUNG MINH CHỨNG THẬT – xác nhận của GVHD cho các báo cáo tuần (để tính tần suất lần/tuần theo Gate G2)

Trong quá trình thực hiện, phạm vi và thiết kế được điều chỉnh nhiều lần. Mỗi thay đổi đều có các phương án đã cân nhắc và lý do lựa chọn ghi trong `DECISIONS_LOG.md`. Các thay đổi quan trọng nhất so với đề cương được tóm tắt trong Bảng 1.9.

TABLE: Bảng 1.9. Nhật ký thay đổi so với đề cương {w=2.6/4.6/6.0/2.8}
| Ngày | Thay đổi | Lý do | Người chốt |
| 01/10/2026 | Bỏ kỹ năng Viết khỏi enum `Skill` (#22) | Chấm bài viết bằng AI vượt khối lượng 2 sinh viên; chuyển `[KL]` | Nhóm |
| 13/10/2026 | Chuyển sang hệ thống đơn trường, xóa bảng `institutions` (#97, `DC-19`) | Đề tài phục vụ một trường; đa trường làm phức tạp phân quyền | Nhóm |
| 13/10/2026 | EAP trên lưới đều 41 điểm thay mô tả Gauss–Hermite (#101, `DC-26`) | Thống nhất tài liệu với mã nguồn thật | Nhóm |
| 14/10/2026 | Thêm quy trình sinh và duyệt đề AI hai vòng vào phạm vi (DC-27…DC-45) | Ngân hàng hạt giống không phủ bậc C1+, cần nguồn câu có kiểm soát | Nhóm |
| 03/11/2026 | Bỏ mô hình gói duyệt (`ItemPackage`), giao việc và duyệt theo từng câu | Mô hình gói làm phức tạp giao lại, nhắc hạn và truy vết | Nhóm |
| 25–28/11/2026 | Q1–Q8: một GV B chung cho lô (`ItemBatch.confirmerId`), import một phần `PARTIALLY_IMPORTED`, lý do bắt buộc khi đổi hạn | Làm rõ vòng đời lô và API trước khi lập trình | Nhóm |
| 03/12/2026 | Nâng ngưỡng dừng từ `SE < 0,35` lên `SE < 0,45` (`DC-46`) | Rasch 1PL không thể đạt SE < 0,35 trong 25 câu (Mục 2.1.2) | Nhóm |
| 09/12/2026 | Bỏ `BullMQ`, dùng hàng đợi PostgreSQL có lease và outbox (`DG-05`, C-1…C-5) | Giảm thành phần vận hành; khớp mã đang chạy | Hai thành viên |
| 10/12/2026 | Q-01…Q-06: xóa endpoint lời giải rời, EduZ fail-closed, phiên < 8 câu quá hạn là `ABANDONED`, hoãn refresh/logout | Kết quả kiểm toán bảo mật và nghiệp vụ trước bảo vệ | Hai thành viên |
| 12/12/2026 | Đo M9 trên lô `attempts = 1`, M10 theo kiểm định tự động C1 | Lỗi 503 của API miễn phí; nhóm thiếu chuyên môn thẩm định sư phạm | Hai thành viên |
NOTE: Nguồn: `tracking/DECISIONS_LOG.md`, `decisions/`. Chưa có xác nhận của GVHD cho các thay đổi này được lưu trong repo.

## 1.11. BỐ CỤC CỦA BÁO CÁO
Ngoài chương này, báo cáo gồm tám chương. Chương 2 trình bày cơ sở lý thuyết về IRT, mô hình Rasch, CAT, ước lượng EAP, kiểm định câu hỏi tự động và các công nghệ đã chọn. Chương 3 phân tích nghiệp vụ và đặc tả yêu cầu: quy trình, quy tắc nghiệp vụ, yêu cầu chức năng, phi chức năng và từ điển dữ liệu. Chương 4 trình bày thiết kế hệ thống qua các sơ đồ ca sử dụng, thành phần, lớp, tuần tự và triển khai, các quyết định thiết kế và bảng đối chiếu với mã nguồn. Chương 5 mô tả sản phẩm đã xây dựng, chất lượng mã nguồn, quy trình Git và cách nhóm kiểm soát việc dùng AI. Chương 6 trình bày kiểm thử, Chương 7 trình bày CI/CD và vận hành, Chương 8 trình bày thực nghiệm người dùng và các cải tiến. Chương 9 tổng kết kết quả so với cam kết, hạn chế và hướng phát triển lên Khóa luận tốt nghiệp.
