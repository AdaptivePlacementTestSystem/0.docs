# CHƯƠNG 6. KIỂM THỬ PHẦN MỀM
Chương này trình bày kế hoạch kiểm thử, các tầng kiểm thử đã triển khai, cách truy vết ca kiểm thử với tiêu chí chấp nhận, kết quả kiểm thử so với cam kết và cách nhóm quản lý lỗi. Kế hoạch đầy đủ nằm ở `testing/KE_HOACH_KIEM_THU_TLCN.md`; 101 ca kiểm thử người dùng được viết dạng YAML trong `testing/cases/` và xuất ra `TLCN_TestCases.xlsx` bằng script.

## 6.1. KẾ HOẠCH KIỂM THỬ
Mục tiêu kiểm thử là chứng minh năm phân hệ hoạt động đúng tiêu chí chấp nhận, thuật toán CAT khớp SRS Mục IV, các yêu cầu phi chức năng đạt ngưỡng cam kết và không còn lỗi mức Blocker/Critical khi nghiệm thu. Chiến lược gồm ba nguyên tắc. Thứ nhất, tự động hóa tối đa ở tầng đơn vị và tích hợp, chạy trên mọi PR. Thứ hai, kiểm thử chấp nhận người dùng (UAT) bằng thao tác thật trên Staging, có ảnh chụp minh chứng. Thứ ba, review chéo: ca kiểm thử của phân hệ nào do người phụ trách phân hệ đó viết và thành viên còn lại rà soát; ca Admin do Phương viết, Đăng rà soát; ca Sinh viên, Giảng viên do Đăng viết, Phương rà soát; ca Xác thực do hai người cùng viết.

Môi trường kiểm thử gồm ba lớp: máy cá nhân với PostgreSQL 16 và Redis 7 trong Docker; GitHub Actions `ubuntu-latest` với container dịch vụ `postgres:16-alpine` và `redis:7-alpine`; Staging công khai qua HTTPS cho UAT và đo phi chức năng. Mọi truy vấn kiểm tra trên cơ sở dữ liệu Staging đều bọc trong `BEGIN TRANSACTION READ ONLY; … ROLLBACK;` để không làm thay đổi dữ liệu.

## 6.2. CÁC TẦNG KIỂM THỬ
Nhóm triển khai năm tầng kiểm thử (Bảng 6.1). Ba ca bắt buộc của SRS Mục 4.3 cho EAP (toàn đúng, toàn sai, xen kẽ) được kiểm ở cả tầng đơn vị lẫn UAT (STU_007, STU_008, STU_009).

TABLE: Bảng 6.1. Các tầng kiểm thử đã triển khai {w=2.8/5.4/3.4/4.4, font=10.5}
| Tầng | Phạm vi | Công cụ | Kết quả ở commit nghiệm thu |
| Đơn vị | CAT Engine (ba ca SRS 4.3, Outlier Early Stop, kẹp θ), use case, guard, value object; component giao diện | Vitest, coverage-v8, Testing Library | BE 771/771; FE 380/380 |
| Tích hợp (E2E máy chủ) | Giao dịch PostgreSQL và Redis thật: khóa Admin cuối, công bố/đóng kỳ đồng thời, `batchRevision`, trần 250 lượt AI, khôi phục phiên khi mất bộ đệm, khóa `next-item` | Vitest + Supertest, container dịch vụ | 59/59, 0 bỏ qua |
| Hợp đồng API | OpenAPI sinh lại khớp từng byte; phát hiện thay đổi phá vỡ; kiểu API phía giao diện | Script `check-openapi-coverage`, `check-api-types` | Đạt trên CI |
| E2E trình duyệt | Đăng nhập và phân quyền, làm bài, duyệt câu, tra cứu | Playwright (Chromium) | 6/6 |
| UAT và phi chức năng | 101 ca thao tác thật; độ trễ API, LCP, giới hạn tần suất, bảo mật R-11, mô phỏng CAT | Staging, Lighthouse, script đo p95, `simulate-cat.ts` | 99 Pass, 2 Suspended |
NOTE: Nguồn: CI backend run `48930929521`, frontend run `48931041064`; `testing/BAO_CAO_NGHIEM_THU_CAM_KET.md`.

## 6.3. TRUY VẾT TEST CASE VỚI ACCEPTANCE CRITERIA
Mỗi chức năng F-ID trong phạm vi Tiểu luận được tách thành các tiêu chí chấp nhận có mã `AC-Fxx-yy`. Mỗi ca UAT ghi trường `srs_ref` (F-ID, UC, BR, mã màn hình) và `ac_ref` để truy ngược. Bảng 6.2 trích ma trận truy vết cho bốn chức năng trọng yếu; ma trận đầy đủ cho 22 chức năng nằm ở Mục 3.5 của kế hoạch kiểm thử.

TABLE: Bảng 6.2. Trích ma trận truy vết yêu cầu – tiêu chí chấp nhận – ca kiểm thử {w=1.9/5.4/4.4/4.3, font=10.5}
| F-ID | Tiêu chí chấp nhận (rút gọn) | Kiểm thử tự động | Ca UAT |
| F-01 | Sai email hoặc mật khẩu trả cùng 401; sai 5 lần trả 429; tài khoản bị khóa không đăng nhập được; bắt buộc đổi mật khẩu lần đầu | Unit `auth`; E2E đăng nhập, giới hạn tần suất | AUTH_002…AUTH_006, AUTH_013 |
| F-03 | Luân phiên kỹ năng; Top-5 chỉ lấy `FINAL_APPROVED`; EAP 41 điểm đúng ba ca SRS; dừng theo thứ tự ưu tiên | Unit 4 use case `cat-engine`; mô phỏng N = 200 (R-09) | STU_007…STU_009, STU_015 |
| F-04 | Chỉ SV thuộc danh sách kỳ `OPEN` được bắt đầu; không lộ đáp án; khôi phục phiên; quá hạn theo luật 8 câu | E2E khôi phục, khóa đồng thời, hết giờ | STU_003, STU_005, STU_006, STU_010, STU_011, STU_027 |
| F-26, F-27 | GV A chỉ sửa khi `DRAFT`; trùng ≥ 0,85 bị chặn 422; GV B chỉ đọc; lý do bắt buộc khi loại | Unit `teacher-review`, `edit-item`; E2E `batchRevision` | TCH_005…TCH_013, TCH_024 |
NOTE: Nguồn: `testing/KE_HOACH_KIEM_THU_TLCN.md` Mục 3.5; trường `srs_ref`, `ac_ref` trong `testing/cases/*.yaml`.

## 6.4. KẾT QUẢ KIỂM THỬ
### 6.4.1. Kết quả so với cam kết
Bảng 6.3 tổng hợp kết quả các chỉ số kiểm thử và phi chức năng so với ngưỡng cam kết tại lần nghiệm thu cuối ngày 12/12/2026.

TABLE: Bảng 6.3. Kết quả kiểm thử so với cam kết {w=1.3/4.0/3.0/5.6/2.1, font=10.5}
| Mã | Chỉ số | Ngưỡng | Kết quả đo | Đánh giá |
| M1 | LCP p75 ba trang chính | < 2,5 s | `/login` 400 ms; `/student/dashboard` 1.159 ms; trang làm bài 734 ms | Đạt |
| M2 | Độ trễ API CAT; EAP | p95 < 300 ms; < 50 ms | `next-item` p95 176,32 ms; nộp đáp án p95 241,24 ms; EAP p95 0,148 ms | Đạt |
| M3 | CI cuối, lỗi tồn đọng, UAT | 100% pass; 0 Blocker/Critical; 101 ca đã thực thi | CI 100%; 11/11 lỗi Verified; UAT 99 Pass, 2 Suspended | Đạt một phần |
| M4 | Độ phủ 7 mô-đun lõi | Lines ≥ 70% mỗi mô-đun | Thấp nhất 74,11% (`item-generation`); tổng 80,11% | Đạt |
| M6 | Số câu trung bình đến khi dừng | ≤ 20 câu | Mô phỏng 17,91 câu (tối đa 21); 5 phiên thật 13,80 câu (tối đa 17) | Đạt |
| M7 | Tỉ lệ dừng do SE < 0,45 | ≥ 85% | Mô phỏng 98,5%; phiên thật 4/5 | Đạt |
| M8 | Khôi phục phiên, khóa `next-item` | 100%; không cấp hai câu | E2E khôi phục đạt; 2 yêu cầu đồng thời nhận cùng `itemId` | Đạt |
| M11 | Độ trễ hồ sơ, kết quả | p95 < 500 ms | Hồ sơ p95 251,46 ms; kết quả p95 116,99 ms | Đạt |
| C4 | Bảo mật (kịch bản R-11) | 401/403/404 đúng; 429 | Không token 401; sai vai trò 403; IDOR 403; MSSV lạ 404; EduZ thiếu khóa 401; lần sai thứ 6 bị 429 | Đạt |
NOTE: Nguồn: `testing/BAO_CAO_NGHIEM_THU_CAM_KET.md` v2.0 Mục 2–3; bằng chứng trong `testing/evidence/20261212-final-acceptance/`.

Hai ca UAT ở trạng thái Suspended không phải do lỗi chức năng. STU_028 (bước 1) và TCH_025 (bước 4) cần một tài khoản sinh viên chỉ có phiên bỏ dở để đăng nhập, nhưng dữ liệu Staging lúc nghiệm thu không có tài khoản thỏa điều kiện này. Tạo tài khoản như vậy đòi hỏi thao tác ghi cơ sở dữ liệu ngoài luồng nghiệp vụ, nên nhóm để lại thay vì làm giả dữ liệu.

### 6.4.2. Độ phủ mã nguồn
Độ phủ được đo bằng coverage-v8 trên artifact `coverage-backend` của CI (Bảng 6.4). Cả bảy mô-đun lõi đều vượt ngưỡng 70% số dòng. Mô-đun có độ phủ nhánh thấp nhất là `item-generation` (65,60%), do nhiều nhánh lỗi mạng và hết lease của worker khó tạo lại trong kiểm thử.

TABLE: Bảng 6.4. Độ phủ mã nguồn bảy mô-đun lõi phía máy chủ {w=4.0/3.0/3.6/3.0}
| Mô-đun | Lines (%) | Dòng phủ / tổng | Branches (%) |
| `user-admin` | 98,16 | 160/163 | 90,79 |
| `test-session` | 97,55 | 596/611 | 81,51 |
| `auth` | 92,98 | 331/356 | 88,05 |
| `cat-engine` | 92,38 | 97/105 | 87,50 |
| `user-import` | 88,99 | 291/327 | 75,76 |
| `exam-round` | 78,52 | 362/461 | 77,44 |
| `item-generation` | 74,11 | 1.125/1.518 | 65,60 |
| **Toàn bộ mã nguồn máy chủ** | **80,11** | **4.024/5.023** | **71,22** |
NOTE: Nguồn: `testing/evidence/20261212-final-acceptance/m4_coverage_develop_44bd3d3.txt` (CI run `48930929521`).

### 6.4.3. Kiểm chứng thuật toán CAT
Ngoài kiểm thử đơn vị, thuật toán được kiểm chứng bằng mô phỏng và bằng phiên thi thật. Script `npm run simulate:cat` (R-09) tạo một ngân hàng mô phỏng 250 câu có độ khó cách đều trên [−4, +4], sinh 200 thí sinh ảo có θ thật lấy từ phân phối N(0, 1) (kẹp trong [−3,5; +3,5]), cho trả lời theo xác suất Rasch và chạy đúng các use case của CAT Engine, với hạt giống ngẫu nhiên 20261211 để kết quả tái lập được. Kết quả: trung bình 17,91 câu, tối đa 21 câu; 98,5% phiên dừng do SE < 0,45 và 1,5% dừng do `ITEM_BANK_BOUNDARY`; sai số căn quân phương giữa θ ước lượng và θ thật (RMSE) là 0,4524; 99,5% thí sinh được xếp bậc CEFR lệch không quá một bậc so với bậc thật. Trên Staging, 5 phiên thi thật có trung bình 13,80 câu (tối đa 17); 4 phiên dừng do SE, phiên còn lại là phiên `TIMEOUT` được tạo có chủ đích để kiểm lỗi DEF-022.

Lỗi DEF-026 là ví dụ cho thấy vai trò của kiểm chứng. Phiên bản trước dừng sớm ngay ở câu 8 khi θ < −2,5 mà không xét điều kiện SE đi ngang của SRS Mục 4.5. Sau khi sửa, một phiên trả lời sai toàn bộ trên Staging không dừng sớm sai, vì chênh lệch SE giữa các câu luôn lớn hơn 0,023, và dừng đúng ở câu 15 với SE = 0,4488 (Hình 6.1).

FIG: thesis-report/assets/fig/h6_1_def026.png | Hình 6.1. Quỹ đạo θ và SE của phiên trả lời sai toàn bộ trên Staging sau khi sửa DEF-026 | 15.5

## 6.5. QUẢN LÝ DEFECT
Từ ngày 28/11/2026, mọi lỗi phát hiện trong UAT được mở thành issue trên repo `0.docs` theo mẫu 14 trường (mức nghiêm trọng, mức ưu tiên, ca kiểm thử liên quan, bước tái hiện, người phát hiện, người sửa…). PR sửa lỗi phải tham chiếu issue; sau khi hợp nhất, người sửa thêm kiểm thử hồi quy và ghi nguyên nhân gốc; thành viên còn lại kiểm lại trên bản hợp nhất rồi mới đánh dấu `Verified`. Script `export_defect_log.py` xuất toàn bộ issue ra `testing/DEFECT_LOG.md`. Bảng 6.5 tóm tắt 11 lỗi đã ghi nhận.

TABLE: Bảng 6.5. Danh sách lỗi phát hiện trong UAT và trạng thái {w=1.9/2.0/6.3/1.8/1.2/2.2, font=10}
| Mã | Ca UAT | Mô tả rút gọn | Mức | Tầng | Trạng thái |
| DEF-001 | ADM_025 | Trang ngân hàng câu hỏi của Admin không tải được danh sách | Critical | FE | Verified |
| DEF-002 | ADM_026 | Thiếu nút tải tệp mẫu import; tệp mẫu không có dòng ví dụ | Major | BE | Verified |
| DEF-003 | ADM_027 | Không tạo được lô AI dù đã cấu hình khóa và mô hình Gemini | Critical | BE | Verified |
| DEF-021 | TCH_007 | GV A sửa thành câu trùng hoàn toàn vẫn được lưu | Major | BE | Verified |
| DEF-022 | STU_010 | Hết giờ sau 8 câu nhưng trang kết quả báo "phiên chưa hoàn thành" | Major | BE | Verified |
| DEF-023 | STU_016 | Thiếu mã lỗi `NOT_IN_ROUND` khi SV mở kỳ không thuộc danh sách | Minor | BE | Verified |
| DEF-024 | STU_002 | Giao diện còn ghi cứng "SE < 0.35" sau khi chốt `DC-46` | Minor | FE | Verified |
| DEF-025 | STU_013 | Nút xem lời giải mở hộp thoại thay vì điều hướng tới trang xem lại | Minor | FE | Verified |
| DEF-026 | STU_015 | Outlier Early Stop dừng ở câu 8 mà không xét ΔSE < 0,01 | Major | BE | Verified |
| DEF-028 | ADM_035 | Không thêm lẻ được sinh viên vào kỳ thi Bản nháp | Major | FE | Verified |
| DEF-029 | ADM_029 | Kết quả kiểm định hiện mã kỹ thuật thô, lặp dòng | Minor | FE | Verified |
NOTE: Nguồn: `testing/DEFECT_LOG.md`. Mã lỗi không liên tục vì các số còn lại là issue không phải lỗi (yêu cầu, câu hỏi).

Phân bố theo mức nghiêm trọng gồm 2 Critical, 5 Major, 4 Minor. Cả hai lỗi Critical đều thuộc phân hệ Admin, được phát hiện ở vòng UAT đầu tiên và sửa trước khi đo nghiệm thu. Ngoài 11 lỗi, nhóm ghi 5 quan sát (`OBS-01`…`OBS-05`) chưa đủ điều kiện mở lỗi hoặc cần thao tác ghi dữ liệu để xử lý. Hai quan sát mức Major là `OBS-02` (lô lỗi vẫn ở trạng thái `GENERATING`) và `OBS-03` (34 câu dữ liệu giả lộ đáp án); cả hai được đưa vào danh mục nợ kỹ thuật (Bảng 5.5).
