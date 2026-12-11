# Kế hoạch triển khai: AI Tutor Explainer & Bảo vệ lời giải (`F-05`)

- Slug: `f05-ai-tutor-explainer`
- F-ID (SRS Mục IX): **F-05** (AI Tutor Explainer — giải thích đúng/sai sau bài thi, sinh sẵn cùng lô câu hỏi, không lộ đề)
- Phạm vi: ☑ Tiểu luận (TL)  ☐ Đặc tả Khóa luận (KL) — đối chiếu bảng "Must-Have TL vs Spec KL", SRS Mục XIV
- Ngày tạo kế hoạch: `2026-12-11` *(bổ sung tài liệu truy vết chuẩn hóa `F-05` sau `DC-31`, `DG-02` và `Q-01` PA-B; thay thế phần thiết kế lazy cũ của `F-05` trong `ai-llm-gateway.md`)*
- Người phụ trách: Đăng (review/bảo vệ P0-2 `Q-01`) & Phương (`ai-explainer` / `DG-02`)
- Tuần thực hiện (link): `tracking/weekly-log/Tuan-12.md`, `tracking/weekly-log/Tuan-13.md`

## 1. Tham chiếu bắt buộc

- SRS: Mục **IX** (`F-05`), Mục **IXb / 9b.11** (giải thích AI sinh cùng lúc sinh câu hỏi hoặc sinh bù nhóm khi import, lưu bảng `explanations`), Mục **X** (`GET /api/v1/sessions/:id/review`; đã xóa `GET /api/v1/explanations/items/:itemId`), Mục **XV / 15.3** (Item Protection).
- Class Diagram liên quan: `Explanation`, `Item`, `TestSession` (`Mo_ta_So_do_Lop_ClassDiagram.md` Mục 3.2).
- Interface/pattern có sẵn cần tuân theo:
  - Mọi lời gọi LLM đi qua `llm-gateway` (`LiteLlmClient` + `resolveGatewayConfig()`, `DG-02`), không hardcode chuỗi stub.
  - Chuẩn cấu trúc lời giải JSON v1 (`ExplanationContentSchema`: `{ v: 1, general, options: { A, B, C, D } }`, tương thích ngược chuỗi văn bản thuần cũ).
- Tiêu chí rubric bị ảnh hưởng: TC2.1 (đồng bộ thiết kế–mã), TC2.3 (ghi model thật, không bịa nội dung), TC2.4/TC2.5 (bảo mật Item Protection).

## 2. Thiết kế OOP dự kiến & Hiện thực đã kiểm chứng

- Class/Module thực tế:
  - `backend/src/modules/ai-explainer/infrastructure/providers/gemini-flash.provider.ts` (`GeminiFlashProvider` gọi `LiteLlmClient` qua `resolveGatewayConfig()`, có fallback cấu trúc an toàn khi thiếu key/lỗi mạng; export từ `AiExplainerModule`).
  - `backend/src/modules/item-bank/application/use-cases/generate-explanation.use-case.ts` (`GenerateExplanationUseCase` dùng `GeminiFlashProvider` cho phía Admin/Import).
  - `backend/src/modules/item-generation/application/process-ai-batch.use-case.ts` & `parse-question-spreadsheet.use-case.ts` (sinh lời giải cùng lúc sinh lô `AI_GENERATED` và sinh bù cho câu import thiếu giải thích).
  - `backend/src/modules/test-session/application/use-cases/get-session-review.use-case.ts` (`GetSessionReviewUseCase` — `GET /api/v1/sessions/:id/review`: kiểm tra `REVIEW_ENABLED`, quyền `STUDENT` chủ phiên, trạng thái `SessionStatus.COMPLETED`, rồi đọc `item.explanation` từ DB).
  - Frontend: `frontend/src/lib/explanation.ts` + `frontend/src/features/result/review-view.tsx` (hiện lời giải chung + giải thích từng phương án A–D, tab `"Chỉ câu sai"` có trạng thái rỗng khi 0 câu sai).
- Rủi ro đã phòng tránh:
  - Lộ đáp án/lời giải khi đang thi qua endpoint rời `/explanations/items/:itemId` → đã xóa hẳn controller & `ExplainItemUseCase` theo `Q-01` PA-B (`backend#24`), chỉ giữ `AiExplainerModule` export `GeminiFlashProvider` cho `ItemBankModule`.

## 3. Câu hỏi cần chốt & Quyết định

| # | Câu hỏi | Phương án đã đưa ra & đánh đổi (trade-off) | Quyết định | Lý do chọn | Ngày chốt | Đã nhắc ở báo cáo tuần nào |
|---|---|---|---|---|---|---|
| 1 | Thời điểm sinh lời giải AI (`DC-31`)? | (A) Sinh lazy mỗi lần SV bấm xem. (B) Sinh cùng lúc sinh lô câu hỏi / sinh bù khi import, lưu 1 bản/Item dùng chung mọi SV. | **B (`DC-31`)** | Tiết kiệm chi phí API, phản hồi tức thì khi SV xem review, GV A/B kiểm duyệt được cả lời giải. | 2026-10-14 | `Tuan-05.md` |
| 2 | Thay thế chuỗi stub trong `GeminiFlashProvider` (`DG-02`)? | (A) Giữ stub cho ổn định. (B) Nối `LiteLlmClient` qua `resolveGatewayConfig()`, giữ fallback khi lỗi mạng/thiếu key. | **B (`DG-02`)** | Khớp SRS mọi lời gọi LLM đi qua LLM Gateway, không còn dữ liệu giả. | 2026-12-02 | `Tuan-12.md` |
| 3 | Xử lý endpoint rời `GET /api/v1/explanations/items/:itemId` (`Q-01` / `P0-2`)? | (PA-A) Khóa quyền & trả 404 giữ contract. (PA-B) Xóa hẳn endpoint & cập nhật OpenAPI/FE types. (PA-C) Khóa TEACHER/ADMIN giữ lazy. | **PA-B (`Q-01`)** | FE không dùng endpoint này; xóa dứt điểm bề mặt lộ đáp án và đường sinh lazy trái SRS 9b.11. | 2026-12-10 | `Tuan-13.md` |

## 4. Kế hoạch test & Kiểm chứng thực tế

- Unit test đã có:
  - `backend/src/modules/ai-explainer/ai-explainer.module.spec.ts`
  - `backend/src/modules/ai-explainer/infrastructure/providers/gemini-flash.provider.spec.ts`
  - `backend/src/modules/item-bank/presentation/item-bank.controller.spec.ts`
  - `frontend/src/features/result/review-view.test.tsx` (kiểm tab `"Chỉ câu sai"`, trạng thái 0 câu sai, render lời giải A–D)
- Edge cases: phiên chưa `COMPLETED` gọi `GET /sessions/:id/review` bị chặn `400/403`; GV/Admin hoặc SV khác gọi review bị chặn `403`; `REVIEW_ENABLED=false` trả `403 REVIEW_DISABLED`; câu không có `explanation` hiển thị `"Câu này chưa có giải thích."`.

## 5. Trạng thái

- [x] Đã đồng bộ thiết kế (`DC-31`, `DG-02`, `Q-01` PA-B)
- [x] Đã triển khai & gỡ bỏ hoàn toàn endpoint `/explanations/items/:itemId`
- [x] Test pass (`738/738` BE unit tests trên `develop`, `review-view.test.tsx` FE)
- [x] Đã merge — PR `backend#17`, `backend#24` (`59f5e41`), `frontend#21` (`bf92f2f`)
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` và `tracking/weekly-log/Tuan-13.md`
