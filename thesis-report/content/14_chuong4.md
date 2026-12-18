# CHƯƠNG 4. THIẾT KẾ HỆ THỐNG
Chương này trình bày thiết kế hệ thống từ mức ngữ cảnh đến mức triển khai: sơ đồ ngữ cảnh, kiến trúc và sơ đồ thành phần, thiết kế dữ liệu, sơ đồ tuần tự của hai luồng chính, sơ đồ triển khai, các quyết định thiết kế quan trọng và bảng đối chiếu thiết kế với mã nguồn tại commit nghiệm thu. Bộ sơ đồ gốc lưu trong thư mục `design/` của repo tài liệu; định danh trên sơ đồ giữ tiếng Anh để khớp mã nguồn (quyết định #5, #7).

## 4.1. SƠ ĐỒ NGỮ CẢNH
Hình 4.1 xác định ranh giới hệ thống. Ba tác nhân người tương tác qua trình duyệt; EduZ là tác nhân máy chỉ đọc hồ sơ năng lực bằng khóa API; ba dịch vụ bên ngoài gồm Gemini (sinh câu hỏi, lời giải, vectơ nhúng), Groq (giải độc lập G5) và máy chủ SMTP (gửi mật khẩu tạm, OTP, email nhắc hạn duyệt). Khóa API của các dịch vụ AI chỉ nằm ở phía máy chủ và mọi lời gọi đi qua mô-đun `llm-gateway`.

FIG: thesis-report/assets/fig/h4_1_context.png | Hình 4.1. Sơ đồ ngữ cảnh của hệ thống | 15

## 4.2. KIẾN TRÚC VÀ SƠ ĐỒ THÀNH PHẦN
### 4.2.1. Kiến trúc tổng thể
Hệ thống gồm hai ứng dụng triển khai độc lập, mỗi ứng dụng một repo, cùng dùng gói `@apt/shared-types` ghim theo thẻ `v3.1.0` (quyết định #48, #122):
- **Frontend (Next.js 16):** 43 trang chia theo route group `(public)`, `(student)`, `(exam)`, `(teacher)` và khu vực Admin. Các route handler dưới `src/app/api/` đóng vai trò BFF: nhận thông tin đăng nhập, lưu JWT trong cookie `HttpOnly`, `Secure`, `SameSite=Lax` rồi chuyển tiếp yêu cầu tới máy chủ. Mã JavaScript phía trình duyệt không đọc được token.
- **Backend (NestJS 12):** 14 mô-đun nghiệp vụ, mỗi mô-đun tổ chức theo Clean Architecture [13] với bốn tầng: `domain` (thực thể, value object, cổng – *port*), `application` (use case), `infrastructure` (Prisma, Redis, SMTP, LLM) và `presentation` (controller, DTO, guard). Phụ thuộc chỉ hướng vào trong: use case gọi cổng trừu tượng (ví dụ `MailPort`, `LlmClient`, `EmbeddingClient`) và adapter hạ tầng được tiêm qua DI của NestJS.

Lõi thuật toán `cat-engine` không lưu trạng thái và không phụ thuộc hạ tầng: bốn use case `PickNextSkillUseCase`, `SelectNextItemUseCase`, `ComputeEapUseCase`, `CheckStoppingCriterionUseCase` chỉ nhận dữ liệu đầu vào và tham số từ `ConfigService`. Nhờ đó mô-đun này được kiểm thử đơn vị hoàn toàn và chạy được trong script mô phỏng mà không cần cơ sở dữ liệu.

### 4.2.2. Sơ đồ thành phần
Sơ đồ thành phần (Hình 4.2) nhóm 14 mô-đun máy chủ thành ba cụm nghiệp vụ: Định danh và quản trị (`auth`, `user-admin`, `user-import`, `mail`), Ngân hàng câu hỏi và AI (`item-bank`, `item-generation`, `llm-gateway`, `ai-explainer`), Thi – đánh giá – kết quả (`exam-round`, `cat-engine`, `test-session`, `language-profile`, `reporting`); cộng mô-đun `health` phục vụ kiểm tra sống. Các cụm giao tiếp qua giao diện cung cấp/yêu cầu (*provided/required interface*) như `ItemRepository`, `CATEngine`, `MailPort`, `LlmProviderPort`. Thành phần nét đứt (hiệu chỉnh IRT bằng py-irt/catR, nhà cung cấp LLM dự phòng) là điểm mở rộng của Khóa luận.

LANDSCAPE_START

FIG: design/component-deployment/TLCN_ComponentDiagram.png | Hình 4.2. Sơ đồ thành phần của hệ thống | 24.5 | 13.8

LANDSCAPE_END

## 4.3. THIẾT KẾ DỮ LIỆU
PostgreSQL là nguồn dữ liệu gốc (*source of truth*); Redis chỉ giữ bộ đệm trạng thái phiên, lưới tạm import, mã OTP và khóa phân tán. Hình 4.3 là sơ đồ thực thể kết hợp rút gọn của 17 bảng, vẽ lại từ `schema.prisma` và gộp các bảng phụ có cùng vai trò. Sơ đồ lớp đầy đủ (ba trang) nằm ở Phụ lục E.

FIG: thesis-report/assets/fig/h4_3_erd.png | Hình 4.3. Sơ đồ thực thể kết hợp (ERD) rút gọn | 16

Ba nguyên tắc chi phối thiết kế dữ liệu:
- **Trạng thái một chiều có nhật ký:** `items.status` và `item_batches.status` chỉ đi tiến; mọi thao tác duyệt, giao việc, đổi hạn được ghi vào `item_review_events` với 12 loại hành động (`ReviewAction`). Sự kiện cấp lô (`CONFIRM_ALL`, `UPDATE_DUE_DATE`, `CANCEL_PENDING`, `REASSIGN_CONFIRMER`) có `item_id = NULL` và chi tiết trong cột JSON.
- **Ràng buộc ở cơ sở dữ liệu:** cặp (`session_id`, `item_id`) là duy nhất trong `session_responses`, nên một câu không thể được trả lời hai lần trong một phiên kể cả khi hai yêu cầu đến đồng thời; `language_profiles.test_session_id` là duy nhất; phiên thi tham chiếu khóa kép (`exam_round_id`, `student_id`) của `exam_round_participants`, nên SV không có trong danh sách thì không tạo được phiên.
- **Lịch sử ước lượng đầy đủ:** mỗi dòng `session_responses` lưu `theta_after`, `se_after`. Nhờ vậy khi mất bộ đệm Redis, trạng thái phiên (θ, SE, kỹ năng vừa chọn, danh sách câu đã làm) được dựng lại hoàn toàn từ PostgreSQL (quyết định `C-4`).

## 4.4. SƠ ĐỒ TUẦN TỰ CỦA LUỒNG CHÍNH
Nhóm xây dựng 15 sơ đồ tuần tự (SD_01…SD_15) cho các luồng chính; hai luồng cốt lõi được trình bày ở đây, các sơ đồ còn lại nằm ở Phụ lục E.

Luồng làm bài thi thích ứng (Hình 4.4) cho thấy cách hệ thống chống mất dữ liệu và chống điều kiện tranh chấp. Khi nhận đáp án, `SubmitResponseUseCase` ghi `session_responses` vào PostgreSQL trước rồi mới cập nhật trạng thái phiên trong Redis (ghi kép đồng bộ), sau đó trả HTTP 200. Khi lấy câu kế tiếp, máy chủ giành khóa `SET key token PX 5000 NX` trên Redis; yêu cầu thứ hai đến cùng lúc không giành được khóa sẽ chờ yêu cầu thứ nhất chọn xong rồi trả về đúng câu đó, thay vì chọn thêm một câu mới. Đáp án đúng không có trong phản hồi lấy câu.

FIG: design/sequence/SD_02_LamBaiThiThichUng.png | Hình 4.4. Sơ đồ tuần tự luồng làm bài thi thích ứng (SD_02) | 14.5

Luồng tạo lô sinh đề bằng AI (Hình 4.5) chạy nền. Controller chỉ tạo bản ghi `item_batches` cùng một việc `GENERATE` trong bảng `item_batch_jobs` rồi trả về ngay. Worker giành việc bằng lease có thời hạn; mỗi lần gọi AI phải xin trước một lượt trong ngân sách của lô (`ai_call_count` < `ai_call_limit`, mặc định 250) bằng câu lệnh cập nhật nguyên tử. Sinh xong, worker tạo việc `CHECK` để chạy C1 (T1, T2, T3, G5). Nếu worker chết giữa chừng, lease hết hạn và worker khác nhận lại việc.

FIG: design/sequence/SD_09_TaoLoSinhDeAI.png | Hình 4.5. Sơ đồ tuần tự luồng tạo lô sinh đề bằng AI (SD_09) | 16

## 4.5. SƠ ĐỒ TRIỂN KHAI
Môi trường Staging chạy trên một máy chủ Linux khoảng 2 GB RAM dùng chung với một dự án khác. Năm container được điều phối bằng Docker Compose (`deploy/docker-compose.yml`): `postgres` (PostgreSQL 16), `redis` (Redis 7, bật AOF), `backend`, `frontend` và `cloudflared`. Chỉ `cloudflared` mở kết nối ra ngoài tới Cloudflare; không container nào công bố cổng cơ sở dữ liệu ra Internet. Ảnh container được GitHub Actions build, đẩy lên GitHub Container Registry (GHCR) rồi kéo về máy chủ qua SSH (Chương 7). Sơ đồ triển khai được trình bày trong Hình 4.6.

LANDSCAPE_START

FIG: design/component-deployment/TLCN_DeploymentDiagram.png | Hình 4.6. Sơ đồ triển khai trên môi trường Staging | 24.5 | 13.8

LANDSCAPE_END

Sơ đồ được vẽ ở giai đoạn thiết kế (10/10/2026) nên còn hai điểm lệch so với tệp Compose tại commit nghiệm thu: container `vector` chuyển log về Better Stack chưa có trong Compose, và giám sát uptime liên tục 72 giờ (M5) chưa được thiết lập. Các điểm lệch này được ghi ở Bảng 4.2.

## 4.6. QUYẾT ĐỊNH THIẾT KẾ VÀ ĐÁNH ĐỔI
Bảng 4.1 tóm tắt chín quyết định thiết kế ảnh hưởng lớn nhất đến khả năng mở rộng và bảo trì. Mỗi quyết định đều có ít nhất hai phương án được trình bày cho người chốt và được ghi kèm lý do trong `DECISIONS_LOG.md`.

TABLE: Bảng 4.1. Các quyết định thiết kế chính {w=1.6/3.0/3.7/3.7/4.0, font=10.5}
| Mã | Vấn đề | Phương án chọn | Phương án loại | Đánh đổi |
| #48, #122 | Tổ chức mã nguồn | Hai repo + gói `shared-types` ghim thẻ | Monorepo; viết tay kiểu ở hai nơi | Triển khai độc lập, phân quyền repo rõ; phải phát hành thẻ khi đổi enum |
| `DC-19` | Đa trường hay đơn trường | Đơn trường, bỏ `Institution` | Giữ `institution_id` trên mọi bảng | Phân quyền và truy vấn đơn giản; đa trường để Khóa luận |
| `DC-26`, #101 | Tính tích phân EAP | Lưới đều 41 điểm, tổng Riemann | Gauss–Hermite | Dễ kiểm chứng bằng tay, khớp tài liệu; độ chính xác đủ với bước 0,2 |
| `DC-46` | Ngưỡng dừng SE | 0,45 cho Rasch 1PL | Giữ 0,35 | Bài thi ngắn (≈ 18 câu), đạt M6; độ chính xác thấp hơn, CEFRConfidence điều chỉnh theo |
| Tuần 1 | Chọn kỹ năng | Luân phiên cố định, câu đầu ngẫu nhiên | Theo SE từng kỹ năng | Cân bằng hai kỹ năng; không tối ưu thông tin |
| SRS 4.4 | Chọn câu | Randomized Top-5 | Thông tin cực đại thuần | Giảm lộ đề; mất một phần thông tin mỗi câu |
| SRS VIII | Trạng thái phiên | Ghi kép PostgreSQL rồi Redis, khóa `NX` | Chỉ Redis; chỉ PostgreSQL | Không mất đáp án, chống cấp trùng; thêm mã khôi phục khi mất bộ đệm |
| 03/11, Q1–Q8 | Đơn vị duyệt câu | Giao theo từng câu, một GV B chung cho lô | Gói câu (`ItemPackage`) | Giao lại, nhắc hạn, truy vết theo câu; nhiều bản ghi sự kiện hơn |
| `DG-05` | Việc nền | Bảng `item_batch_jobs` có lease, outbox, hàng đợi email trong tiến trình | BullMQ trên Redis | Không thêm thành phần, ghi cùng transaction; thông lượng thấp hơn, chưa phân tán |
NOTE: Nguồn: `tracking/DECISIONS_LOG.md`, `decisions/`.

Các điểm mở rộng đã chừa sẵn cho Khóa luận: cột `irt_a`, `irt_c` trong bảng `items` cho mô hình 2PL/3PL; cờ `calibrated` và lịch sử `session_responses` làm dữ liệu đầu vào hiệu chỉnh ngoại tuyến; `auth_provider`, `external_id` trong bảng `users` cho đăng nhập một lần qua EduZ; cổng `LlmClient` cho nhà cung cấp dự phòng; cổng `MailPort` cho hàng đợi phân tán. Các điểm này **chưa được triển khai** trong Tiểu luận.

## 4.7. ĐỐI CHIẾU THIẾT KẾ VỚI MÃ NGUỒN
Để bảo đảm sơ đồ phản ánh đúng sản phẩm, nhóm đối chiếu từng tài liệu thiết kế với mã nguồn tại commit nghiệm thu `backend@44bd3d3`, `frontend@855b4e8` (Bảng 4.2). Những điểm còn lệch được ghi nhận trung thực thay vì sửa sơ đồ cho khớp một cách hình thức.

TABLE: Bảng 4.2. Đối chiếu thiết kế với mã nguồn {w=3.4/5.6/2.2/4.8, font=10.5}
| Tài liệu thiết kế | Đối chiếu với mã nguồn | Kết quả | Ghi chú |
| `design/class/schema.prisma` | So sánh từng dòng với `prisma/schema.prisma` | Khớp hoàn toàn | 17 bảng, 14 enum |
| Sơ đồ thành phần | 14 thư mục trong `src/modules/` | Khớp | `ai-explainer` chỉ còn tệp mô-đun; lời giải sinh trong `item-generation` |
| Sơ đồ ca sử dụng (XMI) | Tên và tập ca sử dụng | Lệch | Còn tên "package" ở UCGV14, UCGV15 và 8 ca sử dụng của thiết kế trước 03/11; chưa cập nhật |
| Sơ đồ lớp (3 trang) | Thực thể, enum, quan hệ | Khớp phần thực thể | `AuthProvider`, `MailPort`, `ClassReport` là khái niệm SRS, không vẽ trên sơ đồ lớp |
| 4 hành vi CAT (SRS Mục IV) | `cat-engine/application/use-cases` | Khớp | Đã đối chiếu công thức ở Chương 2 |
| Vòng đời câu và lô (SRS 9b.10) | Enum `ItemStatus`, `ItemBatchStatus` | Khớp | 6 trạng thái câu, 11 trạng thái lô |
| SD_01…SD_15 | Controller và use case tương ứng | Khớp luồng chính | Ảnh dựng từ XML bằng script, không phải ảnh xuất từ Enterprise Architect |
| Sơ đồ triển khai | `deploy/docker-compose.yml` | Lệch một phần | Container `vector`/Better Stack chưa có trong Compose |
| Hợp đồng API (OpenAPI) | `openapi.json` → `src/lib/api/schema.d.ts` | Khớp | Sinh tự động, kiểm tra trên CI |
NOTE: Kết quả đối chiếu ngày 12/12/2026.
