# CHƯƠNG 3. PHÂN TÍCH NGHIỆP VỤ VÀ ĐẶC TẢ YÊU CẦU
Chương này trình bày kết quả phân tích nghiệp vụ và đặc tả yêu cầu của hệ thống, dựa trên bản đặc tả yêu cầu phần mềm SRS v3.0 (`requirements/SRS_TLCN_v3.0.md`) và tài liệu đặc tả 30 ca sử dụng (`requirements/20261016_MoHinhHoaYeuCau.docx`). Nội dung gồm hai cặp quy trình nghiệp vụ hiện tại và đề xuất, các quy tắc nghiệp vụ, yêu cầu chức năng kèm tiêu chí chấp nhận, yêu cầu phi chức năng định lượng và trích từ điển dữ liệu.

## 3.1. MÔ HÌNH QUY TRÌNH NGHIỆP VỤ
Mục này trình bày hai cặp quy trình hiện tại (*as-is*) và đề xuất (*to-be*): quy trình tổ chức kỳ thi xếp lớp và quy trình sản xuất ngân hàng câu hỏi. Quy trình hiện tại được khái quát từ hình thức thi đề cố định mô tả ở Mục 1.2, Bảng 1.3 và khảo sát 36 sinh viên ở Mục 1.3; đây là quy trình điển hình, không phải quy trình đã khảo sát tại một trường cụ thể. Các ô viền đỏ nét đứt trên sơ đồ hiện tại ghi tỉ lệ khảo sát tương ứng (Bảng 1.2).

### 3.1.1. Quy trình tổ chức kỳ thi xếp lớp
Ở quy trình hiện tại (Hình 3.1), bộ môn soạn một đề cố định 40–50 câu, phòng đào tạo lập danh sách và tổ chức các ca thi trên giấy hoặc phần mềm thi trắc nghiệm, mọi sinh viên làm cùng một bộ đề; giảng viên chấm và tổng hợp điểm thô, phòng đào tạo xếp lớp theo ngưỡng điểm rồi công bố. Ba điểm nghẽn thể hiện rõ trên sơ đồ: bài thi dài vì không thích ứng, cùng một bộ đề dùng cho nhiều ca nên dễ lộ, và sinh viên chỉ nhận điểm tổng sau ít nhất một ngày.

FIG: thesis-report/assets/fig/h3_0_exam_asis.png | Hình 3.1. Quy trình tổ chức kỳ thi xếp lớp hiện tại (as-is) | 16

Trong quy trình đề xuất (Hình 3.2), Admin tạo kỳ thi ở trạng thái `DRAFT`, import danh sách sinh viên được thi qua lưới tạm, rồi công bố. Kỳ thi chuyển sang `OPEN` khi đến giờ mở; việc chuyển trạng thái được tính lại mỗi khi có truy cập (*lazy*), không cần bộ lập lịch. Khi sinh viên bắt đầu phiên, hệ thống chọn câu kế tiếp: luân phiên kỹ năng Từ vựng – Ngữ pháp, rồi chọn ngẫu nhiên một câu trong năm câu có độ khó gần θ hiện tại nhất (Top-5), và hiển thị câu đó cho sinh viên. Sau mỗi đáp án, hệ thống cập nhật θ, SE và kiểm tra điều kiện dừng; nếu chưa dừng thì quay lại bước chọn câu. Khi dừng, hệ thống lưu hồ sơ năng lực, sinh viên xem kết quả ngay và giảng viên xem báo cáo tổng hợp theo kỳ. So với Hình 3.1, bước chấm và xếp lớp thủ công được thay bằng ước lượng tự động sau từng câu, nên kết quả có ngay khi bài thi kết thúc.

FIG: thesis-report/assets/fig/h3_1_exam_process.png | Hình 3.2. Quy trình tổ chức kỳ thi xếp lớp thích ứng đề xuất (to-be) | 16

### 3.1.2. Quy trình sản xuất ngân hàng câu hỏi
Ở quy trình hiện tại (Hình 3.3), giảng viên soạn câu hỏi thủ công, bộ môn rà soát và yêu cầu sửa cho tới khi đạt, rồi chốt thành đề cố định dùng lại cho nhiều ca, nhiều kỳ. Câu hỏi không có độ khó đo lường và không kèm lời giải; việc rà soát không có kiểm định tự động và không lưu nhật ký ai duyệt, sửa nội dung gì.

FIG: thesis-report/assets/fig/h3_0_item_asis.png | Hình 3.3. Quy trình soạn và rà soát câu hỏi hiện tại (as-is) | 16

Quy trình đề xuất (Hình 3.4) bảo đảm mọi câu đi vào bài thi đều qua cả kiểm định của máy lẫn của người. Câu chỉ vào ngân hàng qua lô, theo một trong hai cách: Admin **tạo lô AI** thì hệ thống sinh câu kèm lời giải bằng Gemini rồi chạy kiểm định C1; Admin **import tệp `.xlsx`** qua lưới tạm thì câu đi thẳng vào kiểm định C2, không qua bước sinh. Cả C1 và C2 chạy đủ năm tầng: luật cứng, trùng lặp T1–T3 và kiểm đáp án độc lập G5. Câu qua kiểm định ở trạng thái `DRAFT`; Admin giao từng câu cho GV A và chọn một GV B chung cho cả lô. GV A sửa (khi câu còn `DRAFT`) rồi duyệt hoặc từ chối; GV B chỉ đọc, xác nhận hoặc loại bỏ. Admin bấm Kiểm tra để chạy C3 trên các câu `SECOND_APPROVED`, xử lý cờ mềm, rồi import vào ngân hàng thành `FINAL_APPROVED`.

Sơ đồ thể hiện đủ năm luồng loại câu: lỗi cứng ở C1/C2 và lỗi cứng ở C3 đưa câu sang `AI_REJECTED` (Admin xem được lý do); GV A từ chối, GV B loại bỏ và Admin loại câu có cờ mềm ở bước cuối đưa câu sang `REJECTED`, đều bắt buộc ghi lý do. Trạng thái câu hỏi chỉ đi một chiều; câu bị loại kết thúc vòng đời và không được giao lại. Mọi thao tác duyệt, giao việc, import của cả ba vai trò được ghi vào bảng nhật ký kiểm toán `item_review_events` (Phụ lục E, Bảng E.1).

FIG: thesis-report/assets/fig/h3_2_item_process.png | Hình 3.4. Quy trình sản xuất và kiểm duyệt ngân hàng câu hỏi đề xuất (to-be) | 16

## 3.2. QUY TẮC NGHIỆP VỤ
SRS v3.0 [2] quy định 30 quy tắc nghiệp vụ (BR-01…BR-30). Bảng 3.1 trích các quy tắc quan trọng nhất theo bốn nhóm: tài khoản, kỳ thi và phiên thi, ngân hàng câu hỏi, bảo mật. Mỗi quy tắc được ánh xạ tới thành phần mã nguồn thực thi nó; danh sách đầy đủ nằm ở SRS Mục 9b.6.

TABLE: Bảng 3.1. Quy tắc nghiệp vụ trọng yếu {w=1.5/9.5/5.0, font=11}
| Mã | Quy tắc | Thực thi trong mã |
| BR-01 | Tài khoản SV, GV chỉ do Admin tạo (từng người hoặc import), không tự đăng ký | `user-admin`, `user-import` |
| BR-02 | Email, MSSV, Mã GV duy nhất toàn hệ thống (email không phân biệt hoa thường) | Ràng buộc `@unique` trong `schema.prisma` |
| BR-04 | Lưu theo lưới tạm: bấm Lưu ghi mọi dòng hợp lệ trong một transaction; lưới rỗng bị từ chối | Lưới Redis TTL 30 phút |
| BR-06 | Mật khẩu mới ≥ 8 ký tự, có chữ thường, chữ hoa, chữ số, ký tự đặc biệt; khác mật khẩu hiện tại | `ChangePasswordUseCase` |
| BR-10 | Bắt đầu phiên chỉ khi SV thuộc danh sách kỳ, kỳ đang `OPEN`, SV chưa có phiên `IN_PROGRESS` và chưa có phiên `COMPLETED` trong kỳ | `StartSessionUseCase` |
| BR-11 | `expires_at` tính một lần khi bắt đầu; quá hạn với ≥ 8 câu là `COMPLETED` + `TIMEOUT`, ít hơn là `ABANDONED` | `CheckStoppingCriterionUseCase`, `session-cleanup.service.ts` |
| BR-14 | Quên mật khẩu: phản hồi luôn 202; OTP 6 số dùng một lần, hiệu lực 10 phút, tối đa 5 lần nhập sai | `ForgotPasswordUseCase`, `ResetPasswordUseCase` |
| BR-16 | Phân quyền theo vai trò và phân công: GV chỉ xử lý câu được giao; SV chỉ thấy dữ liệu của mình | `RolesGuard`, `ProfileAccessGuard` |
| BR-18 | Không thu hồi quyền Admin cuối cùng; quyền mới có hiệu lực ngay vì JWT được đối chiếu với CSDL mỗi request | `ChangeAccountRoleUseCase`, `JwtStrategy` |
| BR-21 | Câu hỏi chỉ vào ngân hàng qua lô; không có form thêm từng câu; Admin không sửa nội dung câu | `item-generation` |
| BR-22 | GV B chung của lô phải khác mọi GV A; trùng trả 409 `CONFIRMER_IN_REVIEW_GROUP` | `AssignBatchUseCase` |
| BR-25/26 | GV A chỉ sửa khi câu còn `DRAFT`; GV B chỉ đọc, xác nhận hoặc loại, không trả về A | `TeacherReviewUseCase` |
| BR-27 | Sau khi GV A sửa hoặc duyệt, chạy lại T1–T2; độ tương tự ≥ 0,85 chặn với 422 `DUPLICATE_AFTER_EDIT` | `EditItemUseCase`, `ReviewItemUseCase` |
| BR-28 | Chỉ chạy C3 và import khi lô không còn câu `DRAFT` hay `FIRST_APPROVED`; import một phần thì lô là `PARTIALLY_IMPORTED` | `FinalCheckBatchUseCase`, `ImportBatchUseCase` |
| BR-30 | Trạng thái câu chỉ đi một chiều; `FINAL_APPROVED` không sửa; `irt_b` trong [−4, +4] | Enum `ItemStatus`, cấu hình `CAT_ITEM_B_*` |
NOTE: Nguồn: SRS v3.0 Mục 9b.6; tên lớp đối chiếu tại `backend@44bd3d3`.

## 3.3. YÊU CẦU CHỨC NĂNG
### 3.3.1. Tác nhân và ca sử dụng
Hệ thống có ba tác nhân người dùng (Sinh viên, Giảng viên, Admin) và hai nhóm tác nhân hệ thống: EduZ, đọc hồ sơ năng lực qua khóa API, và các dịch vụ AI/SMTP bên ngoài. Sơ đồ ca sử dụng tổng quan được trình bày trong Hình 3.5, dựng lại từ tệp XMI `design/usecase/AdaptivePlacementTest.xml`.

FIG: design/usecase/AdaptivePlacementTest.png | Hình 3.5. Sơ đồ ca sử dụng tổng quan của hệ thống | 15.5

Cần lưu ý một điểm lệch giữa sơ đồ và thiết kế hiện hành. Sau quyết định ngày 03/11/2026 bỏ khái niệm "gói câu hỏi" và chuyển sang giao, duyệt theo từng câu, tệp XMI chưa được cập nhật tương ứng: UCGV14, UCGV15 vẫn mang tên "Review items and send package", "Confirm item package", và sơ đồ còn giữ một số ca sử dụng của thiết kế trước (UCGV02, UCGV04, UCGV06, UCGV10, UCADM02, UCADM03, UCADM06, UCADM07). Trong báo cáo, UCGV14 và UCGV15 được hiểu theo nghĩa hiện hành là "GV A duyệt từng câu" và "GV B xác nhận từng câu" (Bảng 3.2). Việc cập nhật sơ đồ được ghi là nợ đồng bộ tài liệu (Bảng 4.2).

Các ca sử dụng được nhóm theo năm phân hệ cam kết và ánh xạ tới mã chức năng F-ID của SRS (Bảng 3.2). Mỗi ca sử dụng có bảng đặc tả đầy đủ (tiền điều kiện, luồng chính, luồng thay thế, hậu điều kiện, thông báo lỗi) trong tài liệu đặc tả 30 ca sử dụng.

TABLE: Bảng 3.2. Ánh xạ phân hệ, chức năng và ca sử dụng {w=3.4/2.6/6.2/3.8, font=11}
| Phân hệ | F-ID | Ca sử dụng chính | Mô-đun máy chủ |
| Xác thực và tài khoản | F-01, F-18, F-21, F-22 | UCSV01, UCSV08, UCSV09, UCADM08, UCADM09 | `auth`, `user-admin`, `user-import`, `mail` |
| Kỳ thi và danh sách thi | F-19, F-20 | UCADM15, UCADM16, UCADM17 | `exam-round` |
| Ngân hàng câu hỏi và duyệt AI | F-02, F-05, F-23…F-28 | UCADM11…UCADM14, UCGV14, UCGV15 | `item-bank`, `item-generation`, `llm-gateway` |
| CAT Engine và phiên thi | F-03, F-04 | UCSV02, UCSV03, UCSV07 | `cat-engine`, `test-session` |
| Kết quả, hồ sơ, báo cáo | F-06…F-09, F-29 | UCSV04…UCSV06, UCGV07…UCGV09, UCADM05 | `language-profile`, `reporting` |
NOTE: Nguồn: SRS v3.0 Mục IX; `tracking/20261212_CAM_KET_SAN_PHAM_VA_METRIC.md` Mục 2.1.

### 3.3.2. User story và tiêu chí chấp nhận
Để kiểm thử được, mỗi chức năng trọng yếu được viết lại dưới dạng user story kèm tiêu chí chấp nhận theo cấu trúc Cho trước – Khi – Thì (*Given–When–Then*). Bảng 3.3 trình bày sáu user story đại diện cho ba vai trò; các tiêu chí chấp nhận này là nguồn của các ca kiểm thử UAT tương ứng ở Chương 6.

TABLE: Bảng 3.3. User story và tiêu chí chấp nhận đại diện {w=1.5/4.6/7.4/2.5, font=11}
| Mã | User story | Tiêu chí chấp nhận | Ca UAT |
| US-01 | Là sinh viên, tôi muốn làm bài thi ngắn mà vẫn đúng trình độ | Cho trước kỳ đang mở và SV thuộc danh sách; khi SV trả lời liên tục; thì bài dừng khi SE < 0,45 hoặc đủ 25 câu, và câu đã làm không lặp lại trong phiên | STU_004, STU_007…STU_009 |
| US-02 | Là sinh viên, tôi muốn làm tiếp bài khi mất kết nối | Cho trước phiên `IN_PROGRESS` chưa quá hạn; khi SV mở lại trang thi; thì hệ thống trả đúng câu đang chờ và giữ nguyên θ, SE, số câu đã làm | STU_006, STU_018 |
| US-03 | Là sinh viên, tôi muốn xem kết quả kèm lời giải ngay sau khi thi | Cho trước phiên `COMPLETED`; khi SV mở trang kết quả; thì thấy bậc CEFR, mức tin cậy, biểu đồ kỹ năng và lời giải từng câu; đáp án không lộ trong lúc thi | STU_012, STU_013, STU_027 |
| US-04 | Là giảng viên vai A, tôi muốn sửa và duyệt câu được giao | Cho trước câu `DRAFT` giao cho tôi; khi tôi sửa và bấm Duyệt; thì hệ thống kiểm lại trùng lặp, chặn nếu ≥ 0,85, ghi `APPROVE` vào nhật ký và câu thành `FIRST_APPROVED` | TCH_005…TCH_007, TCH_024 |
| US-05 | Là Admin, tôi muốn tạo lô câu hỏi bằng AI có kiểm soát chi phí | Cho trước kỹ năng, bậc CEFR và N ≤ 50; khi tạo lô; thì việc chạy nền, mỗi câu có lời giải và kết quả C1, số lượt gọi AI không vượt 250 | ADM_018, ADM_019, ADM_031 |
| US-06 | Là Admin, tôi muốn import danh sách thi an toàn | Cho trước tệp `.xlsx` ≤ 2 MB, ≤ 1000 dòng; khi tải lên; thì dòng lỗi hoặc trùng bị loại kèm lý do, chỉ khi bấm Lưu mới ghi CSDL | ADM_011, ADM_012 |
NOTE: Mã ca UAT theo `testing/TLCN_TestCases.xlsx`; chi tiết kết quả thực thi ở Mục 6.3.

## 3.4. YÊU CẦU PHI CHỨC NĂNG
Yêu cầu phi chức năng được lượng hóa để đo được trên môi trường Staging và gắn với chỉ số cam kết ở Mục 1.8 (Bảng 3.4). Một số ngưỡng trong SRS (ví dụ 100 người dùng đồng thời trên hai phiên bản máy chủ) là mục tiêu Production cho Khóa luận; Staging của Tiểu luận chạy một phiên bản trên máy chủ 2 GB RAM dùng chung, nên các ngưỡng này được ghi rõ là chưa đo.

TABLE: Bảng 3.4. Yêu cầu phi chức năng định lượng {w=2.6/4.8/3.6/3.0/2.0, font=11}
| Nhóm | Yêu cầu | Ngưỡng | Cách đo | Metric |
| Hiệu năng | Nộp đáp án và lấy câu kế tiếp | p95 < 300 ms | Script đo trên Staging | M2 |
| Hiệu năng | Tính EAP trong tiến trình | < 50 ms | Benchmark trong repo | M2 |
| Hiệu năng | Lấy hồ sơ năng lực, kết quả | p95 < 500 ms | Script đo trên Staging | M11 |
| Hiệu năng | Hiển thị trang chính | LCP p75 < 2,5 s | Lighthouse | M1 |
| Hiệu năng | Thông lượng 100 người dùng đồng thời | Mục tiêu Production | Chưa đo ở Tiểu luận | – |
| Tin cậy | Uptime Staging | ≥ 99% trong 72 giờ | Probe 5 phút | M5 |
| Tin cậy | Không mất đáp án đã ghi; khôi phục phiên khi mất bộ đệm Redis | 100% | E2E trên CI | M8 |
| Tin cậy | Hai yêu cầu `next-item` đồng thời không cấp hai câu | 0 lần cấp trùng | E2E đồng thời | M8 |
| Bảo mật | Theo OWASP ASVS [15]: mật khẩu argon2; OTP băm; không trả đáp án trước khi nộp | Bắt buộc | Kịch bản R-11, ca STU_027 | C4 |
| Bảo mật | Giới hạn đăng nhập 5 lần/phút theo IP + email | Lần thứ 6 trả 429 | Kịch bản R-11 | C4 |
| Bảo mật | Tệp import: chỉ `.xlsx`, ≤ 2 MB, ≤ 1000 dòng; chống CSV injection khi xuất | Bắt buộc | Unit test, UAT | C4 |
| Bảo mật | Không có secret trong mã nguồn | 0 phát hiện | gitleaks, CodeQL | C4 |
| Bảo trì | Độ phủ dòng lệnh 7 mô-đun lõi | ≥ 70% mỗi mô-đun | `lcov.info` | M4 |
NOTE: Nguồn: SRS v3.0 Mục XV; bản cam kết v2.1. Kết quả đo trình bày ở Chương 6 và 7.

## 3.5. TỪ ĐIỂN DỮ LIỆU
Cơ sở dữ liệu gồm 17 bảng và 14 kiểu liệt kê (enum) trong `prisma/schema.prisma`. Bảng 3.5 trích từ điển dữ liệu của thực thể trung tâm `Item` (bảng `items`), nơi giao nhau giữa CAT Engine và quy trình duyệt câu hỏi. Danh mục 17 bảng kèm vai trò và các trường tiêu biểu được trình bày tại Phụ lục E (Bảng E.1).

TABLE: Bảng 3.5. Trích từ điển dữ liệu của thực thể Item (bảng items) {w=3.2/2.6/2.6/7.6, font=11}
| Cột | Kiểu | Ràng buộc | Ý nghĩa |
| `id` | UUID | PK | Định danh câu hỏi |
| `content` | TEXT | NOT NULL | Nội dung câu hỏi (chỗ trống điền từ hoặc câu hỏi ngữ pháp) |
| `options` | JSONB | NOT NULL | Bốn phương án A–D |
| `correct_answer` | CHAR(1) | NOT NULL | Đáp án đúng; không bao giờ trả về SV trước khi nộp |
| `skill` | enum `Skill` | NOT NULL | `VOCABULARY` hoặc `GRAMMAR` |
| `cefr_target` | enum `CEFRLevel` | NOT NULL | Bậc CEFR mục tiêu khi sinh hoặc soạn câu |
| `irt_b` | FLOAT | [−4, +4] | Độ khó Rasch; CAT chọn câu theo \|b − θ\| |
| `irt_a`, `irt_c` | FLOAT | mặc định 1,0 / 0,25 | Dự trữ cho mô hình 2PL/3PL ở Khóa luận; Rasch không dùng |
| `status` | enum `ItemStatus` | mặc định `DRAFT` | Vòng đời một chiều; CAT chỉ chọn `FINAL_APPROVED` |
| `content_hash` | VARCHAR(64) | chỉ mục | SHA-256 nội dung chuẩn hóa, dùng cho T1 |
| `batch_id` | UUID | FK `item_batches`, bắt buộc | Lô sinh ra câu; nguồn câu nằm ở `item_batches.source` |
| `reviewer_id`, `confirmer_id` | UUID | FK `users` | GV A và GV B được giao |
| `first_review`, `second_review` | JSONB | NULL được | Hạn, hành động, thời điểm, nhận xét, bản gốc trước khi sửa |
| `times_used` | INT | mặc định 0 | Số lần được dùng; chỉ tăng khi nộp đáp án |
| `calibrated` | BOOLEAN | mặc định false | Đã hiệu chỉnh tham số bằng dữ liệu thật hay chưa |
NOTE: Nguồn: `prisma/schema.prisma` tại `backend@44bd3d3`, model `Item`.
