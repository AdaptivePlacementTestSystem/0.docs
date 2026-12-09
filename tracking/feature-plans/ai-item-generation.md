# Kế hoạch triển khai: Sinh, kiểm tra và quản lý lô câu hỏi AI

- Slug: `ai-item-generation`; phạm vi: Tiểu luận (F-11 được truy vết qua F-23–F-28, mức ưu tiên trong SRS còn ghi đề xuất).
- Ngày lập: 2026-11-24; người phụ trách và tuần thực hiện: nhóm xác nhận; trạng thái: kế hoạch, **chưa triển khai**.
- Mục tiêu: sinh câu ứng viên có giải thích, kiểm tra, giao từng câu cho GV A/B và cho phép Admin kiểm tra, import câu đạt vào ngân hàng; chuẩn bị dữ liệu ban đầu có truy vết trong `_data`.
- Nền Git kiểm tra sau fetch: backend `origin/develop` `9b41f7b37fea6b152a8cafdc2e0a5c6a4d4833a7`; frontend `origin/develop` `5234146f187ceeb0292e5ce75ffdc26e340c5714`; ghi nhận SHA mới khi bắt đầu từng nhánh. Không sửa worktree có thay đổi cá nhân; không merge, push hoặc commit khi chưa được yêu cầu.
- Hiện trạng tĩnh: `item-generation` và `llm-gateway` trống; GeminiFlashProvider trả dữ liệu giả kể cả có cấu hình; các nhánh teacher-review/reports và admin kỳ thi/OpenAPI có công việc song song chưa có trong develop tại thời điểm kiểm tra, không sao chép/cherry-pick chức năng khác vào PR này.

## 1. Truy vết nguồn và ràng buộc

- SRS v3.0 Mục IX F-02, F-11, F-23–F-28; Mục 9b, BR-21–BR-28; Mục X, XIV–XV; 03/11 bỏ gói và giao theo từng câu. Tham chiếu `docs-repo/plans/KE_HOACH_SINH_VA_DUYET_DE_AI.md`, `docs-repo/design/class/ClassDiagram.puml`, `SD_03`, `SD_09`–`SD_12`, schema Prisma và `0.docs/tracking/DECISIONS_LOG.md` #41–47, #110–115, #120, #122.
- Các nội dung SRS có nhãn đề xuất/chờ chốt và tên API chưa được coi là quyết định. Những điểm không thống nhất giữa SRS, CD, SQ, Prisma, shared-types và UI phải báo, không âm thầm thay đổi.
- Giao diện HTML người dùng cung cấp là tham khảo: bỏ gói, gửi/ép gửi gói; thay hiển thị theo phân công từng câu. Cách phân bổ, hạn B và phạm vi confirm-all còn cần xác nhận; không coi UI mẫu là quyết định mới.
- G1: xác minh trạng thái cam kết thực tế; không suy luận ngày bắt đầu hoặc tự ký. Rubric: TC2.1 truy vết và đồng bộ; TC2.3 dữ liệu/AI/công sức và nguồn; TC2.4 Git/bảo mật; TC2.5 kiểm thử; TC2.6 CI; không bịa số đo.
- `_data` ngoài repo: dùng dữ liệu theo quyền và quyết định có thể kiểm chứng; không đưa nội dung CLOTH vào repo công khai. Các nguồn về nạp nguyên văn và gửi mẫu còn không nhất quán; DL3 trong kế hoạch P3 ghi nhóm cho phép gửi mẫu CLOTH nhỏ phục vụ học thuật, còn điều khoản nguồn và gói dịch vụ cần kiểm chứng. Không mặc định coi việc cho phép là xác nhận giấy phép. `irt_b` ban đầu chưa hiệu chỉnh; chỉ FINAL_APPROVED được CAT chọn.

## 2. Thiết kế OOP dự kiến, chưa chốt

- Đối chiếu các interface/lớp hiện hành với CD và plan gateway trước khi xác định tên hoặc cấu trúc mới. Kế hoạch gateway ngày 02/10/2026 ghi nhóm chọn LiteLLM sidecar, Gemini chính và nhà cung cấp dự phòng; cần đối chiếu quyết định #39 với môi trường và SRS hiện hành, không tự đảo quyết định. Hướng phân lớp: orchestration tạo lô tách khỏi cổng gọi gateway, kiểm tra nội dung, lưu dữ liệu và worker; DI qua cổng, mock provider trong test. Không lồng khóa/SDK vào controller; giới hạn cấu hình và retry theo chính sách được chốt.
- PostgreSQL là nguồn bền vững; rà schema/migrations và trạng thái job/recovery trước thiết kế. Không tự tạo migration hay chọn mô hình trạng thái mới khi chưa chốt.
- Tách sinh dữ liệu thí điểm offline khỏi luồng nhập ngân hàng thật: phản hồi thô → kiểm tra → GV duyệt → import được cấp quyền. Không đặt dữ liệu chưa duyệt thành `FINAL_APPROVED`.
- Hợp đồng API sau BE-X2 phải đối chiếu spec/backend và FE; nếu OpenAPI chưa merge vào develop, phát triển độc lập trên nền develop và xử lý phụ thuộc sau khi PR nền được chấp nhận, không lấy cả commit liên quan khác.

## 3. Phân rã công việc và điều kiện hoàn thành

Mọi mục chưa đánh dấu là chưa hoàn thành; ước lượng, người phụ trách và ngày do nhóm bổ sung sau khi xác định năng lực. Mỗi đầu việc cần PR/commit và minh chứng tương ứng; không coi test mock là kiểm thử hệ thống thật.

| ID | Đầu việc | Phụ thuộc | Sản phẩm / điều kiện nghiệm thu |
|---|---|---|---|
| P00 | Fetch, xác minh quyền, PR, SHA `origin/develop` cả hai repo và tình trạng nhánh song song; rà instructions, hook, CI và trạng thái worktree | Không | Bảng SHA và PR; không đụng thay đổi cá nhân; ghi chênh lệch so với kế hoạch |
| P01 | Lập worktree/nhánh mới từ `origin/develop` sau fetch: BE `feat/ai-item-generation`, FE `feat/admin-ai-item-generation`; kiểm tra tên nhánh chưa tồn tại | P00 | Hai worktree sạch, merge-base đúng; lựa chọn phân PR dựa vào phụ thuộc thực tế |
| P02 | Đối chiếu SRS/UC/CD/SQ/Prisma/shared-types, schema thực và feature-plan gateway; lập ma trận theo F-ID/actor/trạng thái/endpoint | P00 | Ma trận có nguồn, trạng thái chốt và nợ đồng bộ |
| P03 | Rà tương tác với nhánh teacher-review, báo cáo, kỳ thi/OpenAPI; lập thứ tự PR và xử lý xung đột dự kiến | P00–P02 | Không đưa chức năng của nhánh khác vào PR; điểm phụ thuộc chưa merge có kế hoạch chờ |
| P04 | Chốt các câu hỏi ở Mục 4, mục nào độc lập làm trước; cập nhật G1/weekly chỉ khi có thông tin xác thực | P02 | Quyết định có người, ngày, phương án và đánh đổi; chưa chốt thì dừng phần phụ thuộc |
| D01 | Kiểm kê `_data`, nguồn, điều kiện sử dụng, định dạng, số liệu đo lại và chiến lược dữ liệu ban đầu | P02 | Manifest nội bộ: nguồn, phiên bản, quyền, hash, cấp độ, giới hạn; không sao chép dữ liệu thô |
| D02 | Thiết kế tập đầu vào pilot từ nguồn được phép; gắn CEFR-J và truy vết; đề xuất cỡ mẫu, ngân sách và người duyệt | D01, P04 | Danh sách tiêu chí chọn và ma trận skill×CEFR; không khẳng định 280 câu hoặc KPI đã đạt |
| D03 | Tạo script pilot có thể tái lập, đầu ra phiên bản trong `_data` (không ghi đè), cấu hình và xử lý thất bại; không commit khóa hoặc dữ liệu hạn chế | D02, G01 | Chạy khô với provider giả, kiểm đầu ra và nguồn; log số lượng/model/phiên bản/prompt phù hợp, không chứa bí mật |
| D04 | Sau khi kiểm tra quyền/model/giới hạn chi phí, chạy pilot thật số lượng đã thống nhất | D03, P04 | Phản hồi gốc + bản chuẩn hóa và thống kê thực tế tại `_data`; không tự nhập DB |
| D05 | Xây validator: JSON, 4 lựa chọn khác nhau, đáp án, giải thích, skill/CEFR, giới hạn dữ liệu, trùng lặp; tách tự động khỏi chuyên gia | D03 | Bộ ca đúng/sai/mơ hồ/trùng; dữ liệu lỗi không chuyển bước |
| D06 | GV A duyệt rồi GV B xác nhận theo quy trình đã chốt; ghi kết quả, đánh giá CEFR và nguồn; chỉ đánh giá độc lập bổ sung khi có thiết kế/nguồn lực được chốt; xác định irt_b ban đầu theo quyết định | D04–D05 | Danh sách đã duyệt/loại và bằng chứng con người; calibrated=false cho độ khó chưa đo; không tự nhận review |
| D07 | Đối chiếu và nạp dữ liệu vào DB đích được xác nhận theo luồng đã chốt; chạy dry-run, sao lưu/rollback, idempotency | D06, B08–B09 (hoặc B10 nếu dùng luồng import file) | Báo số dòng thành công/thất bại có thể truy vết, không phá dữ liệu cũ; kiểm lại trạng thái và CAT |
| G01 | Cổng nhà cung cấp: lựa chọn hợp đồng adapter, model thực, structured output, timeout, retry, trần và cấu hình | P02 và quyết định gateway liên quan trong P04 | Có test provider giả và unit lỗi/429/timeout; không gọi API thật trong CI |
| G02 | Kiểm tra Gemini thật bằng câu mẫu không nhạy cảm và hạn mức đã thống nhất | G01 | Bằng chứng mã trạng thái, model/version, chi phí/số token nếu đo được; không ghi khóa/raw nội dung hạn chế |
| B01 | Xác định và thực hiện API tạo lô, phân quyền ADMIN, validate đầu vào, trạng thái và idempotency | P04, G01 | Test vai trò, input sai, lặp yêu cầu, rollback và OpenAPI theo nền hiện hành |
| B02 | Tích hợp worker BullMQ và phục hồi khi dịch vụ ngoài/Redis thất bại theo thiết kế được chốt | B01 | Test retry, timeout, job trùng, khởi động lại, không nhân bản câu hoặc đánh dấu hoàn tất sai |
| B03 | Sinh câu kèm giải thích; kiểm JSON/schema, dư/bù theo cấu hình; ghi phiên bản mô hình và provenance | B02 | Test output sai/cắt cụt/thiếu đáp án, quota và trần; không ghi đè câu hợp lệ |
| B04 | Triển khai C1/C2 và các lớp kiểm tra cứng, trùng T1/T2/T3 theo quyết định về ngưỡng, pg_trgm, embedding | P04; B03 đối với C1, B10 đối với C2 | Test biên và phân loại hard/soft; các thành phần chưa chốt không tự giả là đạt |
| B05 | API danh sách/chi tiết lô và câu, thống kê theo trạng thái/giảng viên, phân trang/lọc và phân quyền | B01 | Test số liệu nhất quán, không lộ câu AI_REJECTED cho sai vai trò, API contract |
| B06 | Giao từng câu A/B, hạn, event ASSIGN, phân công lại/chỉnh hạn theo lựa chọn được chốt; nhắc qua mail/queue | B04–B05, P04 | Test A khác B, role, giao lặp và đồng thời, hạn và nhắc; không có FORCE_SEND |
| B07 | Tích hợp duyệt A/B sau khi nhánh teacher-review được review/merge; xử lý các phát hiện đã nêu: recheck, race, trạng thái kết thúc, phân quyền | B06, PR teacher-review | Test đối kháng/đồng thời, snapshot, trường hợp A loại hết; không sao chép nhánh chưa merge vào PR |
| B08 | C3 và kiểm tra trùng cuối theo nội dung/hash hiện tại, bảo vệ kết quả không còn hiệu lực sau thay đổi | B07, P04 | Test trùng mới phát sinh, kiểm tra lại, hard/soft và trạng thái không hợp lệ |
| B09 | Import cuối có khóa/idempotency, audit, transaction và ràng buộc chỉ câu đủ điều kiện | B08 | Test 2 Admin đồng thời, lỗi giữa chừng, retry, chỉ FINAL_APPROVED vào CAT |
| B10 | Import file/lưới tạm F-24/C2: API, validate, báo lỗi dòng, chỉ lưu khi xác nhận | P04 và phần kiểm tra chung của B04 (không phụ thuộc C2) | Test file lỗi/trùng/thiếu giải thích, vai trò, không mất dữ liệu; triển khai theo PR riêng nếu phụ thuộc |
| F01 | Đọc AGENTS frontend và tài liệu Next tương ứng, kiểm tra UI admin hiện có; thiết kế mapping UI từ HTML sang trạng thái thật | P01–P04 | Bản mapping màn/điều kiện nút, loading/rỗng/lỗi/quyền, có responsive và accessibility |
| F02 | UI tạo lô AI và theo dõi tiến trình nền, không dùng số liệu mock như dữ liệu thật | F01, B01–B03 | Test input/trạng thái/lỗi/quota, thử browser với API test |
| F03 | UI ngân hàng và chi tiết lô, bộ lọc/trạng thái/C1/C2; Admin chỉ xem nội dung theo quyền | F01, B05 | Test phân trang/lọc, trạng thái rỗng, quyền và số đếm; không ép gửi gói |
| F04 | UI phân công từng câu, giao lại/chỉnh hạn theo quyết định; chọn B và kiểm tra A khác B | F01, B06 | Test thao tác, validation, trạng thái hết hạn và 403; không tự dùng dữ liệu giả |
| F05 | Tích hợp màn A/B đã merge, xử lý lỗi/làm mới cạnh tranh và hiển thị chính xác | B07, F04 | Test FE–BE theo actor và trạng thái; kiểm tra snapshot và quyền |
| F06 | UI C3/import, báo kết quả, không giả thành công | B08–B09 | Test điều kiện bật nút, lỗi, loading, lặp và xác nhận thành công |
| F07 | UI import file theo scope F-24 | B10 | Test file, dòng lỗi/trùng, xác nhận và hủy |
| V01 | Cập nhật OpenAPI sau khi nền đã có, sinh kiểu FE theo SHA BE đã review, kiểm breaking change | B01–B10, F02–F07 | Snapshot đúng SHA, pipeline contract pass; ghi giới hạn coverage runtime |
| V02 | Tích hợp DB/Redis thật và browser: từ tạo lô, lỗi AI, A/B, C3 tới import và CAT chọn câu | Các mục liên quan | Bằng chứng tái lập, ca phân quyền, mất Redis/provider, retry và concurrency |
| V03 | Kiểm tra build, lint, typecheck, format, test, secret scan, CI từng PR; đối chiếu snapshot, dependencies và lỗi nền | Trước PR | Link từng workflow/commit, kết quả đo thật, không bypass hook; lỗi nền ghi riêng |
| V04 | Đồng bộ SRS/UC/CD/SQ/Prisma/Shared-types/UI, feature plan, AI_USAGE_LOG và báo cáo tuần theo quyết định đã chốt | Sau từng thay đổi | Bảng từng tài liệu: đã sửa/chờ/không áp dụng; DOCX chỉ sửa theo quyền chỉ dẫn; không ghi người review nếu chưa có |
| V05 | Review chéo, PR vào develop, theo dõi CI; chờ yêu cầu riêng trước push/PR/merge | V01–V04 | Checklist, đối chiếu diff và dependency; kết quả review thực; không push thẳng nhánh bảo vệ |

## 4. Câu hỏi cần chốt trước phần phụ thuộc

### Quyết định người dùng ngày 26/11/2026 cho lần hoàn thiện

- Admin chọn ngày giờ cụ thể cho A và B; hạn B phải sau hạn A. Không tính hạn từ số ngày.
- Quy trình yêu cầu xử lý hết trước hạn; không triển khai lối xử lý hoặc import riêng cho câu quá hạn. Không cần giao lại.
- Chia vòng tròn theo thứ tự câu hiện có, cho phép điều chỉnh trước khi giao.
- T3/G5 không chạy được thì dừng kiểm tra, thông báo rõ và cho thử lại; dùng LiteLLM cấu hình môi trường.
- Tạm dùng ngưỡng T2 mềm 0,65, cứng 0,85 và T3 mềm 0,90 dưới dạng cấu hình.
- Gửi email báo giao việc gồm số câu và hạn; nhắc lúc 08:00 giờ Việt Nam ngày trước ngày hạn. Không áp dụng quy tắc nhắc trước 24 giờ của tài liệu cũ.

| # | Vấn đề | Phương án và đánh đổi | Tình trạng |
|---|---|---|---|
| Q1 | Dữ liệu mẫu và CLOTH | A: CEFR-J/nguồn được phép, không gửi CLOTH: ít phụ thuộc giấy phép, cần kiểm độ bao phủ. B: dùng mẫu CLOTH nhỏ theo DL3 đã ghi: có ví dụ thật, cần đối chiếu điều khoản nguồn và nhà cung cấp; không mặc định nhập nguyên văn. | Chưa chốt cách áp dụng cho phiên triển khai; giải quyết mâu thuẫn README/#115 |
| Q2 | Giao và hạn | A: chọn A/B và hạn từng câu: sát quyết định 03/11, nhiều thao tác. B: chọn nhóm, xem trước chia đều rồi ghi từng câu: tiện hơn, phải chốt thuật toán, mốc hạn và chỉnh tay. | SRS đánh dấu chờ xác nhận |
| Q3 | Bắt đầu vòng B và confirm-all | A: B thấy từng câu ngay sau A duyệt; B: chờ toàn bộ phần A; confirm-all theo lô hoặc toàn hộp việc: phạm vi và cạnh tranh khác nhau. | Ngày 26/11/2026 người dùng chọn B: chờ A xử lý hết phần của mình; xác nhận tất cả áp dụng các câu sẵn sàng trong lô đang chọn. |
| Q8 | Số GV B trong một lô | A: một B chung cho cả lô; B: B khác nhau theo từng câu, linh hoạt hơn nhưng khó quản lý hơn. | Ngày 26/11/2026 người dùng chọn A: một B chung, không thuộc nhóm A. |
| Q4 | Kiểm trùng/embedding, ngưỡng, quota | A: pg_trgm + embedding theo mô hình và ngưỡng được duyệt, tốn hạ tầng/chi phí. B: áp dụng phần đã rõ và chặn giai đoạn phụ thuộc khi thiếu quyết định; ít rủi ro nhưng chưa hoàn tất F-23–F-28. | Q-7–Q-10 cần chốt; không tự bỏ T3/G5 |
| Q5 | Provider dự phòng, nơi xử lý job và lưu provenance | Kế hoạch gateway cũ đã ghi chọn LiteLLM sidecar và chuỗi dự phòng (#39), không tự coi là chưa chọn. A: thực hiện quyết định này, xác minh hạ tầng/cấu hình hiện tại và chọn nhà cung cấp dự phòng. B: đề xuất đổi kiến trúc nếu không khả thi, kèm đánh đổi và chờ nhóm chốt. Lưu vết phải đối chiếu schema; thay đổi schema cần chốt. | Nhà cung cấp dự phòng cụ thể, dịch vụ PostgreSQL và tính khả thi hiện tại chưa kiểm chứng |
| Q6 | Pilot và ngân sách | A: lô nhỏ có giới hạn đã thống nhất, đánh giá trước khi mở rộng. B: sinh đủ ngay, nhanh nếu thuận lợi nhưng tốn chi phí và khó kiểm lỗi. | Chưa chốt kích thước/ngân sách/nguồn và ai duyệt |
| Q7 | Độ khó ban đầu và dữ liệu seed vào DB | A: theo phương pháp nguồn đã được xác nhận, `calibrated=false`; B: phương pháp khác có đối chiếu SRS và GV. Cả hai phải kiểm biên và tác động CAT, không coi nhãn là đo thực. | Q-12 và khác biệt ánh xạ cần chốt |

## 5. Kế hoạch test và tiêu chí hoàn thành

- Unit: parser/validation, provider giả, phân quyền và trạng thái, trùng, phân công, deadline, thống kê, idempotency, nhập và audit.
- Integration: PostgreSQL/Redis thật trong môi trường test tách biệt; retry, crash, transaction và yêu cầu đồng thời; không chạy migration/seed lên dữ liệu chưa xác minh.
- E2E: Admin tạo/import lô → C1/C2 → giao → A sửa/duyệt/từ chối → B xác nhận/loại → C3 → import → CAT chỉ lấy FINAL_APPROVED; kiểm tra dữ liệu chưa duyệt và quyền cấm.
- Contract: OpenAPI BE/FE, schema thực so với response; phải phân biệt các route đã test runtime và chỉ có mô tả hình thức.
- Dữ liệu: GV kiểm độc lập chất lượng/CEFR/đáp án; irt_b, coverage, cost, thời gian, tỉ lệ lỗi ghi số đo thật hoặc N/A; không tuyên bố đã hiệu chỉnh hay đủ KPI.
- Hoàn thành khi các hạng mục trong phạm vi được nhóm chốt, test và CI đạt, có review, tracking và tài liệu đồng bộ hoặc nợ được ghi; merge chỉ do người có quyền thực hiện theo yêu cầu.

## 6. Trạng thái

- [x] Đã lập kế hoạch ban đầu và ghi câu hỏi mở.
- [ ] Các câu hỏi cần thiết đã được nhóm chốt.
- [ ] Đã triển khai và kiểm thử; [ ] CI đạt; [ ] review; [ ] merge.
- [ ] Đã cập nhật báo cáo tuần phù hợp khi xác thực được tuần/người phụ trách.

## 7. Cách thực hiện tuần tự — sổ tay cho người triển khai

> Đây là checklist thực thi bổ sung cho bảng Mục 3. Đánh dấu từng ô khi có bằng chứng, không đánh dấu theo ý định. Không có thời lượng hay người phụ trách mặc định. Một ô hoàn thành không có nghĩa toàn bộ F-ID đã hoàn thành.

### Chặng 0 — Khóa nền, tránh trùng code

- [ ] **0.1** Đọc AGENTS của workspace và repo, rubric, mẫu feature-plan, SRS 9b/X, quyết định 03/11 và các plan liên quan. Ghi phiên bản/ngày, phần đề xuất và phần chốt; đặc biệt `ai-llm-gateway.md` là quyết định LiteLLM ngày 02/10 nhưng Mục 8 về APPROVED/PENDING_REVIEW đã lỗi thời sau thay đổi 14/10–03/11.
- [ ] **0.2** `git status --short --branch`, `git remote -v`, `git fetch origin --prune` ở BE/FE; ghi SHA `origin/develop`, PR đang mở/đã merge và file trùng với teacher-review, OpenAPI, exam-round. Không in `.env` hoặc credential; không thay đổi, stash hay stage phần cá nhân.
- [ ] **0.3** Chỉ khi bắt đầu code: tạo worktree riêng trên nhánh đúng quy ước từ SHA `origin/develop` vừa fetch; nếu tên nhánh đã tồn tại thì kiểm tra và chọn tên khác. Xác minh branch/HEAD/`git status`, hooksPath và merge-base. Chưa tạo worktree trong phiên lập kế hoạch.
- [ ] **0.4** Đọc code thực tại SHA nền và kiểm tra PR phụ thuộc. Mục nào cần chức năng khác chưa có trong develop phải làm độc lập hoặc chờ PR đó vào develop; không thêm commit tính năng khác để chữa xung đột. Sau khi nền thay đổi, fetch và tính lại diff trước từng PR.
- [ ] **0.5** Cập nhật ma trận F-ID → màn hình/role → API → use case → schema → test → tài liệu. Gắn `chưa có`, `có mã`, `đã test`, `chưa kiểm chứng` riêng; liệt kê các câu hỏi ở Mục 4 vào từng ô bị chặn.

**Cổng C0:** SHA, phụ thuộc và nguồn sự thật được ghi; không có thay đổi người dùng trong diff. Nếu chưa rõ phạm vi/thiết kế, trình phương án theo Mục 4 và làm tiếp phần độc lập.

### Chặng 1 — Dữ liệu và pilot có kiểm soát

- [ ] **1.1** Đọc `_data/README.md`, schema các JSONL và số lượng bằng script chỉ đọc; lập manifest tên file, SHA-256, nguồn, điều kiện sử dụng, cách gán nhãn, số lượng và quyền phân phối; không chép nội dung nhạy cảm vào Git hay tracking.
- [ ] **1.2** Đối chiếu dữ liệu CLOTH/CEFR-J với quyết định #41–47, #115 và DL3. Phân biệt `nhóm cho phép gửi mẫu nhỏ` với `nguồn cho phép gửi bên thứ ba`; ghi mâu thuẫn, điều kiện sử dụng và người cần xác nhận. Làm prompt không chứa CLOTH trước trong khi chờ.
- [ ] **1.3** Từ SRS lập bảng nhu cầu theo skill/CEFR; con số kế hoạch ban đầu không phải số câu hiện có. Kiểm tra dữ liệu mẫu đã được GV duyệt và khả năng truy vết; không suy `db_ready` là được import hay `irt_b` là hiệu chỉnh thật.
- [ ] **1.4** Trình cỡ lô, hạn mức token/chi phí và cách sử dụng dữ liệu cho nhóm chốt. Xác nhận model/phiên bản khả dụng và điều khoản dịch vụ hiện hành; thử kết nối bằng dữ liệu vô hại, không ghi khóa trong file, log, commit hay prompt.
- [ ] **1.5** Viết cấu hình và runner pilot tách biệt, đọc biến môi trường khi chạy; mặc định chạy bằng provider giả. Đầu ra mỗi lần chạy vào thư mục mới dưới `_data`, có manifest và mã phiên; không ghi đè dữ liệu gốc. Nếu cần tạo script dùng chung, quyết định vị trí theo cấu trúc repo và plan P3 hiện hành trước.
- [ ] **1.6** Định nghĩa schema ứng viên: nội dung, A–D, đáp án, lời giải, skill, CEFR mục tiêu, topic, nguồn/mô hình theo schema và quyết định được chốt. Kiểm định cấu trúc bằng code, không xem schema JSON là bằng chứng chỉ có một đáp án đúng.
- [ ] **1.7** Kiểm thử lỗi dữ liệu thiếu/sai kiểu, thiếu đáp án, trùng lựa chọn, nội dung rỗng, output cắt cụt, timeout/429, model từ chối và quota. Đo chính xác số tạo/qua lọc/lỗi, token/chi phí nếu provider trả; không giả lập số đo.
- [ ] **1.8** Sau khi các điều kiện được chốt, chạy pilot thật, lưu phản hồi và bản chuẩn hóa có kiểm soát, báo số lượng. Chuyển mẫu cho GV A rồi B theo quy trình; chỉ ghi kết quả được người thực xác nhận. Độ khó và chuẩn CEFR chưa hiệu chỉnh ghi rõ.

**Cổng C1:** có manifest, kiểm thử provider giả và kết quả pilot nếu được thực hiện; không có thao tác nhập DB ở chặng này. Nếu quyền nguồn, quota hoặc người duyệt chưa sẵn sàng thì báo chính xác phần chặn, không đánh dấu hoàn thành.

### Chặng 2 — API sinh lô và kiểm tra ban đầu

- [ ] **2.1** Đối chiếu Prisma trong `origin/develop`: `ItemBatch`, `Item`, `Explanation`, `ItemCheckResult`, `ItemEmbedding`, `ItemReviewEvent`, các enum và migration thực tế; lập bảng trường có/thiếu. Prisma schema tồn tại không chứng minh DB đã migrate; không tự sửa schema hoặc chạy migration.
- [ ] **2.2** Xác minh quyết định LiteLLM, cấu hình local/staging, giấy phép và khả dụng provider dự phòng; vẽ đường `NestJS → cổng/gateway → provider` và lỗi/timeout/quota. Không xóa hay thay giả định dự phòng chỉ vì mới có một khóa.
- [ ] **2.3** Thống nhất hợp đồng sinh/kiểm với phiên bản model, JSON, hạn mức và dấu vết; tạo provider giả và unit test trước, tách lỗi nhất thời, lỗi không hợp lệ và trường hợp hết trần. Không ghi dữ liệu câu hạn chế vào log tập trung.
- [ ] **2.4** Xây API Admin tạo lô trên nhánh BE riêng: kiểm tra role, DTO và giới hạn theo quyết định; tạo bản ghi và enqueue theo cơ chế được chốt. Kiểm 2 request trùng và enqueue lỗi; DB/Redis nhất quán phải được chứng minh bằng test, không dựa vào comment.
- [ ] **2.5** Xây worker sinh câu và giải thích cùng lời gọi, lưu trạng thái/từng kết quả và nguồn; xác định phục hồi khi restart trước khi chạy job thật. Test timeout, JSON sai, 429, retry và giao việc lặp: không trùng item, không báo xong khi thiếu.
- [ ] **2.6** C1: tách luật cứng, kiểm đúng/sai, kiểm trùng, AI check và lưu `ItemCheckResult` gắn hash. T1/T2/T3 và ngưỡng triển khai sau khi chốt; kết quả chưa thực hiện phải hiển thị chưa kiểm, không được biến thành PASS.
- [ ] **2.7** API danh sách/chi tiết lô và câu, filter/phân trang/thống kê; kiểm access ADMIN và data thực trong các trạng thái `GENERATING`, `CHECKING`, `READY_TO_ASSIGN`, `FAILED`, `PARTIAL`. Xác định điều kiện chuyển trạng thái theo SRS, không tự tạo thêm enum.

**Cổng C2:** unit + integration với DB/Redis test được cách ly; HTTP kiểm quyền; spec và minh chứng CI phù hợp với nền hiện tại. Các thành phần còn chờ quyết định phải được ghi tách biệt khỏi phần đã test.

### Chặng 3 — Giao việc, duyệt A/B và C3

- [ ] **3.1** Sau khi chốt Q2–Q3, xây xem trước và giao từng câu: xác minh từng GV TEACHER, A khác B, trạng thái lô, hạn từng vòng; transaction ghi reviewerId/confirmerId, JSON hạn và sự kiện `ASSIGN`. Kiểm `shared-types` thực đang ghim tag, không dùng enum chỉ tồn tại trên nhánh khác.
- [ ] **3.2** Triển khai giao lại/chỉnh hạn cho việc chưa xử lý, ghi audit theo quyết định đã thống nhất. Lịch nhắc email/queue phải test gửi lặp, thay hạn, quá hạn và job mất; không ép gửi gói hoặc tự đổi trạng thái khi quá hạn.
- [ ] **3.3** Kiểm trạng thái PR teacher-review trước tích hợp. Nếu chưa vào develop, nêu dependency và dừng phần tích hợp; nếu đã vào, fetch và tạo/cập nhật nhánh từ nền mới, rà diff thật, không lấy lại các chức năng đã merge.
- [ ] **3.4** Rà lỗi review đã phát hiện: A sửa xong recheck T1–T2/hash; B chỉ xem/sửa đúng quyền; chặn race giữa approve/reject/confirm-all/giao lại; cập nhật trạng thái lô khi A từ chối câu cuối; thống kê đúng sau B xử lý. Với mỗi lỗi: test tái hiện trước, sửa sau khi quyết định phụ thuộc được chốt.
- [ ] **3.5** C3: xác định tập đủ điều kiện, kiểm hiệu lực hash và dữ liệu mới; AI lỗi cứng/soft xử lý theo quyết định đã chốt và lưu lý do tương ứng. Chạy test nội dung sửa sau check, câu trùng mới và concurrent check.
- [ ] **3.6** Import cuối: kiểm trạng thái, C3 còn hiệu lực, điều kiện đủ của từng câu; dùng transaction/idempotency theo thiết kế được duyệt. Test 2 Admin cùng import, lỗi giữa chừng, retry, câu chưa quyết/quá hạn và CAT chỉ lấy `FINAL_APPROVED`.

**Cổng C3:** chạy được luồng đầy đủ trên DB/Redis test, có dữ liệu kiểm thử giả và 2 actor A/B; không coi các thao tác thành công trên mock là bằng chứng dùng được trên DB thật.

### Chặng 4 — Giao diện Admin và luồng nhập file

- [ ] **4.1** Kiểm tra các route có sẵn trên frontend `origin/develop` (`item-batches`, `generate`, `import`, `assign`, `final-check`) và đọc guide Next tương ứng trước sửa; xác định component hiện có là mock hay nối API.
- [ ] **4.2** Dựa trên ba HTML mẫu, lập bảng thành phần: giữ bố cục, loại giao diện `gói`/`ép gửi`, bổ sung chọn GV B, hiển thị theo từng câu và trạng thái thật; bỏ KPI mẫu, giá trị cứng và thông báo thành công giả.
- [ ] **4.3** Sinh lô: form validate theo API đã chốt; hiển thị đang chờ/đang chạy/một phần/thất bại, có loading, lỗi, retry đúng quyền và không gửi trùng. Có test form và kiểm tra trên browser.
- [ ] **4.4** Chi tiết lô/ngân hàng: danh sách, phân trang, lọc, quyền Admin/teacher, trạng thái và đếm từ backend. Phân biệt `FIRST_APPROVED`, `SECOND_APPROVED`, `AI_REJECTED` và `FINAL_APPROVED`; chỉ hiển thị số quá hạn theo định nghĩa được chốt.
- [ ] **4.5** Giao việc và hạn: làm theo quyết định Q2–Q3, validation A khác B, chỉ gửi sau khi xác nhận, xử lý backend trả lỗi/cạnh tranh; không giả lập thành công.
- [ ] **4.6** Màn C3/import: nút và thông báo phản ánh trạng thái/hiệu lực check thật; không coi câu chưa xử lý là đủ điều kiện. Tích hợp màn A/B sau khi PR nền được merge.
- [ ] **4.7** F-24/C2 là luồng riêng: rà thiết kế lưới tạm và API hiện hữu; lên tác vụ riêng cho tải/validate/trùng/xóa dòng/lưu/hết hạn/AI bổ sung giải thích. Cần kiểm trùng giữa các file, làm sạch dữ liệu thử và chống truy cập lưới người khác; không dùng lưới import tài khoản như thể đã là import câu hỏi.

**Cổng C4:** FE dùng contract thật đã được review; các test FE, kiểm thử browser và test liên repo phải ghi kết quả riêng. Không tuyên bố hoàn thành C2 nếu mới xong C1.

### Chặng 5 — Nghiệm thu, tài liệu và Git/CI

- [ ] **5.1** Tạo OpenAPI từ backend đã chọn khi nền BE-X2 sẵn sàng; FE ghim SHA backend, sinh kiểu và kiểm breaking. Ghi endpoint nào mới chỉ khai báo và endpoint nào được kiểm schema runtime.
- [ ] **5.2** Chạy các lệnh phù hợp theo CI thực tế từng repo: build, lint, typecheck, format, test, security/secret scan và contract; đối chiếu lỗi nền bằng chứng, không tự đánh dấu xanh. Không đưa khóa hay dữ liệu hạn chế vào output/PR.
- [ ] **5.3** Test end-to-end với Postgres/Redis và dữ liệu test tách biệt; đo trạng thái khi provider/Redis lỗi, gián đoạn worker, phát lại job, race và quyền actor. Nếu không có môi trường hoặc người review, ghi rõ chưa kiểm.
- [ ] **5.4** Đồng bộ SRS Markdown/DOCX theo quyền, UC, CD, SQ, Prisma, shared-types, UI, kế hoạch và tracking theo thay đổi đã chốt; ghi bảng nợ đồng bộ nếu chưa làm. Cập nhật `AI_USAGE_LOG.md` và weekly khi có thông tin xác thực; không tự xác nhận GVHD.
- [ ] **5.5** Kiểm `git status`, staged diff, secret scan và `origin/develop...HEAD`, bảo đảm PR chỉ có phạm vi của mình. Commit tiếng Việt theo Conventional Commits và hook khi được yêu cầu; push/PR/merge theo yêu cầu riêng, không bypass.

## 8. Thứ tự PR đề xuất và điều kiện chờ

| Thứ tự | PR dự kiến | Nền/cần có trước | Phạm vi review |
|---|---|---|---|
| 1 | BE gateway và provider giả | develop mới + quyết định gateway hiện hành | Cổng gọi, cấu hình, test; chưa cần chức năng teacher-review |
| 2 | BE tạo lô AI và C1 | PR 1 đã merge + quyết định dữ liệu/kiểm tra | API, worker, kiểm tra và danh sách lô; không bao gồm import cuối |
| 3 | BE giao việc và hạn | Nền PR 2 + chốt phân công/hạn | Giao theo câu, audit và nhắc; không copy mã teacher-review |
| 4 | Tích hợp GV A/B | PR teacher-review đã được review/merge + nền PR 3 | Sửa các lỗi tích hợp và bảo vệ cạnh tranh; nếu PR nền chưa có thì chờ |
| 5 | BE C3 và import cuối | PR 4 + quyết định C3/kiểm trùng | Hiệu lực C3, audit, idempotency và bảo vệ CAT |
| 6 | BE import file C2 | Quyết định F-24, các thành phần kiểm tra dùng chung | Lưới câu hỏi và C2; có thể làm song song nếu nền không chồng lấn |
| 7 | FE theo từng phần API | BE tương ứng và contract đã sẵn sàng | Mỗi PR FE ghép đúng API, tránh sửa trùng với teacher/openapi |
| 8 | Dữ liệu thí điểm và nhập test | Chốt nguồn, quota, người duyệt và luồng import | Manifest ngoài repo, dry-run, bằng chứng và báo cáo số đo |

Danh sách PR là đề xuất; chỉ tạo nhánh thực tế sau khi fetch, xem trạng thái PR và xác nhận sự phụ thuộc. Không mặc định có đủ quyền, không tự merge; khi một PR chưa có nền hợp lệ, dừng phần phụ thuộc và tiếp tục phần độc lập.

## 9. Mốc ưu tiên để bắt đầu phiên code đầu tiên

1. Thực hiện **0.1–0.5**, thống nhất Q1/Q5/Q6 cho phạm vi pilot và gateway; các quyết định giao việc chưa chặn việc đọc dữ liệu hoặc viết test provider giả.
2. Thực hiện **1.1–1.7**, **2.1–2.3** trên nhánh đúng nền, chỉ dùng dữ liệu vô hại và provider giả. Chưa dùng dữ liệu hạn chế, chưa gọi provider tính phí hoặc nhập DB.
3. Sau khi có quyết định và cấu hình thực tế, triển khai phần được chốt; chạy **1.8/2.4–2.7** theo phụ thuộc. Những gì chưa sẵn sàng ghi `chưa chạy` thay vì tạm thời cho qua.
4. Trước khi chuyển sang giao việc/A-B, kiểm tra lại PR teacher-review và Q2/Q3; trước C3/import kiểm tra Q4/Q7 và cổng C3.


## 10. Tiến độ triển khai 24/11/2026

- Đã fetch: BE `origin/develop` `9b41f7b37fea6b152a8cafdc2e0a5c6a4d4833a7`, FE `origin/develop` `5234146f187ceeb0292e5ce75ffdc26e340c5714`; GitHub API không trả PR mở tại thời điểm kiểm tra. Hai worktree: `apt-workspace/ai-generation-backend` (`feat/ai-item-generation`) và `apt-workspace/ai-generation-frontend` (`feat/admin-ai-item-generation`), trên develop tương ứng. FE gốc còn 20 tệp cá nhân chưa commit, không sửa.
- Đã lập manifest metadata/hash ngoài repo tại `_data/manifests/kiem-ke-cloth-20261124-121639.json` và `kiem-ke-cefrj-20261124-121728.json`. Mỗi JSONL CLOTH có 81.903 dòng; hai file CEFR-J có 7.799 và 500 dòng. Tình trạng quyền cần đối chiếu, manifest không có nội dung câu hoặc credentials.
- Backend mới tạo `candidate-validation.ts` và 6 test: kiểm đối tượng, nội dung, giải thích, đúng bốn lựa chọn không rỗng/trùng, đáp án A–D, skill/CEFR shared-types và độ dài chủ đề. Đây là kiểm hình thức độc lập, chưa kết nối API/worker/provider, không chứng minh câu chỉ có một đáp án đúng, không thay T1–T3/C1/C2/C3 hoặc GV duyệt.
- Kiểm thử trên worktree BE dùng dependencies đã cài từ checkout hiện có qua junction `node_modules`: 6 test mới và toàn bộ 287 test đạt, build/typecheck/lint/dup đạt; lint có 2 cảnh báo reporting sẵn. Prettier cho 2 file mới đạt. Chưa kiểm CI, DB/Redis thật hay hợp đồng liên repo.
- Đã hỏi lựa chọn pilot (nguồn và giới hạn API) và lựa chọn giao việc/hạn/khả năng B thấy câu; đang chờ phản hồi. Chưa gọi API thật, chưa nạp DB, chưa triển khai gateway/worker/UI và chưa commit/push. Việc này không đồng nghĩa hoàn thành các hạng mục F-23–F-28.


**Tiến độ tiếp theo 24/11/2026:** đã thêm cổng `LlmClient`, adapter LiteLLM `/v1/chat/completions` có timeout, không tự retry và không đưa body lỗi vào exception; thêm use case thử gọi cổng và phân loại danh sách câu theo kiểm tra hình thức. 17 test mới/ liên quan, typecheck và lint đạt (2 cảnh báo reporting cũ); build đã chạy đạt trước chỉnh sửa cuối, chưa chạy lại sau đó. Chỉ test provider giả; chưa đăng ký DI vào NestJS, chưa thiết lập LiteLLM/nhà cung cấp dự phòng, quota/chi phí, chưa có endpoint/worker hoặc C1 và không có sinh dữ liệu thực. Các câu hỏi thiết kế và pilot đã gửi người dùng vẫn đang chờ; không đánh dấu gateway/F-23 là hoàn thành.

**Kiểm tra sau cùng:** backend build thành công và 298 test pass sau thay đổi gateway/use case; chưa có kiểm thử provider thật hay CI GitHub.

**Bổ sung 24/11/2026:** adapter LiteLLM kiểm cấu hình, prompt rỗng/quá dài, giới hạn token đầu ra, timeout, không theo redirect, giới hạn byte khi đọc phản hồi và từ chối phản hồi bị cắt/từ chối; lỗi mạng/body được chuẩn hóa không kèm nội dung. 20 test liên quan, typecheck và lint đạt; lint còn 2 cảnh báo reporting cũ. Các giới hạn là cấu hình bắt buộc, chưa chốt giá trị vận hành. Chưa kiểm provider thật, DI, giới hạn chi phí lô, C1, hay đối chiếu nội dung và CEFR bằng chuyên gia.


**Tiến độ ba màn Admin 24/11/2026:** trong worktree BE/FE trên develop, đã thêm API ADMIN chỉ đọc `GET /item-batches` và `GET /item-batches/:id` (phân trang, số lượng theo trạng thái), BFF allowlist, danh sách và chi tiết lô kết nối API. Nút giao việc và kiểm tra cuối vô hiệu vì nghiệp vụ chưa có. Test BE 27 ca liên quan gồm HTTP với JWT guard giả, xác minh role guard và parse UUID/phân trang; FE 2 test component; BE/FE typecheck và lint đạt (BE còn 2 cảnh báo reporting cũ sau khi bỏ import thừa). Chưa thử DB/Redis thật, frontend/backend liên thông, browser hoặc CI. Màn ngân hàng chưa triển khai vì API phân trang đang đồng thời ở nhánh teacher-item-review; chưa lấy code khác để tránh trùng. Màn giao việc chưa triển khai vì lựa chọn phân công/hạn/thời điểm GV B vẫn đang chờ. API mới/DTO viết tay cần đối chiếu BE-X2/OpenAPI khi nền được merge; chưa thay SRS/UC/SQ/CD và chưa khẳng định ba màn hoàn thành.

**Bổ sung sau kiểm tra:** FE đã có bản đọc ngân hàng theo hợp đồng mảng `GET /items` của develop, mặc định FINAL_APPROVED và lọc tìm kiếm tại trình duyệt; chưa có phân trang/lọc phía server hoặc link chi tiết, cần chuyển theo hợp đồng item-bank được review/merge. Đây chưa phải màn hoàn chỉnh. FE 3 test component và typecheck/lint đạt; BE build đạt, vẫn chưa kiểm DB/browser/CI.


**Tiếp tục 24/11/2026 — ngân hàng và hợp đồng:** frontend đã thêm lọc kỹ năng/CEFR và xem chi tiết câu từ `GET /items` dạng mảng của develop; tìm kiếm và hai bộ lọc này đang chạy tại trình duyệt, chưa phải phân trang phía server. 5 test FE liên quan đạt, typecheck/lint đạt. Nhánh teacher-item-review backend vẫn `70950eb`, develop vẫn `9b41f7b` sau fetch, chưa hợp vào develop; không áp dụng lại code phân trang để tránh trùng lịch sử. Docker daemon không sẵn sàng tại thời điểm kiểm tra, nên chưa chạy DB/Redis thật. Câu hỏi phân công và hạn đang chờ người dùng; không tự ghi quyết định.

**Nợ đồng bộ API (BE-X2 chưa vào develop):** API Admin mới ở worktree hiện có `GET /api/v1/item-batches?page&limit` → `{data,total,page,limit}`, mỗi data có `id,name,source,status,createdAt,_count.items`; `GET /api/v1/item-batches/{id}?page&limit` → `{batch,items,total,page,limit,statusCounts}`. Cả hai chỉ ADMIN; id phải UUID; page mặc định 1, limit mặc định 20, giới hạn 1–100; tham số sai 400, không đủ quyền 403, lô không tồn tại 404. `firstReview/secondReview` hiện là JSON chưa có schema response chính thức; cần sinh DTO/spec từ code và đối chiếu runtime sau khi PR OpenAPI nền được review/merge, không coi bảng tạm là OpenAPI hoàn chỉnh. Kiểm thử HTTP hiện override JWT, không chứng minh xác thực token thật.
