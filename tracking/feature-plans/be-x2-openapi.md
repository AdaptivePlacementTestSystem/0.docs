# Kế hoạch triển khai: OpenAPI/Swagger cho backend và sinh kiểu cho frontend (BE-X2)

- Slug: `be-x2-openapi`
- F-ID hoặc mô tả vấn đề: nợ kỹ thuật BE-X2 (DECISIONS_LOG #51, #122): FE và BE lệch định dạng response (đã gặp 2 lần), vì DTO response chưa có nguồn sự thật chung. Không thuộc F-ID nghiệp vụ.
- Phạm vi: ✅ Tiểu luận (TL)  ⬜ Đặc tả Khóa luận (KL)
- Ngày tạo kế hoạch: 2026-11-19
- Người phụ trách: (nhóm điền)
- Tuần thực hiện (link): `tracking/weekly-log/Tuan-XX.md` (điền khi bắt đầu)

## 1. Tham chiếu bắt buộc

- SRS: Mục API (định dạng lỗi, phân trang); BR liên quan mã lỗi. Chưa đổi hợp đồng nghiệp vụ ở đợt này.
- Quyết định liên quan: #34 (tách repo), #48 (FE repo riêng), #51 (Swagger + `openapi-typescript`), #122 (`@apt/shared-types` chỉ có Enum, ErrorCode, ApiError).
- Hiện trạng đã kiểm tra (backend `develop`, HEAD `9b41f7b`, 2026-11-19):
  - Chưa có `@nestjs/swagger`; `nest-cli.json` chưa có plugin; `main.ts` chưa có `SwaggerModule`.
  - Lỗi đã chuẩn hóa qua `src/shared/filters/http-exception.filter.ts` (`statusCode, message, error, code?, details?, timestamp, path`); interface này chưa xuất ra cho FE.
  - Response thành công không thống nhất: DTO class, `Paged<AccountView>`, object literal (`{ success }`, `{ grid }`, `{ total }`), `void`, và 7 chỗ `return {…}` chưa có kiểu ở `test-session.controller.ts`.
  - 11 controller; DTO đầu vào dùng `class-validator`.
- Frontend: thư mục `apt-workspace/frontend` hiện không phải git repo, đang trống; chờ URL repo thật.
- Tiêu chí rubric bị ảnh hưởng: TC2.1 (đồng bộ FE/BE), TC2.4 (tổ chức mã), TC2.5 (kiểm thử).

## 2. Thiết kế OOP dự kiến

- Backend:
  - Cài `@nestjs/swagger`; bật plugin trong `nest-cli.json` (`introspectComments: true`) để tự đọc DTO.
  - `SwaggerModule.setup('docs', …)` có `addBearerAuth()`; chỉ mở UI khi không phải production.
  - `ErrorResponseDto` (class) mô tả body lỗi của `HttpExceptionFilter`, dùng chung cho `@ApiResponse` lỗi; đồng bộ với `ApiError` trong `@apt/shared-types`.
  - Tách mọi `return {…}` literal và kiểu inline thành class DTO có tên (response DTO) đặt cạnh DTO của module.
  - `PagedDto<T>` thống nhất `{ items, total, page, pageSize }` (khớp `Paged<T>` hiện có; không bọc envelope).
  - Script `npm run openapi:generate` ghi `openapi.json` mà không cần Postgres/Redis (mock provider bằng module test).
- Frontend (khi có repo): `openapi-typescript` + `openapi-fetch`; script `gen:api` tải `openapi.json` từ nhánh `develop` của backend rồi sinh `src/lib/api/schema.d.ts`; `tsc` trong CI.
- Pattern: Contract-first nhẹ (spec sinh từ mã BE, FE sinh kiểu từ spec), DI giữ nguyên.
- Điểm mở rộng: nếu sau này muốn envelope `{ data, meta }` thì thêm Interceptor toàn cục và đổi decorator response chung; spec đã nằm một chỗ nên FE sinh lại được.
- Rủi ro: (1) sinh spec cần dựng app mà module phụ thuộc Prisma/Redis → phải mock; (2) plugin Swagger bỏ sót kiểu generic/union → cần `@ApiOkResponse` tường minh; (3) bắt buộc commit `openapi.json` đồng bộ → CI chặn bằng `git diff --exit-code`; (4) repo backend public nên spec công khai, không được lộ endpoint nội bộ hay ví dụ chứa dữ liệu thật.

## 3. Câu hỏi cần chốt & Quyết định

**Bổ sung 23/11/2026 — người dùng chốt:** (1) FE ghim spec theo commit/tag và CI riêng cảnh báo lệch develop; (2) giữ client, nối kiểu sinh cho các API đã chuyển đổi; (3) cuốn chiếu, ưu tiên Auth và Test Session; (4) giữ nguyên cấu trúc lỗi và filter hiện tại. Kiểm thử runtime đối chiếu schema chỉ ưu tiên login và các luồng CAT cốt lõi; các endpoint file/ngoài phạm vi chưa được xem là đã bảo vệ. Lựa chọn khác và đánh đổi được mô tả tại `docs-repo/tracking/feature-plans/be-x2-openapi.md` mục 6.3. Không đổi thuật toán CAT hay hợp đồng lỗi.

**Trạng thái triển khai 23/11/2026:** chưa sửa mã. `npm install @nestjs/swagger` và `npm install -D openapi-typescript` thất bại `EACCES` khi truy cập npm registry trong sandbox; cache npm tài khoản cũng bị từ chối truy cập. Các repo vẫn giữ trạng thái trước khi thử cài. Cần môi trường có quyền mạng/npm hoặc hai gói cùng phụ thuộc trong cache truy cập được để tiếp tục; không đánh dấu test/CI pass. BE HEAD kiểm tra `5bac705`, FE `db688d3`; kiểm tra lại trước khi tiếp tục.

**Cập nhật sau khi người dùng cài gói:** đã triển khai phần đầu, chưa hoàn thành BE-X2. Spec giới hạn login, tạo phiên, lấy câu tiếp theo, nộp câu trả lời; FE mới nối kiểu cho next-item/submit, giữ adapter hiện có. Có script sinh spec và kiểu, snapshot FE và CI so khớp; snapshot được tạo từ mã BE chưa commit, chưa có SHA/tag ổn định. Job cảnh báo develop chưa chạy thực tế. Chưa nối kiểu login/start, chưa mô tả toàn bộ Auth/Test Session, lỗi, test runtime so schema, test âm liên repo, pin SHA/tag và kiểm chứng UI/spec với ứng dụng thực. Backend build/typecheck/lint thành công (lint có 2 cảnh báo sẵn tại reporting); 84 test Auth/Test Session pass; FE typecheck/lint và 215 test pass. Các test này không chứng minh contract runtime. Không thay đổi filter lỗi hoặc thuật toán CAT.

**Cập nhật tiếp theo 23/11/2026:** spec đã thêm các route Auth/Test Session và mô tả lỗi HTTP; FE nối kiểu login tại BFF bên cạnh next-item/submit. Test HTTP với provider giả đối chiếu schema login/start/submit pass; kiểm thử hồi quy resume không lộ `correctAnswer`/`irtB` pass; typecheck FE pass và thử đổi `shouldStop` trong kiểu sinh khiến typecheck thất bại. Các test HTTP không thay thế kiểm thử DB/Redis thật, không bao phủ đầy đủ schema. FE còn kiểu viết tay cho active/start/result/review và một số auth; active khi không có phiên BE trả body rỗng, FE/mock đang trông chờ envelope. UI bắt đầu bài chưa có `examRoundId`; result/review cũng có view-model khác response BE. Cần tích hợp các adapter và test trước khi coi BE-X2 hoàn thành. Snapshot chưa pin SHA/tag; CI GitHub và tương thích liên repo trước merge chưa xác minh.

**Cập nhật lát tiếp theo:** đã thêm spec `GET /exam-rounds/mine`, FE hiển thị danh sách kỳ và gửi ID được chọn khi bắt đầu; adapter active xử lý body rỗng và map về view-model; review có adapter kiểm đáp án, mock đã điều chỉnh tương ứng. Backend 98 test Auth/Test Session/Exam Round pass; FE 219 test pass; build/typecheck/lint và HTTP smoke pass (BE lint còn 2 cảnh báo sẵn tại reporting). Chưa kiểm tra trình duyệt/DB/Redis thật. S03 xác nhận bài thi riêng chưa triển khai; còn result và một số auth chưa kết nối kiểu sinh; schema phần skill profile cần đối chiếu dữ liệu thật. Chưa coi BE-X2 hoàn thành.

**Cập nhật kết quả:** FE đã dùng kiểu sinh cho result và adapter; dữ liệu theta/SE/CI hoặc điểm kỹ năng thiếu được hiển thị chưa có, không tự bịa. Mock result/review/active cập nhật theo hợp đồng. Backend 98 test liên quan, FE 220 test pass; FE/BE typecheck và lint pass (BE còn 2 cảnh báo reporting); HTTP smoke ba route pass. Build backend pass; build production FE **thất bại do sandbox không tải được Google Fonts**. Chưa có kiểm thử browser/DB/Redis thật, chưa xác minh CI Github hoặc pin SHA/tag. Route Auth ngoài login và các module khác chưa được nối kiểu sinh; màn S03 xác nhận trước khi thi chưa có. Không đánh dấu BE-X2 hoàn thành.

**Cập nhật 24/11/2026:** inventory phát hiện 47 operation từ các controller được build; toàn bộ có response schema hoặc status không body. CI tái sinh spec + inventory, kiểm tra coverage và so sánh cấu trúc với base để chặn một số breaking change; checker có 5 unit test. FE thêm workflow thủ công typecheck với spec tại SHA BE, quy tắc ngăn thêm generic response viết tay qua `apiRequest`/`apiUpload` và baseline 9 call cũ chưa chuyển; rule có 3 test. FE đã nối thêm kiểu sinh cho quản lý/import tài khoản, kỳ thi admin, `/auth/me`, báo cáo overview/distribution. BE 288 test, FE 220 test pass; kiểm tra HTTP schema vẫn chỉ 3 luồng với provider giả. **Giới hạn:** 47/47 là thống kê hình thức spec, không phải chứng nhận 47 route đúng runtime; checker chưa phát hiện mọi biến thể OpenAPI/security, rule FE không chặn fetch riêng hoặc mọi phép ép kiểu. Chưa pin SHA/tag vì BE chưa commit, chưa chạy workflow GitHub hay kiểm thử DB/Redis/trình duyệt thật. `/items`, profile/history và các call trong `scripts/api-type-debt.json` cần chuyển theo đặc tả thực tế; có lệch phân trang/schema FE-BE tồn tại. Mặc định API key EduZ có hardcode khi thiếu cấu hình: rủi ro bảo mật cần xử lý riêng, chưa đổi hành vi.

**Commit 24/11/2026:** backend `d5d27ccd2cb56a0eaee0810834e882d5b4f32dd3`, frontend `95d9a8c` trên các nhánh `feat/admin-exam-rounds`; snapshot FE đã đối chiếu blob với commit BE. Chưa push, review, merge hay chạy CI trên GitHub. Hook cảnh báo chưa có gitleaks nên chưa quét secret bằng gitleaks tại máy. Các thay đổi FE khác có sẵn không đưa vào commit.

**Đính chính:** theo yêu cầu người dùng, hai nhánh `feat/admin-exam-rounds` đã trở về commit gốc `5bac705` (BE) và `db688d3` (FE), các chỉnh sửa FE chưa commit được giữ nguyên. Hai commit OpenAPI được bảo toàn tạm bằng `refs/codex/openapi-backup` trong từng repo. Hai worktree `apt-workspace/openapi-backend` và `apt-workspace/openapi-frontend` đã checkout nhánh mới `feat/openapi-contract` từ develop local; thử cherry-pick gặp xung đột vì develop thiếu 1 commit BE và 14 commit FE nền. Đã dọn xung đột trong hai worktree mới, chưa áp dụng lại commit; chờ phương án xử lý phụ thuộc. Không kết nối được GitHub để xác minh develop remote mới nhất.

**Bảo mật resume:** use case trả `ItemEntity` chứa `correctAnswer`; controller hiện đã lọc về các trường câu hỏi dành cho sinh viên, có unit test hồi quy. Chưa test HTTP với DB/Redis thực. FE `active-session` đang trông đợi envelope khác kiểu trả BE, và UI khởi tạo bài không truyền `examRoundId` bắt buộc; cần xử lý trong lát tiếp theo.

Phạm vi đầu tiên: Auth `POST /auth/login`, `GET /auth/me`, `POST /auth/change-password`, `/forgot-password`, `/reset-password`; Test Session `POST /sessions`, `GET /sessions/active`, `GET /sessions/:id/next-item`, `POST /sessions/:id/responses`, `GET /sessions/:id/resume`, `/result`, `/review`. Kiểm tra method/status/body thật từng route. BFF login biến đổi response, còn `normalizeNextItem` là adapter runtime FE; không thay chúng bằng ép kiểu. `startSession` FE hiện nhận `examRoundId?` trong khi DTO BE yêu cầu UUID: kiểm tra và sửa ở đợt tích hợp, không coi `tsc` hiện tại chứng minh hai bên khớp.

| # | Câu hỏi | Phương án đã đưa ra & đánh đổi | Quyết định | Lý do chọn | Ngày chốt | Đã nhắc ở báo cáo tuần nào |
|---|---|---|---|---|---|---|
| 1 | Response thành công có bọc envelope chung không? | A: giữ nguyên, ít sửa nhất. B: bọc `{ data, meta }` toàn cục, đổi hợp đồng mọi endpoint, FE và SRS phải sửa. C: chỉ chuẩn hóa phân trang, tách literal thành DTO. | **C** | Swagger sinh kiểu theo từng endpoint nên vẫn bắt được lệch format; tránh đổi hợp đồng toàn hệ thống ở đợt này | 2026-11-19 | chưa |
| 2 | FE lấy `openapi.json` bằng cách nào? | A: commit sang `docs-repo` (thêm bước thủ công). B: artifact/release CI (cần token chéo repo). C: đọc URL staging (CI phụ thuộc staging). D: commit `openapi.json` trong repo backend, FE tải raw từ `develop`. | **D** | Repo backend public (#34), ít hạ tầng nhất; CI backend kiểm tra file không lệch | 2026-11-19 | chưa |

## 4. Kế hoạch test

- Unit test: DTO response mới (hình dạng, `PagedDto`); test cho `ErrorResponseDto` khớp `HttpExceptionFilter`.
- Kiểm tra hợp đồng: test dựng app và so `openapi.json` sinh ra với file đã commit (CI `git diff --exit-code`); kiểm tra mọi route có response 2xx và lỗi được khai báo.
- Case đặc biệt: endpoint `void`/204; upload multipart (`user-import`); endpoint có `@AllowWhenMustChangePassword`; phân trang rỗng.
- Phía FE: `tsc` đỏ khi BE đổi response mà FE chưa sửa (tạo thử một thay đổi giả để chứng minh).

## 5. Trạng thái

- [x] Đang lên kế hoạch (Mục 1–2 đã điền, câu hỏi mở ở Mục 3 đã chốt)
- [ ] Đang code
- [ ] Test pass
- [ ] Đã merge — commit/PR:
- [ ] Đã cập nhật `tracking/AI_USAGE_LOG.md` (phần code; dòng lập kế hoạch đã ghi 2026-11-19)
- [ ] Đã nhắc trong `tracking/weekly-log/Tuan-XX.md` tương ứng (có 2 quyết định)
- [ ] Thêm mục vào `backend/TECH_DEBT.md`
- [ ] Rà đồng bộ tài liệu: SRS Mục API nếu `PagedDto` đổi tên trường; `KE_HOACH_CAU_TRUC_DU_AN.md`; `HUONG_DAN_CI_CD_TU_A_DEN_Z.md` (thêm bước CI spec)

**Cập nhật 24/11/2026 — gộp theo yêu cầu:** OpenAPI đã commit riêng trên `feat/admin-exam-rounds`: BE `0dac52b7b529889efac71681ccf78cb4678b3d27`, FE `c9221a11627999b76bd772126552d2ca5318d4da`; snapshot FE khớp blob spec BE. Backend 288 test, typecheck, lint (2 cảnh báo), build/sinh spec, coverage 47 operation và 3 HTTP smoke giả lập đạt. FE 220 test, typecheck, lint, kiểm tra rule API đạt. Format toàn repo thất bại: BE 63 tệp trước khi sửa format một tệp OpenAPI, FE còn 4 tệp nền tại máy Windows. Build FE dừng với cảnh báo phiên bản Next.js có lỗ hổng; cần xử lý riêng. Hook commit chạy nhưng thiếu gitleaks. Chưa push, PR, CI OpenAPI GitHub hay kiểm thử DB/Redis thật; chưa có review. Các thay đổi FE cá nhân vẫn chưa commit.

**Đính chính commit:** đổi thông điệp sang tiếng Việt theo yêu cầu; BE `01d368132fcd21c8b4981c10a69d98f9e5a748d5` và FE `86636802571fe6d027e2f04551bcb6f8cbd89313` thay hai SHA ở cập nhật ngay trên. Snapshot FE vẫn khớp blob BE; chưa push.

**Tách lại 24/11/2026:** Trên hai worktree riêng, tạo `feat/be-x2-openapi` từ `origin/develop`, mỗi repo một commit: BE `944f1132a4fe525f7bf681f780fb7156e7bfd542`, FE `7a1a15b`. BE giữ 45 operation hiện có, bỏ hai operation quản trị kỳ thi chưa có trên develop; coverage hỗ trợ nợ method/path có lý do và từ chối nợ lỗi thời. GET `/items` vẫn mô tả mảng theo runtime nền; cập nhật phân trang sau khi teacher-review được review và tích hợp. FE ghim blob spec `ea916fb843765d2f7fa02931513b34566c04f2c6` từ commit BE; baseline gồm 34 lời gọi kiểu tay, cần chuyển dần, không coi là đã được typecheck theo OpenAPI. Giữ nguyên các nhánh cũ và thay đổi cá nhân; hai nhánh mới chưa push/review/merge.

Kiểm thử đã chạy: BE build, typecheck, lint (2 cảnh báo nền), format, 282 test cùng coverage, 4 test coverage debt, 5 test breaking-change và 3 HTTP smoke giả; FE typecheck, lint, 248 test cùng coverage, 3 test rule API, đo trùng lặp 1,14% khi loại tệp kiểu tự sinh. FE format toàn repo trên Windows báo 93 tệp (có CRLF ở tệp nền), các tệp liên quan đã kiểm format; build FE biên dịch và tạo trang nhưng thoát lỗi do cảnh báo bảo mật phiên bản Next.js, cần nâng cấp riêng và xác nhận CI GitHub. npm audit: BE 12 lỗ hổng, FE 11 mức vừa. Chưa kiểm DB/Redis/browser thật. Cần xác nhận tệp generate đồng bộ sau merge và cập nhật SHA frontend nếu commit BE thay đổi do squash.

**Nhánh kỳ thi tách riêng:** BE `feat/admin-exam-rounds-clean` trỏ commit chức năng hiện có `5bac705`, trực tiếp trên develop; FE `feat/admin-exam-rounds-clean` commit `e8d06af` chuyển 5 tệp màn hình từ commit chức năng cũ lên develop, không kèm OpenAPI. FE typecheck, lint và 243 test đạt. Hai nhánh này chưa push/review; cần kiểm thử liên thông BE/FE và tích hợp annotation OpenAPI sau khi các PR nền được duyệt.

**Đính chính sau khi người dùng yêu cầu giảm số nhánh:** Hai nhánh `feat/admin-exam-rounds-clean` đã xóa trên GitHub và local sau khi dùng force-with-lease đưa nhánh `feat/admin-exam-rounds` từ xa về BE `5bac705`, FE `e8d06af`; các nhánh OpenAPI `feat/be-x2-openapi` vẫn tách riêng. BE worktree chính đã về `5bac705`. FE worktree chính vẫn ở `8663680` vì `reset --keep` bị chặn bởi thay đổi cá nhân; không stash hay ghi đè, ref GitHub đã là `e8d06af`. Hai SHA trước khi sửa được giữ tại `refs/codex/admin-exam-before-clean`; khi đồng bộ worktree FE cần bảo toàn thay đổi cá nhân. Hook push chạy thành công; chưa có PR hay kiểm thử liên thông thực.

**Đối chiếu 27/11:** commit BE `944f1132a4fe525f7bf681f780fb7156e7bfd542` của nhánh riêng `feat/be-x2-openapi` có 45 operation trong cả spec và inventory. Mốc 47 nêu trong lịch sử ở trên thuộc commit `0dac52b7b529889efac71681ccf78cb4678b3d27` trên nhánh khác; không gán nhầm cho `944f113`. Hai nhánh chưa được xem là đã hợp nhất.
