# Kế hoạch triển khai: AI Question Tagging — Tự gán `topicTag` (`F-10`)

- Slug: `f10-ai-question-tagging`
- F-ID (SRS Mục IX): **F-10** (AI Question Tagging — tự động gán `topic_tag` cho câu hỏi khi sinh lô AI)
- Phạm vi: ☑ Tiểu luận (TL)  ☐ Đặc tả Khóa luận (KL) — tích hợp vào phạm vi kiểm thử 22 chức năng TL (chốt `2026-11-28`, `DECISIONS_LOG.md:229`)
- Ngày tạo kế hoạch: `2026-12-11` *(bổ sung tài liệu truy vết cho `F-10` đã triển khai trong `item-generation`)*
- Người phụ trách: Phương (luồng sinh lô `item-generation`) & Đăng (review tích hợp / báo cáo lỗi sai theo chủ đề `ErrorPattern`)
- Tuần thực hiện (link): `tracking/weekly-log/Tuan-11.md`, `tracking/weekly-log/Tuan-12.md`, `tracking/weekly-log/Tuan-13.md`

## 1. Tham chiếu bắt buộc

- SRS: Mục **VI / 6.2** (`items.topic_tag VARCHAR(50)`), Mục **VII** (`error_patterns[].topic_tag`), Mục **IX** (`F-10` — P2), Mục **IXb / 9b.11** (tạo lô AI với `topic_tag` tùy chọn).
- Use Case & Class Diagram liên quan: `UCGV10` (mở rộng luồng tự gán `topic_tag`), `UCADM11` (tạo lô sinh đề AI), `Item.topicTag`, `ItemBatch.topicTag`, `ErrorPattern.topicTag` (`Mo_ta_So_do_Lop_ClassDiagram.md` Mục 2.8, 3.1, 10).
- Interface/pattern có sẵn cần tuân theo:
  - Quy tắc tổng hợp `resolveItemTopicTag(batchTopicTag, candidateTopicTag)` thuần hàm (pure function) trong `item-generation`.
  - Độ dài tối đa 50 ký tự khớp schema `topic_tag VARCHAR(50)` (`Item` và `ItemBatch`).
- Tiêu chí rubric bị ảnh hưởng: TC2.1 (truy vết 100% F-ID `F-01..F-10`), TC2.5 (được tích hợp vào nhóm kiểm thử `ADM` — `tc25-ke-hoach-kiem-thu-phan-mem.md`).

## 2. Thiết kế OOP dự kiến & Hiện thực đã kiểm chứng

- Điểm triển khai thực tế trong `backend/src/modules/item-generation/`:
  - `CreateAiBatchUseCase` (`application/create-ai-batch.use-case.ts`): nhận `topicTag?: string` tùy chọn (validate `<= 50` ký tự, trim hoặc lưu `null` khi bỏ trống).
  - `ProcessAiBatchUseCase` (`application/process-ai-batch.use-case.ts`):
    - Khi tạo prompt sinh câu hỏi gửi `LiteLlmClient` (Gemini), yêu cầu mô hình trả kèm trường `topicTag` ngắn gọn (`snake_case` tiếng Anh, ≤ 50 ký tự) cho từng câu ứng viên.
    - Hàm `resolveItemTopicTag(batchTopicTag, candidateTopicTag)`: ưu tiên `batch.topicTag` nếu Admin chỉ định sẵn chủ đề cho cả lô; ngược lại lấy `candidate.topicTag` do AI tự gán (trim và cắt tối đa 50 ký tự), trả `null` nếu rỗng.
  - Hỗ trợ song song cho câu import/seed: `ParseQuestionSpreadsheetUseCase` (`parse-question-spreadsheet.use-case.ts`) đọc cột `topicTag` từ file Excel; bộ câu CLOTH nền được gắn nhãn loại từ/chức năng (`vocab_*`, `grammar_*`) làm cơ sở gom `ErrorPattern`.
- Điểm mở rộng cho KL: Có thể tách bộ từ điển chuẩn hóa taxonomy `topic_tag` (hoặc gọi `ItemCheckService` kiểm tra danh mục chủ đề chuẩn) trước khi lưu để tránh biến thể tên chủ đề đồng nghĩa giữa các lô AI.
- Rủi ro đã phòng tránh:
  - AI trả về `topicTag` quá dài gây lỗi DB `VARCHAR(50)` → `resolveItemTopicTag` chuẩn hóa `.trim().slice(0, 50)`.
  - Admin nhập sẵn `topicTag` cho lô nhưng AI trả về tag khác → ưu tiên tuyệt đối `batch.topicTag` để bảo đảm tính nhất quán của lô.

## 3. Câu hỏi cần chốt & Quyết định

| # | Câu hỏi | Phương án đã đưa ra & đánh đổi (trade-off) | Quyết định | Lý do chọn | Ngày chốt | Đã nhắc ở báo cáo tuần nào |
|---|---|---|---|---|---|---|
| 1 | Cách gắn `topicTag` cho câu hỏi sinh từ AI khi Admin truyền hoặc bỏ trống `topicTag` của lô (`F-10`)? | (A) Bắt buộc Admin nhập `topicTag` ở mọi lô AI. (B) `topicTag` của lô là tùy chọn; nếu có thì dùng chung cho cả lô, nếu bỏ trống thì yêu cầu AI tự gán `topicTag` (≤ 50 ký tự) trong cùng lời gọi sinh câu `ProcessAiBatchUseCase`. | **B** | Không phát sinh thêm lượt gọi LLM riêng cho tagging và vẫn giữ `ErrorPattern.topicTag` có dữ liệu khi Admin sinh lô tổng hợp nhiều chủ đề. | 2026-11-28 | `DECISIONS_LOG.md:229` / `Tuan-13.md` |

## 4. Kế hoạch test & Kiểm chứng thực tế

- Unit test đã có:
  - `backend/src/modules/item-generation/application/process-ai-batch.use-case.spec.ts` (`describe('ProcessAiBatchUseCase — F-10 AI Question Tagging (topicTag)')`: kiểm tra `resolveItemTopicTag` ưu tiên `batch.topicTag`, fallback `candidateTopicTag` trim gọn, trả `null` khi rỗng, và xác nhận prompt gửi AI có yêu cầu trường `topicTag`).
  - `backend/src/modules/item-generation/application/create-ai-batch.use-case.spec.ts`
- Kiểm thử hộp đen (`0.docs/testing/`): Tích hợp trong nhóm `ADM` (`testing/cases/admin.yaml` — tạo lô AI có/không truyền `topicTag`), theo `DECISIONS_LOG.md:229`.

## 5. Trạng thái

- [x] Đã tích hợp `F-10` vào phạm vi 22 chức năng TL và kế hoạch kiểm thử TC2.5 (`2026-11-28`)
- [x] Đã triển khai trong `item-generation` (`CreateAiBatchUseCase`, `ProcessAiBatchUseCase.resolveItemTopicTag`)
- [x] Test pass (`process-ai-batch.use-case.spec.ts` nằm trong bộ `738/738` unit tests BE trên `develop`)
- [x] Đã cập nhật truy vết Feature Plan & `tracking/weekly-log/Tuan-13.md`
