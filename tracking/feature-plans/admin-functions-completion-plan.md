# Kế hoạch hoàn thiện các chức năng Admin còn thiếu

- Slug: `admin-functions-completion`
- Phạm vi: Tiểu luận — tập trung F-19/F-20 và F-23–F-29 theo SRS hiện hành
- Ngày lập: 2026-11-27
- Trạng thái: Kế hoạch điều phối; chưa chốt người phụ trách, lịch thực hiện hay các quyết định đang mở
- Tệp tiến độ bắt buộc: `tracking/feature-plans/admin-functions-progress.md`
- Kế hoạch kỹ thuật liên quan: `tracking/feature-plans/ai-item-generation.md` (nguồn phân rã chuyên sâu cho F-23–F-28); `tracking/feature-plans/f19-giao-dien-ky-thi.md` (F-19)

> Đây là bản điều phối, không thay thế các feature-plan kỹ thuật. Agent phải đọc SRS, quyết định, code và các feature-plan liên quan trước khi nhận task. Mã trong nhánh/worktree khác không được coi là đã tích hợp vào checkout hiện tại. Không tự chốt thiết kế khi SRS/Class Diagram còn để mở.

## 1. Mục tiêu và tiêu chí hoàn thành

Hoàn thiện các chức năng Admin còn thiếu để người dùng có thể thao tác bằng dữ liệu thật qua UI và API, với quyền phù hợp, test tự động, kiểm thử tích hợp và cập nhật tài liệu/tracking. Không coi route placeholder, mock, schema/OpenAPI đơn lẻ hay test chỉ dùng mock là bằng chứng hoàn tất nghiệp vụ.

### Phạm vi chức năng

| Nhóm | Yêu cầu | Mức rà soát ban đầu ở checkout `apt-workspace` |
|---|---|---|
| Kỳ thi F-19 | Danh sách/tạo đã có một phần BE; sửa, công bố, đóng thủ công, chi tiết/theo dõi và UI cần hoàn thiện | BE controller hiện có GET/POST; một số route FE còn trang khung |
| Danh sách thi F-20 | Tải Excel, lưới tạm theo kỳ, loại dòng lỗi/trùng, xóa dòng/lưới, bấm Lưu mới ghi danh sách | Chưa thấy controller/use-case import roster; route import FE là trang khung |
| Tạo lô AI F-23 | Form Admin, job nền, sinh câu kèm giải thích, C1, tiến độ/lỗi | Trang FE generate là khung; module backend item-generation trong checkout rỗng |
| Import lô câu hỏi F-24 | Tải một/nhiều `.xlsx`, kiểm dữ liệu, lưới tạm, báo lỗi/trùng, C2, bổ sung explanation theo quyết định, lưu tạo lô IMPORTED | Trang FE import là khung; chưa thấy xử lý import câu hỏi trong module backend hiện hành |
| Điều phối lô F-25 | Danh sách/chi tiết/trạng thái; giao từng câu cho A, chọn một B chung khác A; hạn, giao lại/đổi hạn theo quy tắc đã chốt, nhắc và audit | Các route danh sách/giao việc hiện là khung ở checkout; mã đang có ở nhánh khác chỉ là phụ thuộc cần xác minh |
| Duyệt GV A/B | A sửa/duyệt/từ chối câu được giao; B chỉ đọc, xác nhận/loại và confirm-all theo điều kiện | Phụ thuộc xác minh/tích hợp phần teacher-review; không được triển khai bản thứ hai song song nếu đã có code ở nhánh khác |
| C3/import cuối F-28 | Kiểm cuối, xử lý hard/soft, import toàn phần/một phần có audit/idempotency | FE final-check là khung; backend item-generation rỗng trong checkout |
| Theo dõi Admin F-29 và AI_REJECTED | Dashboard hệ thống; tra cứu câu bị AI loại và thống kê theo tầng/GV/lô | Dashboard tổng quan có sẵn; phần xem AI_REJECTED/thống kê cần xác minh và bổ sung nếu thiếu |

Phạm vi loại trừ: thay đổi thuật toán CAT, mở rộng role, viết lại auth, cấu hình hạ tầng production, tự chọn nguồn dữ liệu/bản quyền, hoặc mở rộng sang KL.

### Tiêu chí hoàn thành tổng thể

1. Các F-ID đã chốt trong phạm vi có UI sử dụng API thật; không còn nút thành công giả hoặc dữ liệu mock được trình bày như dữ liệu thực.
2. Quy tắc role và trạng thái được kiểm tra ở backend; Admin không sửa nội dung câu và chỉ câu đủ điều kiện mới vào Item Bank/được CAT chọn.
3. Excel được kiểm an toàn ở biên: định dạng, dung lượng, số dòng, tiêu đề, ô dữ liệu, lỗi/dòng trùng; lưới tạm cô lập theo Admin và loại import, chỉ Lưu mới ghi dữ liệu bền vững.
4. Unit + API/controller + integration với PostgreSQL/Redis test tách biệt; E2E qua browser cho luồng Admin quan trọng. Test mock không thay test tích hợp.
5. Build/typecheck/lint/test/contract/secret scan của các repo liên quan đạt hoặc lỗi nền được nêu riêng, có bằng chứng.
6. SRS, Use Case, diagram/schema/API/UI và tracking được rà soát theo quyết định đã chốt; tài liệu còn nợ được ghi rõ, không tuyên bố đồng bộ khi chưa làm.
7. Mỗi đầu việc trong tracker có trạng thái, agent/người thực hiện, bằng chứng và thời điểm cập nhật; không đánh dấu xong chỉ vì code đã viết.

## 2. Nguồn chuẩn và ràng buộc

- SRS `docs-repo/requirements/SRS_TLCN_v3.0.md`: F-19/F-20/F-23–F-29; IXb 9b.2–9b.19; BR-01…BR-30; Mục X API; mục trạng thái và ma trận quyền. Đầu tài liệu ghi cập nhật Q1–Q8 ngày 27/11/2026; phải dùng bản mới nhất thay cho mô tả lịch sử đã bị thay thế.
- Đặc tả UC `docs-repo/requirements/20261016_MoHinhHoaYeuCau.docx`: UCADM08/09/11–17 và UCGV14/15; đối chiếu bản này trước khi sửa luồng.
- Kế hoạch kỹ thuật lô câu hỏi `0.docs/tracking/feature-plans/ai-item-generation.md`: phân rã gateway, worker, C1/C2/C3, assignment, teacher-review, UI, test, contract và nhiều quyết định/cổng đang mở.
- Kế hoạch kỳ thi `0.docs/tracking/feature-plans/f19-giao-dien-ky-thi.md`: API list/create đã được bổ sung trong kế hoạch; publish/import chưa triển khai theo ghi nhận cũ, cần kiểm lại code hiện tại.
- `0.docs/tracking/DECISIONS_LOG.md`, Class Diagram/schema Prisma thực tế và các quyết định Q1–Q8 mới nhất.
- `0.docs/tracking/AI_USAGE_LOG.md`, weekly-log tuần hiện tại và `tracking/GIT_CONVENTIONS.md` khi chuẩn bị commit.

### Nguyên tắc thiết kế/nghiệp vụ phải giữ

- Admin tạo lô (AI hoặc import), giao việc, theo dõi, kiểm C3 và import; Admin không soạn/sửa câu.
- GV A và GV B là các quyền nghiệp vụ phân công, không phải role mới. B chung của lô, khác các A theo Q1–Q8; áp dụng quy tắc hiện hành về thời điểm B thấy câu, confirm-all và hạn.
- Hạn quá hạn chỉ cảnh báo để Admin xử lý thủ công; không tự loại, tự import hay tự giao lại. Giao lại và đổi hạn là thao tác khác nhau nếu SRS/decision log quy định vậy.
- Câu hỏi đi theo trạng thái một chiều. Không quay câu bị loại về hàng chờ hay để câu chưa duyệt trở thành `FINAL_APPROVED`.
- Import cuối hỗ trợ một phần theo SRS cập nhật; trạng thái lô chỉ `DONE` khi tất cả câu đã kết thúc. Phân biệt `PARTIAL` và `PARTIALLY_IMPORTED`.
- T2/T3/G5, provider, quota, nguồn item, schema và API còn mở thì dừng đúng task phụ thuộc, làm tiếp task độc lập; không tự giả định PASS.
- Không dùng dữ liệu có vấn đề giấy phép trong prompt, test, commit hay môi trường AI bên ngoài khi chưa xác minh quyền.

## 3. Câu hỏi/cổng chặn cần giải quyết trước task phụ thuộc

Agent kiểm tra nguồn hiện hành trước khi coi câu dưới đây còn mở. Nếu đã có quyết định mới hơn, dẫn đúng file/ngày/đoạn trong tracker và tiếp tục; không hỏi lại điều đã chốt.

| Gate | Nội dung cần xác minh | Phần bị chặn nếu chưa rõ | Cách xử lý |
|---|---|---|---|
| G-BASE | Repo/nhánh/commit nền, worktree có sẵn, PR mở/đã merge, file cá nhân | Tích hợp/chỉnh sửa có xung đột | Chỉ đọc trạng thái trước; chọn nền sạch theo workflow dự án; không ghi đè việc cá nhân |
| G-DEC | Quyết định Q1–Q8 trong SRS/DECISIONS_LOG và chênh lệch giữa SRS, Class Diagram, Prisma, shared-types | Schema/API/luồng bị ảnh hưởng | Nêu ít nhất hai phương án + trade-off và hỏi qua AskUserQuestion; ghi quyết định vào plan/weekly log |
| G-EXAM | Quy tắc BR-08 sau công bố, điều kiện publish và hành vi sửa/đóng kỳ | Publish/edit/close | Nếu tài liệu vẫn ghi chờ xác nhận, hỏi trước khi code phần phụ thuộc; không tự thêm transition |
| G-ITEM | Q-9/Q-10/Q-12, T2/T3/G5, model/embedding, ngưỡng, ngân sách và nguồn/dữ liệu | Lọc trùng/AI check/sinh thật/C3 | Theo `ai-item-generation.md`; chỉ làm test/provider giả hoặc phần không phụ thuộc |
| G-API | Hợp đồng BE OpenAPI hiện hành, shared-types release và FE BFF | UI tích hợp/kiểu sinh tự động | Lấy spec từ đúng SHA đã review; xác minh endpoint runtime, không dựa vào schema cũ |
| G-ENV | DB/Redis/SMTP/LLM test an toàn và quyền truy cập | Integration/e2e thật | Dùng môi trường test tách biệt; nếu chưa có thì ghi BLOCKED và tiếp tục task độc lập |

## 4. Phân rã công việc và phụ thuộc

Ký hiệu: **B** backend; **F** frontend; **Q** kiểm thử/QA; **D** tài liệu/điều phối. Task cùng phase có thể chạy song song nếu không chạm cùng file hoặc cùng quyết định. Một agent chỉ nhận các task trong một lane có file scope rõ; trước khi làm phải kiểm tracker và dependency.

### Phase 0 — Khảo sát, khóa nền, ma trận truy vết

| ID | Công việc chi tiết | Phụ thuộc | Hoàn tất khi |
|---|---|---|---|
| P0.1 | Đọc hướng dẫn rubric/tracking, `CLAUDE.md`, SRS IXb/X, Use Case, Class Diagram, Prisma, DECISIONS_LOG và 2 feature-plan liên quan | — | Ghi nguồn/ngày và các chỗ mâu thuẫn vào tracker |
| P0.2 | Kiểm tra `git status`, branch, HEAD, remote, worktree và PR/commit liên quan ở BE/FE; bảo toàn thay đổi cá nhân | — | Có bảng SHA/repo/status; không stage/chỉnh sửa |
| P0.3 | Tìm code thực về item-generation, teacher-review, item-bank, exam-round, user-admin, reporting và BFF; phân biệt code ở checkout với plan/worktree khác | P0.1, P0.2 | Có inventory file/API/test thật; ghi “stub / code / test / runtime” riêng |
| P0.4 | Lập ma trận SRS F-ID/UC/role → UI route → API → use-case → schema → test → evidence | P0.3 | Mỗi mục có trạng thái hiện hành và link file/line |
| P0.5 | Ghi dependency giữa PR/nhánh (OpenAPI, teacher-review, exam-round) và kiểm tra xung đột file | P0.3 | Có thứ tự tích hợp; không lấy code chéo nhánh khi chưa review/merge |
| P0.6 | Đánh dấu các quyết định đã chốt và còn mở; phân task thành “có thể làm” và “chờ quyết định” | P0.1–P0.5 | Không còn task triển khai dựa trên giả định chưa được hỏi |
| P0.7 | Cập nhật tracker bằng hiện trạng đã quan sát, người chịu trách nhiệm để trống nếu chưa được chỉ định | P0.1–P0.6 | Tracker khớp checkout; không biến trạng thái nhánh khác thành DONE |

**Có thể chạy song song:** P0.1 đọc docs và P0.2 kiểm Git. P0.3 sau đó có thể chia một agent BE, một agent FE nếu không sửa file. P0.4–P0.6 là tổng hợp một người điều phối.

### Phase 1 — Xác nhận thiết kế/hợp đồng và nền tích hợp

| ID | Công việc chi tiết | Phụ thuộc | Hoàn tất khi |
|---|---|---|---|
| P1.1 | Đối chiếu schema Prisma thật với entities/bảng ItemBatch, Item, Explanation, ItemCheckResult, ItemEmbedding, ItemReviewEvent, ExamRoundParticipant và trạng thái lô | P0.4 | Có bảng field/enum/constraint thiếu-thừa; không sửa schema trong task kiểm kê |
| P1.2 | So sánh SRS–UC–Class Diagram–Prisma–shared-types cho từng F-ID, ghi sai khác có từ trước | P1.1 | Mọi sai khác gắn nguồn và mức ảnh hưởng; đề xuất thiết kế mới được hỏi riêng |
| P1.3 | Chốt Gate G-DEC/G-EXAM/G-ITEM cần thiết; cập nhật feature-plan chuyên ngành và weekly log nếu có quyết định | P0.6, P1.2 | Task phụ thuộc có quyết định được dẫn chiếu; phần chưa chốt ở BLOCKED |
| P1.4 | Kiểm tra API backend/OpenAPI ở SHA nền và BFF allowlist FE; liệt kê operation/schema thiếu | P0.5, P1.2 | Ma trận operation có method/path/role/status/schema và nguồn |
| P1.5 | Xác minh modules/package/DI hiện có và tránh trùng module/controller/use-case của nhánh khác | P1.1, P1.4 | Có kế hoạch tái sử dụng/tích hợp, không tạo kiến trúc song song |
| P1.6 | Thiết lập dữ liệu test giả hợp lệ, migration/DB test và Redis namespace tách biệt; xác nhận cách chạy không ảnh hưởng dữ liệu thật | G-ENV | Có hướng dẫn test an toàn và kiểm tra kết nối; không dùng dữ liệu thật |

**Có thể chạy song song:** P1.1/P1.4/P1.6; P1.2 sau P1.1 và code inventory; P1.3 chỉ chốt quyết định còn thiếu.

### Phase 2 — Backend kỳ thi F-19 và import danh sách thi F-20

| ID | Công việc chi tiết | Phụ thuộc | Hoàn tất khi |
|---|---|---|---|
| EX2.1 | Đối chiếu controller/use-case/DTO hiện có với GET/POST kỳ thi và role ADMIN; giữ nguyên phần đã có | P1.4, P1.5 | Test hiện tại được xác nhận; khoảng trống được ghi rõ |
| EX2.2 | Bổ sung API sửa kỳ thi theo đúng field/transition SRS; khóa các field không được sửa theo trạng thái | EX2.1, G-EXAM | Unit/API test transition, input sai, 404/403 và cập nhật hợp lệ |
| EX2.3 | Bổ sung publish/công bố; kiểm điều kiện bắt buộc (ví dụ danh sách SV) theo SRS và BR hiện hành | EX2.1, G-EXAM | Test đủ/thiếu điều kiện, trạng thái sai, thao tác lặp và quyền |
| EX2.4 | Bổ sung đóng thủ công/hủy kỳ nếu được SRS cho phép; tái sử dụng `effectiveStatus` làm nguồn quyết định duy nhất | EX2.1, G-EXAM | Test thời gian, close lazy/manual và không cho transition ngược trái đặc tả |
| EX2.5 | Hoàn thiện truy vấn chi tiết kỳ: số lượng/danh sách người dự thi, tiến độ/trạng thái thi theo quy định | EX2.1, F-20 sau khi có | Test phân trang/số liệu và quyền; không lộ dữ liệu ngoài kỳ |
| EX2.6 | Thiết kế adapter/parser Excel roster `.xlsx`: MSSV, ghi chú tùy chọn, header, normalize, kích thước/dòng, zip signature; dùng cấu hình hiện hành | P1.3, P1.5 | Unit test file đúng/sai, header, dòng rỗng, ô công thức và giới hạn |
| EX2.7 | Xây use-case upload/validate roster, kiểm STUDENT tồn tại và chưa tham gia kỳ, trả rejected/existing theo từng dòng | EX2.6 | Unit test lỗi dòng, mã lạ, loại tài khoản sai, duplicate trong file/lưới/DB |
| EX2.8 | Xây Redis grid theo adminId + roundId, TTL làm mới, get/remove/clear, cô lập giữa Admin và kỳ | EX2.7 | Integration Redis kiểm TTL/cross-scope/empty/expired |
| EX2.9 | Xây API lưu roster; kiểm trạng thái kỳ và conflict, ghi liên kết trong transaction và chống lưu đồng thời | EX2.8, EX2.3 | Integration Postgres/Redis kiểm rollback, idempotency, concurrent save |
| EX2.10 | Thêm template Excel roster và route tải về (nếu SRS/UC hoặc quyết định yêu cầu) | EX2.6, G-DEC | File mẫu có header/hướng dẫn giả, mở được bằng ExcelJS test |
| EX2.11 | Cập nhật OpenAPI/DTO/shared types cho quản lý kỳ và roster | EX2.2–EX2.10 | Spec sinh từ đúng backend SHA, contract test khớp runtime |
| EX2.12 | Kiểm API ADMIN-only, actor không đủ quyền, UUID/id không hợp lệ, dữ liệu kỳ không tồn tại | EX2.2–EX2.11 | HTTP test với guard thực tế/test auth hợp lệ; lỗi khớp shared error contract |

**Có thể chạy song song:** EX2.2–EX2.4 chỉ nếu thao tác khác nhau, cùng nhất quán status logic và không sửa cùng file; EX2.6 có thể làm khi EX2.3 đang chờ quyết định; EX2.10 song song EX2.7. EX2.9 phụ thuộc cả grid và luật publish.

### Phase 3 — UI Admin kỳ thi và roster

| ID | Công việc chi tiết | Phụ thuộc | Hoàn tất khi |
|---|---|---|---|
| EX3.1 | Rà route list/new/edit/detail/import hiện tại và BFF; ghi màn nào là stub và API nào chưa có | P0.3, P1.4 | Route inventory chính xác, không thay route khi chưa cần |
| EX3.2 | Kết nối danh sách kỳ với API thật: loading/empty/error, lọc và số thí sinh thực | EX2.1, EX2.11 | Component test và dữ liệu API thật trong browser |
| EX3.3 | Hoàn thiện form tạo/sửa và validation client trùng với DTO/BR | EX2.2, EX2.11 | Test field/time edge cases và lỗi backend |
| EX3.4 | Thêm nút công bố/đóng/hủy theo trạng thái và xác nhận người dùng; không hiển thị thao tác bất hợp lệ | EX2.3, EX2.4 | Component/E2E test mỗi trạng thái, API là nguồn chân lý |
| EX3.5 | Hoàn thiện trang chi tiết kỳ và theo dõi tham gia/dự thi | EX2.5, EX2.11 | Số liệu từ API; loading/empty/error/permission có kiểm tra |
| EX3.6 | Hoàn thiện import roster: file picker, template, kết quả dòng lỗi/trùng, lưới, xóa từng dòng/toàn bộ, lưu và trạng thái | EX2.6–EX2.11 | FE–BE integration + browser; không mất lưới khi lỗi lưu |
| EX3.7 | Kiểm bảo mật BFF: ADMIN session, multipart/size limits, CSRF/cookie policy theo dự án, không log file hay PII | EX3.6 | Test 401/403/413 và kiểm request/log |

**Có thể chạy song song:** EX3.2/EX3.3/EX3.6 sau khi contract liên quan ổn định; EX3.4 phụ thuộc EX3.3/BE transitions.

### Phase 4 — Nền backend lô câu hỏi (F-23/F-24/F-25/F-28)

> Dùng toàn bộ checklist chi tiết trong `ai-item-generation.md` (P00–V05 và checklist chặng 0–5). Bảng này là cổng điều phối, không thay các test/ràng buộc chi tiết ở kế hoạch nguồn.

| ID | Công việc điều phối | Phụ thuộc | Hoàn tất khi |
|---|---|---|---|
| IT4.1 | Xác minh quyết định provider/LiteLLM, nguồn dữ liệu, quyền gửi prompt, quota và ngưỡng; cập nhật tracker gate | P1.3, `ai-item-generation` §4 | Câu hỏi đã chốt hoặc task phụ thuộc được đánh BLOCKED |
| IT4.2 | Hoàn tất contract gateway/provider giả và kiểm timeout/error/structured output/quota theo plan | IT4.1 | Test không gọi API tính phí đạt; provider thật chỉ chạy có phê duyệt/cấu hình |
| IT4.3 | Xác minh schema/migrations thật và transaction/worker recovery cho ItemBatch/Item/check/audit | P1.1, P1.5 | Integration thiết kế được kiểm chứng, migration chỉ trên DB test |
| IT4.4 | Hoàn thiện F-23 API tạo lô AI + job nền, sinh kèm giải thích, C1, lưu trạng thái/provenance | IT4.2, IT4.3 | Test idempotency/retry/failure/partial; không báo thành công giả |
| IT4.5 | Hoàn thiện F-24 parser Excel câu hỏi và validation form: header/field/choice/answer/explanation/skill/CEFR/topic theo spec | IT4.1, IT4.3 | Unit test file/cell lỗi, duplicate, formula, giới hạn, dòng bị loại |
| IT4.6 | Xây lưới tạm import item cô lập theo Admin, gộp nhiều file, remove/clear/TTL; không tái dùng lưới tài khoản | IT4.5 | Redis integration xác nhận tách key/scope/expiry |
| IT4.7 | Chạy C2 và lưu import thành batch source IMPORTED; tạo explanation thiếu chỉ theo quy tắc đã chốt | IT4.5, IT4.6, IT4.2 | Kiểm tra C2 có kết quả/trace; chỉ Lưu mới ghi DB; lỗi không để batch dở |
| IT4.8 | Hoàn thiện API list/detail batch, item, trạng thái/metrics và AI_REJECTED theo quyền | IT4.3, IT4.4, IT4.7 | Query test pagination/role/data scope/accuracy |
| IT4.9 | Hoàn thiện F-25 assign từng câu A, một B chung khác A, deadlines, preview/distribution theo decision, audit | IT4.8, G-DEC | Test A≠B, deadline, batch state, conflict/duplicate assignment và audit |
| IT4.10 | Tích hợp reviewer A/B đã có hoặc xây phần còn thiếu sau khi xác minh nhánh/PR; không tạo bản song song | IT4.9, P0.5 | Test sửa A/reject/approve; B read-only/confirm/remove/bulk và state transitions |
| IT4.11 | Hoàn thiện giao lại/đổi hạn, reason bắt buộc/audit, email notice/reminder, quá hạn chỉ cảnh báo | IT4.9, IT4.10, decision Q mới nhất | Test boundaries, reminder timing/timezone, retry/duplicate mail, no auto-finalize |
| IT4.12 | Hoàn thiện C3 delta/hash validity, hard/soft flags, accept/reject và ngăn import khi report không còn hiệu lực | IT4.10, G-ITEM | Test nội dung sửa sau check, lỗi T3/G5, retry, stale report |
| IT4.13 | Hoàn thiện F-28 final import toàn phần/một phần, audit, transaction/idempotency và trạng thái `PARTIALLY_IMPORTED`/`DONE` | IT4.12 | Integration kiểm 2 Admin đồng thời, retry, lỗi giữa chừng, chỉ item đủ điều kiện import |
| IT4.14 | Đồng bộ OpenAPI, shared-types và FE BFF allowlist toàn bộ operation item-generation | IT4.4–IT4.13 | Contract generation/test từ đúng SHA; no undocumented endpoints |

**Có thể chạy song song:** IT4.2 (gateway) và IT4.5 (parser/validation) nếu contract/schema đã khóa và không chạm file chung; IT4.8 query work có thể độc lập sau IT4.3. Giao việc/A-B/C3/import phải đi theo dependency. Xem PR sequencing tại `ai-item-generation.md` §8.

### Phase 5 — UI lô câu hỏi, import Excel và theo dõi

| ID | Công việc chi tiết | Phụ thuộc | Hoàn tất khi |
|---|---|---|---|
| IT5.1 | Kiểm các route `item-batches`, `generate`, `import`, `assign`, `final-check`, item-bank; loại placeholder/mock khỏi checklist | P0.3 | Có route/API/component matrix |
| IT5.2 | Xây/hoàn thiện danh sách batch: lọc, pagination, trạng thái, số đếm và lỗi | IT4.8, IT4.14 | Component test với loading/empty/error/real contract |
| IT5.3 | Xây/hoàn thiện chi tiết batch: items, nguồn, trạng thái, C1/C2, metrics và cảnh báo | IT4.8, IT4.14 | Data thật; role-sensitive; không lộ dữ liệu ngoài quyền |
| IT5.4 | Xây form tạo batch AI, validate skill/CEFR/topic/N, submit chống double-click và theo dõi job | IT4.4, IT4.14 | FE test + browser tạo lô test, trạng thái success/failure/partial |
| IT5.5 | Xây UI import Excel: template, upload nhiều file, progress, reject/duplicate dialogs, grid, remove/clear/save, expired/error states | IT4.5–IT4.7, IT4.14 | Browser test với file thật giả lập; nội dung không mất sau lỗi |
| IT5.6 | Xây UI phân công theo câu, chọn A/B, preview theo luật đã duyệt, due dates và confirm trước gửi | IT4.9–IT4.11, IT4.14 | Browser tests A≠B, dữ liệu lớn vừa đủ, lỗi/competition |
| IT5.7 | Tích hợp UI teacher-review A/B đã được review/merge; giữ tách quyền Admin và role TEACHER | IT4.10, P0.5 | E2E theo actor A/B; không có nút Admin sửa câu |
| IT5.8 | Xây UI C3/final import với soft/hard results, reason, stale check, partial import, retry | IT4.12–IT4.13, IT4.14 | E2E test các kết quả; thành công chỉ khi API xác nhận |
| IT5.9 | Thêm trang/list/filter xem AI_REJECTED và thống kê lỗi theo tầng/GV/lô nếu thiếu | IT4.8, IT4.14 | API/UI thống kê đối chiếu dữ liệu fixture và quyền ADMIN |
| IT5.10 | Kiểm BFF authentication, upload size, allowlist, error passthrough và không cache PII/file | IT5.4–IT5.9 | Integration/security test và log review |

**Có thể chạy song song:** IT5.2/IT5.4/IT5.5 sau khi API contracts của từng flow chốt; IT5.6/IT5.8 chỉ sau backend tương ứng. Không cho 2 agent sửa cùng route/component đồng thời.

### Phase 6 — F-29 dashboard và rà soát Admin permissions

| ID | Công việc chi tiết | Phụ thuộc | Hoàn tất khi |
|---|---|---|---|
| AD6.1 | So SRS F-29/BR-13 với `GET /reports/overview` hiện có và `OverviewView`; đối chiếu từng metric/status/filter | P0.3 | Bảng metric → query → UI → test; phân biệt endpoint có mã với runtime |
| AD6.2 | Kiểm dữ liệu overview với DB test: số SV đã thi, câu trong bank, lô cần xử lý, kỳ mở, CEFR và 6 trạng thái | AD6.1, G-ENV | Integration assertions với fixture xác định; không dùng số giả |
| AD6.3 | Hoàn thiện bộ lọc kỳ thi theo BR-13 và trạng thái effective; xử lý khi chưa có kỳ/không có dữ liệu | AD6.1, EX2.1 | Test filter và empty state |
| AD6.4 | Rà role matrix ADMIN/TEACHER/STUDENT trên mọi API Admin; kiểm tra FE navigation không thay thế backend guard | P1.4, IT4.14, EX2.11 | Ma trận endpoint + HTTP 401/403 đạt |
| AD6.5 | Kiểm các thao tác nâng/thu hồi Admin, không khóa tự mình/thu hồi Admin cuối; đối chiếu code/test hiện có và ghi residual gaps | P0.3 | Bằng chứng test/API; không thay đổi nếu đã đáp ứng |
| AD6.6 | Rà thông báo lỗi, audit, privacy/logging và PII trên upload, account, exam, item batch | EX3.7, IT5.10, AD6.4 | Không có mật khẩu/file/nội dung nhạy cảm lọt log; audit đúng SRS |

### Phase 7 — Kiểm thử liên thông, browser, tài liệu và nghiệm thu

| ID | Công việc chi tiết | Phụ thuộc | Hoàn tất khi |
|---|---|---|---|
| QA7.1 | Unit suites riêng BE: parser, validation, transitions, repository, services, worker, idempotency | EX2.*, IT4.* | Lệnh/test report có số liệu và commit/sha |
| QA7.2 | API/controller tests: ADMIN vs TEACHER/STUDENT/unauthenticated, invalid UUID/DTO, race/conflict, error contracts | QA7.1 | Các request hợp lệ/không hợp lệ có assertions |
| QA7.3 | Integration PostgreSQL + Redis test tách biệt cho roster, batch import, assignments, final import | QA7.2, G-ENV | Kiểm transaction/rollback/TTL/concurrency; báo rõ nếu môi trường chưa sẵn |
| QA7.4 | Contract test OpenAPI/shared-types/BFF; kiểm route/schema/status/role với backend runtime | P1.4, EX2.11, IT4.14 | Tái lập được từ đúng SHA BE/FE |
| QA7.5 | FE unit/component tests cho loading/empty/error/permission/validation/import progress | EX3.*, IT5.*, AD6.* | Test chạy pass, report ghi rõ |
| QA7.6 | Chạy frontend và backend, dùng browser test golden path: tạo kỳ → roster → publish → theo dõi; tạo lô/import file → giao → A/B → C3 → import | QA7.3–QA7.5 | E2E quay lại được; mỗi thao tác dùng API thật/test, không MSW-only |
| QA7.7 | Kiểm edge cases: file sai/quá lớn/quá dòng, hết TTL, lưới rỗng, duplicate race, job retry, AI provider lỗi, stale C3, partial import, không đủ quyền | QA7.6 | Có test case và kết quả thực; lỗi chặn ghi BLOCKED |
| QA7.8 | Chạy build/typecheck/lint/format/test/security/secret scan/duplication theo CI thực mỗi repo; tách lỗi mới khỏi lỗi nền | QA7.1–QA7.7 | Lưu command/SHA/result; không bypass hooks |
| QA7.9 | Đồng bộ SRS MD/DOCX, đặc tả UC, UC/Class/Sequence/Component/Deployment, Prisma/shared-types, UI description/plans; chỉ sửa nội dung đã chốt | QA7.6, decisions | Có bảng tài liệu: đã sửa/chờ/hoãn + lý do; không tự sửa chuẩn cho đề xuất chưa chốt |
| QA7.10 | Cập nhật AI_USAGE_LOG sau thay đổi tài liệu/code, weekly log đúng tuần, kế hoạch feature và tracker; rà commit/PR evidence | QA7.8, QA7.9 | Nhật ký có ngày/phạm vi/AI sinh/người cần kiểm chứng/commit nếu biết |
| QA7.11 | Review chéo diff, dependency/security, API compatibility và từng tracker DONE; chuẩn bị báo cáo handoff | QA7.10 | Mỗi DONE có bằng chứng; không tự push/merge/commit ngoài yêu cầu và quy tắc dự án |

**Có thể chạy song song:** QA7.1/QA7.5 theo repo/lane; QA7.3 sau BE API ổn định; QA7.9 có thể làm theo từng quyết định đã chốt, không chờ cuối. Browser E2E phụ thuộc tích hợp FE–BE.

## 5. Chia lane cho nhiều AI Agent

| Lane | Phạm vi | Có thể chạy song song với | Không được làm |
|---|---|---|---|
| L0 — Điều phối/kiểm kê | P0.*, P1.2–P1.5, tracker, ghi quyết định | L1/L2 chỉ ở chế độ đọc khi inventory đã giao | Không tự sửa design/chốt quyết định |
| L1 — Exam backend | EX2.1–EX2.12 | L2 UI contract độc lập; L3 item backend nếu file/repo khác | Không sửa item-generation files |
| L2 — Exam frontend | EX3.1–EX3.7 | L1 sau khi contract ổn định; dashboard review | Không mock thành công thay backend thật |
| L3 — Item backend | IT4.1–IT4.14 theo dependency của `ai-item-generation.md` | L1 khi file scope tách; parser test có thể độc lập | Không tích hợp branch chưa review; không dùng provider/nguồn chưa được phép |
| L4 — Item frontend | IT5.1–IT5.10 | L1/L2 ở route khác khi API đã ổn định | Không sửa cùng route/component với agent khác |
| L5 — QA/docs | QA7.*, AD6.*, doc sync | Có thể chuẩn bị test matrix sớm; chạy cuối sau tích hợp | Không đánh dấu PASS bằng mock hoặc suy đoán |

### Quy tắc chia việc/đồng bộ khi chạy song song

1. Coordinator phân ID task và path/file scope; mỗi task chỉ một owner ghi code tại một thời điểm.
2. Agent chỉ bắt đầu khi dependencies DONE hoặc coordinator ghi rõ phần độc lập được phép làm.
3. Mỗi agent cập nhật tracker khi bắt đầu và ngay sau khi xong/bị chặn; chỉ sửa các dòng ID được giao. Tránh hai agent cùng ghi chung một vùng.
4. Trước khi tích hợp, coordinator kiểm status/diff/dependency và quyết định hợp nhất; không lấy commit/worktree khác vào chỉ vì task đã xong ở đó.
5. Agent dừng và báo coordinator nếu phát hiện lựa chọn mở về schema, tên API/module, state machine, workflow hoặc coupling chưa được SRS/CD quyết định.

## 6. Quy trình cập nhật tracker bắt buộc

`admin-functions-progress.md` là sổ trạng thái trung tâm, không phải tài liệu tổng kết tùy chọn.

- Trước khi làm: tìm ID trong tracker; xác nhận dependencies, owner, branch/SHA, file scope; đổi `⬜ Chưa làm` thành `🔄 Đang làm`, ghi agent/người và ngày bắt đầu.
- Sau mỗi task hoàn tất: đổi thành `✅ Hoàn tất` chỉ khi có artifact và bằng chứng phù hợp (file/line, test command + kết quả, API/E2E/CI run, hoặc link commit/PR); ghi ngày, SHA/branch, evidence và residual risk.
- Nếu vướng: đổi thành `⛔ Bị chặn`, ghi gate/đầu vào còn thiếu, phần độc lập có thể làm tiếp, người cần quyết định; không đánh dấu hoàn tất.
- Nếu task không còn cần: `↪ Thay thế` và dẫn task thay thế/lý do, không xóa lịch sử.
- Khi sửa test/code làm task DONE hỏng lại, trả task về `🔄 Đang làm`/`⛔ Bị chặn`, ghi regression.
- Sau khi hoàn tất một batch công việc/phiên: cập nhật bảng tóm tắt, mốc/chặng, blocker, ngày và bằng chứng; cập nhật AI_USAGE_LOG/weekly log theo quy định riêng.
- Mọi thay đổi tracker cần giữ lịch sử trong mục “Nhật ký cập nhật” (ngày, task ID, ai cập nhật, thay đổi trạng thái, evidence); không ghi credential/PII.

## 7. Trạng thái dự kiến của tiến trình

1. Phase 0 hoàn tất trước mọi thay đổi code.
2. Kỳ thi và roster có thể triển khai độc lập một phần với sinh/duyệt câu hỏi.
3. Lô câu hỏi là chuỗi phụ thuộc dài; các câu hỏi về thiết kế/provider/dữ liệu phải được chốt trước từng lát cắt liên quan.
4. Dashboard/permission review có thể làm song song với UI/API khi endpoint ổn định.
5. Nghiệm thu E2E chỉ sau khi có tích hợp backend/frontend; kết quả test unit không được dùng thay thế.

> Không ước lượng thời gian/người phụ trách khi nhóm chưa cung cấp năng lực và lịch. Thứ tự nêu trên là quan hệ kỹ thuật, không phải cam kết lịch.

## 8. Lập bản đồ đồng bộ tài liệu

Mỗi khi thay đổi thiết kế/luồng/API/schema/UI được chốt, tracker phải ghi trạng thái từng mục sau:

| Tài liệu | Rà soát |
|---|---|
| SRS v3.0 Markdown + DOCX | F-19/F-20/F-23–F-29, BR, API, trạng thái, lỗi; DOCX phải được render/kiểm tra trước khi coi đồng bộ |
| Use Case DOCX + Use Case Diagram | UCADM11–17/UCGV14–15 và actor/luồng/ngoại lệ |
| Class Diagram (PUML/Mermaid/draw.io/description) | ItemBatch, Item, audit/review, ExamRound/Participant và quan hệ |
| Prisma schema + migrations + shared-types | Field/enum/constraint/unique/index và cập nhật package contract |
| Sequence diagrams | Luồng Excel grid, save, worker, assignment A/B, C3/import, exam roster/publish |
| UI flow/screen descriptions | Route, form, states, errors, role visibility, BFF/API |
| Feature plans/decision/weekly/AI usage | Câu hỏi chốt, lý do, tiến độ và công cụ hỗ trợ |

Nếu thay đổi chưa được chốt: chỉ ghi đề xuất vào draft/plan và để tài liệu chuẩn nguyên trạng. Nếu không đủ nguồn lực đồng bộ: ghi nợ tài liệu vào weekly log và tracker.
