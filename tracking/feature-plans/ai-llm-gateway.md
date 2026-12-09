# Kế hoạch triển khai: Lớp gọi AI có dự phòng (LLM Gateway)

- Slug: `ai-llm-gateway`
- F-ID (SRS Mục IX) hoặc mô tả vấn đề: mở rộng `AIExplainerService` (SRS ghi Gemini Flash) và phần AI item drafting (Quyết định #8/#9): khi Gemini hết hạn mức thì AI khác thay thế, không gián đoạn
- Phạm vi: ☑ Tiểu luận (TL, phần mở rộng ngoài SRS, cần ghi nhận)  ☐ Đặc tả Khóa luận (KL)
- Ngày tạo kế hoạch: 2026-10-02
- Người phụ trách: (điền tên)
- Tuần thực hiện (link): `tracking/weekly-log/Tuan-03.md`

## 1. Tham chiếu bắt buộc

- SRS: Mục III (tech stack: Gemini Flash, Redis, BullMQ), Mục XIV (phạm vi TL/KL)
- Class Diagram: `AIExplainerService.explain(item)`: lazy, 1 lần/Item rồi cache
- Quyết định liên quan: #8/#9 (item drafting), DL3 = #26 (gửi CLOTH tới AI ngoài), #39 (kế hoạch này)
- Tiêu chí rubric: TC2.1 (ghi lý do thiết kế), TC2.3 (ghi tên và phiên bản mô hình), TC2.5 (test bằng nhà cung cấp giả), TC2.6 (health check, log)

## 2. Hiện trạng và ràng buộc

| Mục | Giá trị |
|---|---|
| Server | Ubuntu, 2 vCPU, **2 GB RAM** (ảnh nhóm cung cấp ngày 2026-10-02) |
| AI trong đường đi bài thi CAT | **Không có** (CAT chỉ dùng Rasch/EAP) |
| Nơi AI xuất hiện | Giải thích kết quả (lazy, cache) và sinh/gán nhãn đề (theo lô) |
| Quy mô gọi API | Vài trăm lần (bank ~280 câu, giải thích sinh 1 lần/câu) |

Kết luận phân tích: không chạy được mô hình AI cục bộ trên server này (mô hình 3B Q4 cần ~2–4 GB; cỡ 7–9B cần ~5–6 GB trở lên). Vì vậy bỏ phương án Local.

## 3. Thiết kế đã chốt

```
AIExplainerService / ItemDraftService
         │ (chỉ biết interface LlmClient, gọi qua hàng đợi BullMQ)
         ▼
   LiteLLM sidecar (Docker): retry, timeout, fallback, cooldown
   ├─ Gemini            (chính)
   ├─ Groq              (dự phòng 1)
   └─ Mistral/OpenRouter (dự phòng 2)
```

- Chuyển dự phòng khi: lỗi 429 (hết hạn mức), 5xx, timeout, JSON trả về sai schema.
- BullMQ giới hạn tốc độ: hết hạn mức ở mọi nhà cung cấp thì việc **chờ kỳ quota kế tiếp**, không báo lỗi cho người dùng.
- Mỗi lần gọi ghi tên và phiên bản mô hình thật đã trả lời (TC2.3, `model_labels`).
- Câu do mô hình dự phòng sinh được đánh dấu để giáo viên duyệt kỹ hơn.
- Khóa API đặt trong biến môi trường, không hardcode.
- Hạ tầng: chuyển PostgreSQL sang dịch vụ quản lý để dành RAM cho LiteLLM (Redis, NestJS, Next.js, Nginx ở lại server).

## 4. Câu hỏi cần chốt & Quyết định

| # | Câu hỏi | Phương án đã đưa ra & đánh đổi | Quyết định | Lý do chọn | Ngày chốt |
|---|---|---|---|---|---|
| 1 | "2 AI" nghĩa là gì | Sinh và kiểm chéo / cả hai cùng sinh / dự phòng cho nhau | Dự phòng khi Gemini hết token | Nhóm làm rõ: Gemini hết token thì AI khác cứu | 2026-10-02 |
| 2 | Mô hình AI cục bộ | Bỏ / hoãn / nâng server chạy ngay | Bỏ Local, dùng chuỗi cloud | Server 2 GB không đủ; mô hình đủ nhỏ thì quá yếu | 2026-10-02 |
| 3 | Gateway | (A) tự viết mỏng trong NestJS (B) LiteLLM sidecar (C) gọi thẳng | B (LiteLLM), khác khuyến nghị AI là A | Nhóm ưu tiên có sẵn fallback/cooldown. **Hệ quả:** thêm dịch vụ Python ~350–480 MB RAM, [khuyến nghị sản xuất 4 vCPU/8 GB](https://docs.litellm.ai/docs/proxy/prod) | 2026-10-02 |
| 4 | Giữ LiteLLM trên server 2 GB thế nào | Tự viết A / nâng VPS ≥4 GB / LiteLLM ở máy khác / tách Postgres ra ngoài | Chuyển Postgres sang dịch vụ quản lý | Giải phóng ~200–300 MB, ít thay đổi nhất | 2026-10-02 |
| 5 | Dịch vụ Postgres nào | Neon (ngủ sau 5 phút) / Supabase (dừng sau 7 ngày không dùng) / gói trả phí | ⏳ chưa chốt | Supabase miễn phí rủi ro dừng trước buổi bảo vệ | |
| 6 | Nhà cung cấp dự phòng cụ thể và gói trả phí/miễn phí | Groq / Mistral / OpenRouter; gói miễn phí hay trả phí | ⏳ chưa chốt | Gói miễn phí có thể dùng dữ liệu để huấn luyện, liên quan DL3 | |

## 5. Rủi ro

| # | Rủi ro | Giảm thiểu |
|---|---|---|
| R1 | LiteLLM + Redis + NestJS + Next.js trên 2 GB vẫn có thể OOM | Bật swap, giới hạn bộ nhớ container, đo thực tế sau khi chạy; nếu vẫn lỗi thì chuyển sang phương án tự viết gateway |
| R2 | Dữ liệu sinh viên nằm ở bên thứ ba | Dùng dữ liệu ẩn danh khi thực nghiệm; chọn vùng gần Việt Nam |
| R3 | Gói miễn phí dùng nội dung để huấn luyện (liên quan CLOTH, DL3) | Không gửi nguyên văn CLOTH qua gói miễn phí; ưu tiên mô tả bằng lời |
| R4 | Số hạn mức miễn phí đã đọc chỉ từ trang tổng hợp, có thể sai/đổi | Kiểm tra trang chính thức từng nhà cung cấp trước khi dựa vào |
| R5 | Mở rộng ngoài SRS (nhiều nhà cung cấp, đổi nơi đặt DB) | Ghi DECISIONS_LOG; cân nhắc SRS v2.7; cập nhật sơ đồ triển khai |
| R6 | Mô hình dự phòng sinh câu chất lượng thấp hơn | Đánh dấu nguồn mô hình, bắt buộc GV duyệt (Item status luồng DRAFT → APPROVED) |

## 6. Kế hoạch test

- Unit test gateway bằng nhà cung cấp giả: 429 → chuyển sang nhà tiếp theo; tất cả lỗi → việc quay lại hàng đợi; JSON sai schema → thử lại rồi chuyển.
- Test chịu tải nhẹ trên server thật: theo dõi RAM khi LiteLLM chạy cùng Redis, NestJS, Next.js.
- Health check endpoint cho trạng thái từng nhà cung cấp (minh chứng TC2.6).

## 7. Trạng thái

⬜ Chưa cài LiteLLM, chưa chọn dịch vụ Postgres, chưa chọn nhà cung cấp dự phòng. Mới chốt thiết kế.

## 8. Luồng sinh đề và nguồn câu hỏi (bổ sung 2026-10-02, Quyết định #40)

```
 Nguồn 1: Bộ đề có sẵn ─────────────────────────► kiểm cứng ─► APPROVED (không duyệt lại)
 Nguồn 2: Giáo viên import Excel/CSV theo mẫu ──► kiểm cứng ─► APPROVED (người import tự duyệt)
 Nguồn 3: AI sinh: Gemini → Groq → (cuối chuỗi: ⏳)
          ► kiểm cứng ► kiểm mềm (mô hình khác mô hình sinh) ► PENDING_REVIEW ► giáo viên duyệt ► APPROVED
```

Quy tắc đã chốt:
- Chỉ **câu do AI sinh** bắt buộc qua giáo viên duyệt. Bộ đề có sẵn và đề import đi thẳng tới APPROVED sau bước kiểm cứng.
- "Kiểm cứng" (chạy bằng mã, không dùng AI): đủ trường, đúng 1 đáp án, đáp án thuộc A–D, không trùng câu đã có, độ dài hợp lệ. Dòng sai bị loại và báo lỗi từng dòng, không vào bank.
- Import: Excel/CSV theo mẫu cố định. Câu import dùng `source = MANUAL` (không đổi schema, giữ Quyết định D5), `calibrated = false`, `irt_b` gán theo neo CEFR giáo viên khai (Quyết định #21).
- `approved_by` bắt buộc khác NULL khi APPROVED (CHECK ở DB): câu import ghi người import; bộ đề có sẵn ghi tài khoản ADMIN seed.
- Import là Use Case mới ngoài 24 UC: cần cập nhật Use Case Diagram và SRS.

Chưa chốt (⏳): (a) cuối chuỗi sinh đề thay "Local" bằng gì (đang cân nhắc node riêng: VPS ARM miễn phí của Oracle, nhóm yêu cầu giải thích, chưa chọn); (b) kiểm mềm khi chỉ còn một nhà cung cấp AI sống; (c) "bộ đề có sẵn" gồm những gì (nhóm chốt sau; xem R8).

Rủi ro mới:
| # | Rủi ro | Giảm thiểu |
|---|---|---|
| R7 | Câu import và bộ đề có sẵn không ai duyệt lại, đáp án sai vẫn vào CAT | Kiểm cứng chặt; bước xem trước và xác nhận trước khi import; báo cáo lỗi từng dòng; cho phép giáo viên rút câu đã import |
| R8 | Nếu "bộ đề có sẵn" gồm câu AI sinh sẵn hoặc nguồn chưa rõ giấy phép (CLOTH), việc bỏ duyệt mâu thuẫn kế hoạch P3 (giáo viên hiệu chuẩn nhãn) và quyết định #26 | Làm rõ "bộ đề có sẵn" gồm những gì; câu AI sinh luôn qua giáo viên; nguồn chưa rõ giấy phép không vào bank |
