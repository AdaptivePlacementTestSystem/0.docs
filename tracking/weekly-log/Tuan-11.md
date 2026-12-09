# Tuần 11 (23/11 – 29/11/2026)

## Thành viên tham gia & vai trò tuần này
- Chưa xác định; nhóm bổ sung.
- Phương: tiếp tục rà và đồng bộ tài liệu Q1–Q8 ngày 27/11 với hỗ trợ Codex.

## Công việc đã hoàn thành
- [ ] Ngày 27/11, Codex hỗ trợ triển khai kỳ thi và roster theo quyết định về thời gian; kiểm thử PostgreSQL/Redis, JWT và trình duyệt với dữ liệu giả. Rà bản AI tách biệt, kiểm thử phân công/duyệt/nhập một phần; còn tích hợp, worker, grid câu hỏi, quyền nguồn và đồng bộ tài liệu. Chưa commit hoặc nghiệm thu.
- [x] Ngày 27/11, Phương với Codex sửa ghi chú SRS mâu thuẫn về thời điểm B thấy câu và giao lại DRAFT, cập nhật nhắc hạn, bổ sung audit details trong schema tham chiếu và đánh dấu baseline OpenAPI lịch sử. Chưa hoàn tất đồng bộ DOCX, UC/XMI/ảnh và OpenAPI item-generation; chưa commit.
- [x] Ngày 27/11, Phương với Codex cập nhật mô tả UI S29–S31, các quy tắc giao việc, nhắc hạn, import và API teacher review; còn cần rà những phần UI và bộ tài liệu khác.
- [x] Ngày 27/11, Phương với Codex cập nhật route matrix teacher và bỏ ghi chú sai rằng chưa có mã/test; kiểm tra schema tham chiếu Prisma hợp lệ, vẫn cần rà kiểm thử và các bản tài liệu còn nợ.
- [x] Ngày 27/11, Phương với Codex đối chiếu audit DDL với Prisma và phát hiện SD11 mô tả BullMQ/thay job trong khi dịch vụ thông báo hiện dùng quét định kỳ; cần sửa đồng thời XML và PNG khi có công cụ xuất và kiểm tra.
- [x] Ngày 27/11, Phương với Codex kiểm Prisma schema hợp lệ và giống backend, hai enum shared-types local giống backend; XML parse, Pandoc parse SRS, code fence cân bằng, `git diff --check` và gitleaks lịch sử đạt. CI GitHub và thay đổi chưa commit không được suy ra đã qua secret scan.
- [x] Ngày 27/11, Phương với Codex sao lưu và cập nhật SD11 XML/PNG, thay mô tả BullMQ bằng quét định kỳ theo mã; kiểm XML và xem ảnh. Cần review chéo và kiểm thử scheduler/SMTP thực tế.
- [x] Ngày 27/11, Phương với Codex sao lưu và sinh lại ClassDiagram PUML/Mermaid từ draw.io; Mermaid không còn thuộc tính confirmerId legacy trên Item. Cần review tổng thể sơ đồ.
- [ ] Ngày 27/11, Phương với Codex chuẩn bị bản sao Word SRS/Use Case, sửa bước đầu và render bằng LibreOffice đã cài theo chỉ dẫn người dùng; còn rà nội dung và xem từng trang trước khi cập nhật file chính.
- [ ] Ngày 27/11, Phương với Codex kiểm tra bản vá nhánh OpenAPI: không áp dụng trực tiếp do nhiều xung đột. Đã chuẩn bị bản sao backend và cài Swagger tại bản sao để thử tích hợp; chưa có spec Q1–Q8 trên nhánh hiện hành.
- [x] Ngày 27/11, Phương với Codex sửa thứ tự claim cờ nhắc/gửi mail/commit hoặc rollback trong SD11 theo mã và xuất lại ảnh; cần review chéo.
- [ ] Ngày 27/11, Phương với Codex thử metadata OpenAPI Q1–Q8 trong bản sao backend; build/typecheck/generate và assertions cấu trúc đạt. Cần kiểm HTTP/schema, tích hợp các operation nhánh riêng và CI trước khi đưa vào nhánh chính.
- [ ] Ngày 27/11, Phương với Codex chuẩn bị bản XMI thử nghiệm UCADM07 [KL]; tải Enterprise Architect bị trang kiểm tra trình duyệt chặn, bản trial có watermark; chưa xuất/đồng bộ XMI và ảnh chính.
- [ ] Ngày 27/11, Phương với Codex chạy hai test HTTP trên backend thử nghiệm cho reason và role guard đều đạt; kiểm tra JWT dùng giả lập, DB mock. Word Use Case phát hiện trang lẻ và đang điều chỉnh, chưa nghiệm thu.
- [ ] Ngày 27/11, Phương với Codex đối chiếu JSON Schema và HTTP đổi hạn trong bản sao: reason thiếu hoặc chỉ khoảng trắng bị cả hai từ chối. Chưa tích hợp spec vào nhánh chính hoặc kiểm đủ endpoint.
- [ ] Ngày 27/11, Phương với Codex sửa SRS và route matrix vì xem trước giao việc được FE tính tại chỗ, không có API assign-preview; SD11 đã cập nhật bên dưới, bản Word còn cần nghiệm thu.
- [x] Ngày 27/11, Phương với Codex cập nhật SD11 theo luồng lấy lô và FE tự xem trước, dựng lại ảnh và xem; Word vẫn đang ở bản làm việc.
- [x] Ngày 26/11: tiếp tục Q1–Q8, cập nhật luồng duyệt, đổi hạn có lý do/audit, import một phần, quyền phiên thi, route roundId và một phần SRS/UI/sequence. Kiểm tra lại ngày 27/11: backend 65 file/370 test pass và typecheck pass; frontend 34 file/253 test pass. Chưa xác nhận runtime, migration hay review chéo.
- [x] Bắt đầu BE-X2: sinh OpenAPI cho bốn operation, tạo snapshot FE, nối kiểu next-item/submit và thêm kiểm tra CI cục bộ trong cấu hình. Chi tiết và phần chưa xong: `feature-plans/be-x2-openapi.md`.
- [x] Mở rộng spec Auth/Test Session; kiểm thử HTTP giả lập login/start/submit theo schema, nối kiểu login BFF và lọc đáp án khỏi response resume, có test hồi quy.
- [x] Nối kiểu và adapter FE cho danh sách kỳ, phiên đang làm, bắt đầu, kết quả và xem lại; dữ liệu thiếu không tự suy ra. FE 220 test, BE 98 test liên quan pass.
- [x] Ngày 24/11: inventory 47 operation có schema thành công/status rỗng, thêm kiểm tra coverage/breaking change và kiểm tra nợ kiểu FE; FE 220 test, BE 288 test pass. Đây chưa phải xác minh runtime toàn bộ API.

- [x] Ngày 27/11, Phương và Codex thử metadata OpenAPI item-generation trong bản sao backend: 17 operation có schema phản hồi 2xx; typecheck, build, Swagger Parser và 372 test đạt. Chưa hợp nhất 47 operation cũ, chưa tích hợp source/CI; không xác nhận DB hoặc SMTP thật.

- [ ] Ngày 27/11, Phương với Codex so sánh bản nháp Word Use Case với bản gốc và bổ sung lại các tiêu chí, ví dụ và chi tiết bị mất; render lại bản tạm. Chưa duyệt đủ từng trang và chưa cập nhật bản chính.

- [x] Ngày 27/11, Phương và Codex xác minh commit BE `944f113` có 45 operation; mốc 47 thuộc commit `0dac52b` lịch sử. Bản sao thử hợp nhất có 62 operation, validator, breaking check cấu trúc và 373 test đạt; chưa tích hợp vào source hay xác minh CI.

- [ ] Ngày 27/11, Phương với Codex đánh giá hai bản Word nháp: cấu trúc bảng và 42 công thức SRS được giữ, nhưng còn mâu thuẫn Q1–Q8, route cũ, thiếu dòng lịch sử và chưa xem đủ 117 trang render; không thay bản chính.
- [ ] Ngày 27/11, Phương với Codex chỉnh tiếp SRS Markdown theo Q1–Q8, thêm POST /api/v1/sessions, sửa mô tả package/reminder/assign preview và revision history. Chưa hoàn tất vì quyền công cụ chặn sửa script tạm trước khi ghi đè bản nháp; chưa render hay thay hai DOCX chính. AI Usage Log đã ghi; cần tiếp tục từ script làm việc sau khi cho phép ghi script/backup an toàn.

- [x] Ngày 27/11, Phương với Codex thêm quy tắc bỏ qua bản nháp mới trong `drafts/`; file đã được Git theo dõi vẫn giữ nguyên.

- [ ] Ngày 27/11, Phương với Codex rà bản đề xuất Q1–Q8 và API gửi Phương: làm rõ vòng đời lô, đổi B, hủy câu, tương thích API và các điểm chờ Đăng/Phương xác nhận. Chưa thay quyết định chung hoặc triển khai mã.

- [ ] Ngày 27/11, Phương với Codex rà bản (1) đề xuất Q1–Q8: đã kiểm tra biên bản 25/11 trong commit remote `5742d42`, ghi ma trận khác biệt và các điểm kỹ thuật cần Phương xác nhận; chưa ban hành quyết định nhóm.

- [ ] Ngày 27/11, người dùng chỉ đạo chốt C1–C8 và các chi tiết Q1–Q8; Phương với Codex ghi nhận tại `decisions/20261127_BO_SUNG_Q1_Q8_VONG_DOI_LO_VA_API.md`. Cần đồng bộ code/tài liệu và review chéo; chưa xác minh chữ ký cá nhân, chưa khẳng định đã triển khai.

- [ ] Ngày 27/11, Phương với Codex bổ sung ghi nhận Q1–Q8 sau đánh giá: FAILED khi lô rỗng do lỗi, quyết lại cờ sau C3 stale, giới hạn quyền B cũ, transactional outbox và giữ batchRevision; còn đồng bộ tài liệu và mã.

- [ ] Ngày 27/11, Phương với Codex cập nhật một phần SRS Markdown/UI/kế hoạch theo quyết định bổ sung; còn rà mâu thuẫn, Word, sơ đồ và kiểm chứng.

- [ ] Ngày 27/11, Phương với Codex tiếp tục sửa SRS/UI/kế hoạch và tạo bản Word thử; Word, sơ đồ và hợp đồng API vẫn cần kiểm chứng/đồng bộ.

## Đối chiếu với khối lượng cam kết
- Chưa đo; nhóm bổ sung.

## Vướng mắc / rủi ro phát sinh
- Đồng bộ Q1–Q8 còn dở: cần kiểm thử PostgreSQL/Redis, email và trình duyệt; migration chưa chạy trên PostgreSQL thật. SRS Markdown đã được cập nhật một phần theo Q1–Q8; SRS DOCX chưa ghi được do công cụ chặn ghi đè binary, Use Case Word chưa sửa; XMI Use Case mã Windows-1252 chưa chuyển đổi/render; class Draw.io đã chứa các enum Q1–Q8 nhưng mô tả còn các dòng legacy cần rà, PUML/Mermaid chưa sinh lại vì thao tác ghi đè bị chặn; ảnh class/sequence chưa xuất/xem lại. OpenAPI có nhánh riêng `feat/be-x2-openapi` BE `944f1132a4fe525f7bf681f780fb7156e7bfd542`, FE `7a1a15b`, chưa merge; shared-types local có `PARTIALLY_IMPORTED`/`UPDATE_DUE_DATE` chưa commit/tag, consumers còn pin `v3.0.0`; OpenAPI item-generation chưa có. Nợ tiếp theo cần tool ghi DOCX, export XMI và generator diagram có quyền ghi; chưa commit đợt tài liệu này.
- Spec chưa được ghim SHA/tag vì backend chưa commit; chưa kiểm thử hợp đồng với DB/Redis hay CI GitHub. Các view-model FE còn lệch BE được ghi trong feature plan.
- Build production FE bị chặn tải Google Fonts trong sandbox; chưa kiểm thử trình duyệt. Màn xác nhận S03 riêng chưa có; cần rà SRS/UI và đồng bộ tài liệu đối với thay đổi response resume, luồng chọn kỳ và adapter kết quả.
- Guard EduZ có API key dự phòng hardcode khi cấu hình thiếu; cần xử lý và kiểm chứng riêng. Còn 9 call FE dùng kiểu viết tay trong baseline và các workflow GitHub chưa được chạy thật.

## Thay đổi thiết kế & lý do
- Ngày 27/11, Phương cùng Codex cập nhật SRS Markdown, UI và kế hoạch theo quyết định bổ sung về thay B, hủy tồn đọng, preview có revision và C3; đã tạo bản Word thử. Còn rà từng trang Word trước khi thay bản chính, đồng bộ XMI/class/sequence và tích hợp OpenAPI/shared-types; các hợp đồng đích chưa được xác nhận là runtime.
- Ngày 26/11: một GV B chung tại `ItemBatch.confirmerId`; B thấy câu ngay sau A duyệt; comment bắt buộc khi loại; `CONFIRM_ALL` và đổi hạn có audit cấp lô; nhắc 08:00 ngày trước hạn; cho phép `PARTIALLY_IMPORTED`; Admin không thao tác phiên thi. Lý do và lựa chọn xem `docs-repo/tracking/feature-plans/dong-bo-review-q1-q8.md`. Người dùng chọn API đổi hạn bắt buộc `reason`; triển khai và kiểm chứng đang tiếp tục, chưa merge.
- Người dùng chọn chỉ giao lại GV A cho câu DRAFT, giữ B và kết quả đã duyệt; API và giao diện đã bổ sung, test đơn vị liên quan đạt; cần kiểm thử tích hợp và review chéo.
- Người dùng chọn snapshot spec ghim phiên bản, CI cảnh báo develop; giữ client và filter lỗi; chuyển đổi cuốn chiếu Auth/Test Session. Đánh đổi và công việc còn lại xem feature plan.
- Ngày 27/11: snapshot Admin AI bổ sung chia tối đa 50 câu/lô, trần 250 lượt AI, job có lease, phân công/giao lại và thử lại thông báo; test backend, frontend, PostgreSQL/Redis và browser import đạt như tracker Admin. Chưa tích hợp với worktree kỳ thi hoặc nghiệm thu toàn luồng; cần review và xác minh Gemini thực tế.
- Đã sửa một phần nhận xét Admin: lọc báo cáo theo kỳ, thống kê lỗi, quyền câu hỏi và quyền xác nhận B trong snapshot; còn nợ tích hợp, contract, kiểm thử DB báo cáo và nhiều endpoint/màn hình theo tracker.
- Ngày 28/11: Phương chốt quy trình kiểm thử TC2.5 — lưu Test Case dạng YAML trong `docs-repo/testing/cases/` + script sinh `TLCN_TestCases.xlsx` (kèm sheet `Summary`), dùng GitHub Issues tập trung trên `AdaptivePlacementTestSystem/0.docs` làm Bug Tracker (xuất `DEFECT_LOG.md` theo Bảng 6.2), phân công Đăng (`STU`/`TCH`), Phương (`ADM`), làm chung (`AUTH`). Đã cập nhật `feature-plans/tc25-ke-hoach-kiem-thu-phan-mem.md` và `DECISIONS_LOG.md`.

## Nợ đồng bộ tài liệu

- `requirements/SRS_TLCN_v3.0.docx` và `requirements/20261016_MoHinhHoaYeuCau.docx` chưa đồng bộ RosterImportEvent; cần con người cập nhật và duyệt.
- `design/class/TLCN.drawio.xml`, ảnh PNG class và nguồn sinh `.puml`/`.mmd` chưa cập nhật: chạy generator cũ có thể ghi đè RosterImportEvent. Cần cập nhật nguồn và xuất/duyệt lại ảnh.
- S23: Phương đã chốt dùng operationId từ snapshot backend; UI MD đã cập nhật. Cần review tích hợp và đồng bộ bản Word.
- BR-08/BR-12 trong patch đã được đối chiếu với nội dung tương ứng trên develop; không áp ghi đè bản mới.

## Cập nhật AI Usage Log tuần này?
- [x] Đã ghi phiên Codex 23/11; nhóm đối chiếu các phiên khác trong tuần.

## Kế hoạch tuần tiếp theo
- Hoàn thiện Auth/Test Session, test HTTP/schema, kiểm tra an toàn resume, pin spec sau merge và xác minh CI.

## Xác nhận
- Sinh viên: _____________ Ngày: _______
- GVHD (chữ ký/email xác nhận): _____________ Ngày: _______


## 2026-11-28 — S23: operationId theo snapshot lưới

Phương chốt giữ cơ chế thực tế: backend tạo và trả `operationId` theo snapshot lưới; frontend S23 sử dụng mã này khi Lưu và giữ nguyên khi thử lại cùng snapshot. Không sinh mã mới riêng khi bấm Lưu. Lý do: thống nhất hợp đồng và tính idempotency với mã hiện hành; cần review tích hợp.
