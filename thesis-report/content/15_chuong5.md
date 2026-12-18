# CHƯƠNG 5. XÂY DỰNG SẢN PHẨM VÀ QUẢN LÝ CHẤT LƯỢNG MÃ NGUỒN
Chương này trình bày kết quả xây dựng sản phẩm so với cam kết, giao diện chính và cách xử lý các trường hợp biên, tổ chức mã nguồn, kết quả phân tích tĩnh, quy trình làm việc với Git, cách nhóm sử dụng và kiểm soát LLM/agentic AI, cùng danh mục nợ kỹ thuật. Mọi số liệu được lấy từ lần chạy CI cuối trên nhánh `develop` (backend run `48930929521`, frontend run `48931041064`, ngày 12/12/2026) và từ GitHub qua công cụ `gh`.

## 5.1. KẾT QUẢ XÂY DỰNG SO VỚI CAM KẾT
Toàn bộ năm phân hệ cam kết đã được xây dựng, hợp nhất vào `develop` và chạy trên Staging. Khối lượng sản phẩm tại commit nghiệm thu gồm 14 mô-đun máy chủ, 43 trang giao diện, 123 tệp kiểm thử đơn vị và 20 tệp kiểm thử E2E phía máy chủ, 52 tệp kiểm thử đơn vị và 3 tệp kiểm thử Playwright phía giao diện. Bảng 5.1 trình bày trạng thái các chức năng cốt lõi và minh chứng kiểm chứng trên Staging.

TABLE: Bảng 5.1. Trạng thái các chức năng cốt lõi đã cam kết {w=3.0/5.4/2.5/5.1, font=11}
| Phân hệ | Chức năng | Trạng thái | Minh chứng |
| Xác thực, tài khoản | Đăng nhập, đổi mật khẩu lần đầu, quên mật khẩu OTP, giới hạn tần suất; tạo/import/khóa tài khoản, nâng/thu hồi Admin | Hoàn thành | AUTH_001…013, ADM_003…009 Pass |
| Kỳ thi | Tạo, công bố, sửa theo trạng thái, đóng, hủy kỳ; import danh sách thi; thêm lẻ thí sinh | Hoàn thành | ADM_010…017, ADM_035 Pass |
| Ngân hàng câu hỏi, duyệt AI | Tạo lô AI, import tệp, kiểm định C1/C2/C3, giao việc, duyệt A/B, import cuối, thống kê câu bị AI loại | Hoàn thành | ADM_018…033, TCH_004…019 Pass; luồng đầu–cuối C2 |
| CAT Engine, phiên thi | Rasch 1PL, EAP 41 điểm, Top-5, dừng đa điều kiện; ghi kép, khôi phục, khóa `next-item` | Hoàn thành | STU_004…011, M6, M7, M8 |
| Kết quả, hồ sơ, báo cáo | Kết quả CEFR, xem lại bài, lịch sử, hồ sơ năng lực, báo cáo thống kê, xuất CSV, tổng quan Admin | Hoàn thành; 2 ca Suspended | STU_012…015, TCH_001…003, ADM_001; STU_028, TCH_025 Suspended |
| Điểm mở rộng EduZ | Xuất hồ sơ JSON v1 qua khóa API, từ chối khi chưa cấu hình | Có, ngoài cam kết 100% | R-11: thiếu khóa trả 401 |
NOTE: Nguồn: `testing/BAO_CAO_NGHIEM_THU_CAM_KET.md` v2.0; `testing/cases/*.yaml`.

Luồng đầu–cuối được kiểm chứng trên Staging ngày 12/12/2026 như sau. Admin tạo lô AI 10 câu, giao việc (thử đặt GV B trùng GV A bị chặn với 409). GV A duyệt 10/10 câu, GV B xác nhận tất cả, Admin chạy C3 và import, nâng ngân hàng lên 611 câu. Sau đó Admin mở kỳ thi, sinh viên thi 15 câu và dừng do đạt ngưỡng SE, xem kết quả và lời giải; giảng viên xem báo cáo và xuất CSV.

## 5.2. GIAO DIỆN VÀ XỬ LÝ CÁC TRƯỜNG HỢP BIÊN
Giao diện được thiết kế theo nguyên tắc "phòng thi tập trung": trang làm bài ẩn thanh điều hướng và nút đăng xuất, chỉ hiện câu hỏi, bốn phương án, đồng hồ đếm ngược theo `expires_at` và phím tắt A–D (Hình 5.1). Trang kết quả (Hình 5.2) hiển thị bậc CEFR, mức tin cậy, lý do dừng, vị trí θ trên thang sáu bậc, sai số chuẩn, khoảng tin cậy 95% cùng thống kê kết quả theo từng kỹ năng và chủ điểm cần cải thiện.

FIG: thesis-report/assets/ui/h5_take.png | Hình 5.1. Màn hình làm bài thi thích ứng | 13.5

FIG: thesis-report/assets/ui/h5_result.png | Hình 5.2. Màn hình kết quả xếp lớp theo CEFR | 13.5

Phía giảng viên, Hộp việc phân tách rõ hai vai trò: giảng viên vai A được sửa nội dung, đáp án và lời giải khi câu còn ở trạng thái `DRAFT`, còn giảng viên vai B (Hình 5.3) thẩm định độc lập ở chế độ chỉ đọc kèm thẻ cảnh báo mềm từ tầng kiểm định tự động, cho phép xác nhận từng câu hoặc xác nhận hàng loạt các câu đủ điều kiện. Phía Admin, trang chi tiết lô (Hình 5.4) theo dõi số câu ở từng vòng, số lượt gọi AI đã dùng trên trần 250 và các nút Kiểm tra lại, Import vào ngân hàng. Giảng viên xem báo cáo thống kê kết quả thi theo kỳ thi (Hình 5.5).

FIG: thesis-report/assets/ui/h5_gva.png | Hình 5.3. Hộp việc của giảng viên khi thẩm định lô câu hỏi do AI sinh | 14.8

FIG: thesis-report/assets/ui/h5_admin_batch.png | Hình 5.4. Trang chi tiết lô câu hỏi của Admin sau kiểm tra cuối | 14.8

FIG: thesis-report/assets/ui/h5_report.png | Hình 5.5. Báo cáo thống kê kết quả thi của giảng viên | 14.8

Các trường hợp biên quan trọng được xử lý ở phía máy chủ chứ không chỉ ở giao diện:
- **Bấm nộp liên tiếp, mở hai tab:** ràng buộc duy nhất (`session_id`, `item_id`) và khóa `next-item` bảo đảm không ghi trùng đáp án, không nhảy câu (STU_005, M8).
- **Mất kết nối, tải lại trang:** giao diện khóa nút nộp và cảnh báo; trạng thái phiên được khôi phục từ Redis hoặc dựng lại từ PostgreSQL (STU_006, STU_018).
- **Hết giờ:** phiên quá hạn được chốt khi có truy cập tiếp theo; phiên có ít nhất 8 câu được chấm, ít hơn 8 câu bị hủy và đưa sinh viên về trang chủ kèm thông báo (STU_010, STU_011, STU_026).
- **Hết câu phù hợp:** kỹ năng đến lượt không còn câu thì chuyển kỹ năng còn lại; cả hai hết thì dừng `ITEM_BANK_BOUNDARY` và hiển thị cảnh báo hiệu ứng biên (STU_015).
- **Dò mã sinh viên:** tra MSSV không tồn tại và MSSV của người khác đều trả 404 giống nhau (`ProfileAccessGuard`, TCH_023).
- **Đáp án trong lúc thi:** phản hồi lấy câu không chứa đáp án; trang xem lại bị chặn khi phiên chưa hoàn thành (STU_019, STU_027).

## 5.3. TỔ CHỨC MÃ NGUỒN VÀ QUY ƯỚC LẬP TRÌNH
Mỗi mô-đun máy chủ có cùng cấu trúc thư mục `domain/`, `application/`, `infrastructure/`, `presentation/` (Mục 4.2). Quy ước được ghi trong `CODING_CONVENTION.md` của từng repo: tên tệp dạng `kebab-case` với hậu tố vai trò (`.use-case.ts`, `.controller.ts`, `.entity.ts`); mỗi use case một lớp, một phương thức `execute`; mọi tham số có khả năng thay đổi (ngưỡng CAT, ngưỡng trùng lặp, trần gọi AI, TTL) đọc từ `ConfigService` hoặc biến môi trường và được kiểm tra bằng lược đồ khi khởi động; mã lỗi nghiệp vụ dùng chung từ `@apt/shared-types`. Phía giao diện tổ chức theo `src/features/<tính năng>`, kiểu dữ liệu API lấy từ `schema.d.ts` sinh tự động thay vì viết tay.

Định dạng mã được kiểm bằng Prettier (`format:check`) và kiểu tĩnh bằng `tsc --noEmit` ở mọi lần chạy CI. Trước khi đẩy mã, thành viên chạy `verify-local.sh` (lint, test, build, gitleaks) và các git hook của bộ công cụ nhóm (`devkit`) kiểm tra tên nhánh và tiêu đề commit.

## 5.4. PHÂN TÍCH TĨNH VÀ QUÉT SECRET
Phân tích tĩnh chạy tự động trong chặng `build-test` và `security` của pipeline; PR không thể hợp nhất nếu một kiểm tra thất bại. Kết quả ở lần build cuối được trình bày trong Bảng 5.2.

TABLE: Bảng 5.2. Kết quả phân tích tĩnh và quét secret ở lần build cuối {w=4.2/5.4/6.4, font=11}
| Công cụ | Backend (`44bd3d3`) | Frontend (`855b4e8`) |
| Linter | oxlint (type-aware): 0 lỗi, 0 cảnh báo | ESLint: 0 lỗi, 2 cảnh báo (`@next/next/google-font-display`, `no-page-custom-font`) |
| Kiểm tra kiểu | `tsc --noEmit`: đạt | `tsc --noEmit`: đạt |
| Trùng lặp mã (jscpd, ngưỡng 3%) | 339 tệp, 37.516 dòng; 95 đoạn trùng, 2,85% số dòng | 113 tệp `.tsx`; 32 đoạn trùng, 2,75% số dòng |
| Quét secret toàn lịch sử (gitleaks 8.18.4) | Không phát hiện | Không phát hiện |
| Lỗ hổng phụ thuộc chạy thật (`npm audit --omit=dev`) | 6 mức trung bình, 0 cao/nghiêm trọng | 1 mức trung bình, 0 cao/nghiêm trọng |
| CodeQL | Run `48930929553` đạt | Run `48931041096` đạt |
| Hợp đồng OpenAPI | Sinh lại và so khớp từng byte với tệp đã commit | Kiểm tra kiểu API; 30 lời gọi kiểu viết tay còn trong danh sách nợ |
NOTE: Nguồn: log GitHub Actions các run nêu trên, đọc bằng `gh run view --log` ngày 12/12/2026.

Mật độ lỗi lint phía máy chủ là 0 trên 1000 dòng. Hai cảnh báo phía giao diện liên quan đến cách nạp phông chữ, không ảnh hưởng chức năng và được ghi vào danh mục nợ. Tỉ lệ trùng lặp mã của cả hai repo nằm dưới ngưỡng chặn 3%, nhưng sát ngưỡng ở mô-đun `item-generation` (nhiều use case lặp lại khung kiểm tra lease và cấp lượt AI), đây là ứng viên tái cấu trúc đầu tiên. SonarCloud đã cấu hình trong pipeline nhưng chưa có token, nên không có số liệu Sonar trong báo cáo.

## 5.5. QUY TRÌNH LÀM VIỆC VỚI GIT
Nhóm dùng bốn repo trên tổ chức GitHub `AdaptivePlacementTestSystem`. Mô hình nhánh: `feat/*`, `fix/*`, `docs/*` tách từ `develop`; `develop` triển khai lên Staging; `main` dành cho Production (chưa dùng ở Tiểu luận). Mọi thay đổi vào `develop` phải qua PR, được hợp nhất kiểu *squash*. Workflow `devkit-checks` chặn PR khi tên nhánh sai quy ước, tiêu đề commit không theo Conventional Commits hoặc dài quá 72 ký tự, checklist PR chưa tick đủ, hoặc gitleaks phát hiện secret. Số liệu Git được tổng hợp trong Bảng 5.3.

TABLE: Bảng 5.3. Số liệu quy trình Git đến ngày 12/12/2026 {w=5.6/3.4/3.4/3.6, font=11}
| Chỉ số | backend | frontend | 0.docs |
| PR đã hợp nhất vào `develop` | 30 | 22 | 28 |
| PR có ít nhất một review của thành viên còn lại | 30/30 | 22/22 | 28/28 |
| Commit trên `develop` (sau squash) | 30 | 22 | 126 (88 không phải merge) |
| Commit đầu tiên | 09/10/2026 | 29/10/2026 | 02/10/2026 |
| Tuần ISO có commit | 7 | 5 | 11 (W40–W50) |
NOTE: Nguồn: `gh pr list --state merged --json reviews,author`; `git log` tại `backend@44bd3d3`, `frontend@855b4e8`, `0.docs@HEAD`.

Tỉ lệ PR có review chéo đạt 100% (80/80). Xét theo toàn đề tài, 11 trên 14 tuần từ 09/09 đến 12/12/2026 có commit (79%). Ba tuần đầu (W37–W39) chưa có commit vì tài liệu khi đó chưa được đưa lên Git; nhật ký AI các tuần này ghi "Chưa có git". Số commit của repo mã nguồn thấp hơn số tuần làm việc thực tế vì mỗi PR được squash thành một commit.

## 5.6. SỬ DỤNG VÀ KIỂM SOÁT LLM/AGENTIC AI
Nhóm dùng AI ở hai vai trò tách biệt. Vai trò thứ nhất là **thành phần sản phẩm**: Gemini và Groq sinh, kiểm định câu hỏi qua `llm-gateway`, có trần chi phí, ghi tên mô hình thật và luôn có hai vòng duyệt của giảng viên (Chương 2, 3). Vai trò thứ hai là **công cụ hỗ trợ phát triển**: các trợ lý lập trình dạng tác tử (Codex, Claude Code, Antigravity) hỗ trợ viết mã, kiểm thử và tài liệu. Vai trò thứ hai được kiểm soát bằng năm biện pháp:
- **Nhật ký sử dụng AI:** `tracking/AI_USAGE_LOG.md` hiện có 388 dòng nhật ký (09/09 → 12/12/2026), ghi công cụ, phạm vi, prompt chính, phần AI sinh, phần người phải kiểm chứng và commit liên quan. Công cụ được dùng nhiều nhất là Codex (146 dòng), Claude Code (141 dòng, nhiều phiên bản mô hình) và Antigravity (80 dòng).
- **Quy tắc "không tự quyết định":** mọi lựa chọn ảnh hưởng khả năng mở rộng mà SRS chưa quy định phải được AI dừng lại, trình bày ít nhất hai phương án và để thành viên chốt; quyết định được ghi vào `DECISIONS_LOG.md`.
- **Kế hoạch tính năng trước khi viết mã:** `tracking/feature-plans/<slug>.md` truy vết tới SRS và kế hoạch kiểm thử.
- **Review chéo bắt buộc:** PR có phần AI sinh vẫn phải được thành viên còn lại review (100% PR có review).
- **Đối chiếu công thức:** mã thuật toán CAT phải được so với SRS Mục IV và có ba ca kiểm thử bắt buộc (toàn đúng, toàn sai, xen kẽ).

Nhóm ghi lại 31 lỗi hoặc ảo giác của AI kèm nguyên nhân và cách phát hiện. Bảng 5.4 trích sáu lỗi tiêu biểu.

TABLE: Bảng 5.4. Một số lỗi của AI đã phát hiện và sửa {w=2.0/5.0/4.6/4.4, font=10.5}
| Ngày | Lỗi của AI | Nguyên nhân | Cách phát hiện, xử lý |
| 14/09 | Tự quyết "câu 1 luôn là Từ vựng" và chọn kỹ năng theo `length % 2` mà không hỏi | Suy luận ngược từ ví dụ minh họa | Rà soát tài liệu; người dùng chốt "câu đầu ngẫu nhiên, sau đó luân phiên" |
| 14/10 | Đưa bảng trung gian CSDL thành lớp nghiệp vụ trên sơ đồ lớp | Nhầm mô hình dữ liệu quan hệ với mô hình miền | Review sơ đồ lớp; thiết kế lại bản gọn 3 trang |
| 30/10 | `npm install` ghi đè `resolved` của gói `shared-types` sang giao thức SSH | Hành vi mặc định của npm với phụ thuộc Git | Soát diff `package-lock.json`; chuẩn hóa về HTTPS để CI không cần khóa SSH |
| 11/11 | Đề xuất tin tham số `?sessionId=` trên URL trang thi | Chỉ xét quan hệ dữ liệu, bỏ qua kiểm soát quyền sở hữu | Thành viên còn lại phản biện, chỉ ra lỗ hổng chèn phiên chéo kỳ; thêm `GET /exam-rounds/:roundId/session/current` và bộ test IDOR |
| 18/11 | Cấu hình ioredis mặc định hàng đợi ngoại tuyến, thử lại vô hạn khi Redis tắt làm treo mọi request | Không xét hành vi khi hạ tầng lỗi | Chạy E2E khi không bật Redis thấy đăng nhập treo; đặt `enableOfflineQueue: false`, `retryStrategy: () => null`, thêm bộ lắng nghe lỗi cho 5 dịch vụ Redis |
| 12/12 | Script mô phỏng ép `--seed=` rỗng thành 0, bỏ qua cờ sai chính tả | Dùng `Number("")` mà không kiểm tra đầu vào | Review PR; thêm kiểm tra tham số và báo lỗi |
NOTE: Nguồn: `tracking/AI_USAGE_LOG.md`, mục "Lỗi / ảo giác AI đã tự phát hiện".

Nhật ký AI vẫn còn hạn chế: nhiều dòng thiếu tên thành viên hoặc mã commit liên quan, nhất là các dòng được hợp nhất từ máy cá nhân. Hạn chế này được ghi ở Mục 9.3.

## 5.7. TÀI LIỆU KỸ THUẬT VÀ NỢ KỸ THUẬT
Tài liệu kỹ thuật gồm `README.md`, `CODING_CONVENTION.md`, `OPENAPI.md` và `TECH_DEBT.md` trong mỗi repo mã nguồn; repo `0.docs` chứa SRS, đặc tả ca sử dụng, bộ sơ đồ, kế hoạch kiểm thử và hệ thống nhật ký. Nợ kỹ thuật được ghi có chủ đích, kèm hệ quả và hướng xử lý (Bảng 5.5).

TABLE: Bảng 5.5. Danh mục nợ kỹ thuật {w=1.0/6.6/4.8/3.6, font=10.5}
| # | Nợ kỹ thuật | Hệ quả | Hướng xử lý |
| 1 | Giới hạn tần suất bỏ qua khi Redis lỗi (*fail-open*); nhiều nơi tự mở kết nối Redis riêng | Mất lớp chống dò mật khẩu khi Redis sập | Dùng chung một client; cân nhắc fail-closed cho đăng nhập |
| 2 | `JwtStrategy` đọc CSDL ở mọi request có xác thực | Thêm một truy vấn mỗi request | Bộ đệm ngắn hạn kèm thu hồi khi đổi quyền |
| 3 | Chưa có làm mới, thu hồi token phía máy chủ (`Q-04`) | Token có hiệu lực tới khi hết hạn | Khóa luận |
| 4 | Logic điều phối chọn câu nằm trong `TestSessionController.getNextItem` | Controller dày, khó kiểm thử riêng | Tách thành use case `GetNextItemUseCase` |
| 5 | `findForCAT` tải toàn bộ câu của một kỹ năng rồi sắp xếp trong bộ nhớ | Chậm dần khi ngân hàng lớn | `ORDER BY ABS(irt_b − θ) LIMIT n` trong SQL kèm chỉ mục |
| 6 | Chưa có kiểm thử tải trên Staging; SonarCloud chưa có token | Chưa biết giới hạn thông lượng | Khóa luận, khi có môi trường Production |
| 7 | Lô AI lỗi sau 3 lần thử vẫn ở `GENERATING` (`OBS-02`) | Admin thấy trạng thái sai | Chuyển lô sang `FAILED` khi việc hết lượt thử |
| 8 | 34 câu dữ liệu giả có phương án lộ đáp án vẫn `FINAL_APPROVED` (`OBS-03`) | CAT có thể chọn các câu này | Gỡ khỏi ngân hàng trước khi thi thật |
NOTE: Nguồn: `TECH_DEBT.md` tại `backend@44bd3d3`; `testing/DEFECT_LOG.md` mục quan sát.
