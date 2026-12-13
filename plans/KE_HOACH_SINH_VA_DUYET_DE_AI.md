> **Chốt nhóm & đồng bộ hiện trạng (cập nhật 11–12/12/2026):**
> - **AI Pilot & Provider (`Q5`, `2bc3054`):** Sinh câu hỏi, lời giải (sinh cùng lúc câu hỏi trong `item-generation`, `DC-31`) và embedding sử dụng **Gemini** (`gemini-3.5-flash-lite` + `gemini-embedding-001@768`) qua `llm-gateway`. Riêng bước **kiểm tra đáp án độc lập G5** dùng **Groq (`GROQ_MODEL=openai/gpt-oss-20b`) theo nguyên tắc fail-closed** (khi Groq G5 lỗi/thiếu cấu hình thì **không fallback sang Gemini**; dừng/đánh dấu lỗi để Admin thử lại). Module `ai-explainer` hiện là module giữ chỗ (`@Module({})`), đã gỡ bỏ `GeminiFlashProvider` và endpoint `/explanations/items/:itemId` (`Q-01` PA-B, `Q5`).
> - **Hạn mức & Few-shot (`DECISIONS_LOG:207–215`):** Tối đa **50 câu/lô** và **250 lượt AI/lô** (`ai_call_count/ai_call_limit` trong PostgreSQL); G5 chạy 2 lượt gọi AI độc lập; few-shot 3–5 câu mẫu đã duyệt từ DB (`generated_from_ref_ids`).
> - **Hàng đợi & Outbox:** Sinh/kiểm lô chạy qua bảng hàng đợi PostgreSQL có lease `item_batch_jobs`; thông báo đổi GV B dùng `review_notice_outbox` (`lease_token`, `lease_until`, `last_error`, `sent_at`, `DEAD`).
> - **Schema & Mã chuẩn:** `ReviewAction` chốt 12 giá trị (thêm `REASSIGN_CONFIRMER`, `CANCEL_PENDING`; bỏ `EDIT`, `EXTEND`, `FORCE_SEND`); `ItemBatch.failure_reason` lưu lý do `FAILED` song song `ItemBatchJob.last_error`; chuẩn hóa 6 `ItemCheckReasonCode` + 15 `CandidateRejectionReason` + `AI_BUDGET_EXCEEDED` và bảng route thực tế `/item-batches/generate`, `/item-batches/import/*`, `/item-batches/rejected-stats`.

> **Điều chỉnh thiết kế đích 27/11:** Xem `decisions/20261127_BO_SUNG_Q1_Q8_VONG_DOI_LO_VA_API.md`: thay B/cancel-pending có reason và audit; preview BE theo skill/CEFR với batchRevision; không C3/import khi còn chờ A/B; C3 stale quyết lại cờ; partial import chỉ sau ít nhất một câu import; lô rỗng do lỗi FAILED. Các API này chưa được xác nhận đã triển khai.

# Kế hoạch: Admin tạo đề (AI hoặc import file) → AI check → GV A duyệt → GV B confirm → Admin kiểm tra và import

> **Quyết định cập nhật ngày 26/11/2026:** Một B chung cho lô; B thấy ngay từng câu A đã duyệt; xác nhận tất cả giới hạn theo lô. Câu bị loại không giao lại; câu chưa bị loại có thể giao lại theo audit. Cho phép import một phần câu đủ điều kiện. Admin đặt hạn A/B khi giao, email nhắc lúc 08:00 giờ Việt Nam ngày trước hạn. Quá hạn chỉ cảnh báo và để Admin xử lý thủ công. T3/G5 lỗi hoặc chưa cấu hình thì dừng và cho thử lại; cấu hình ngưỡng khởi điểm pilot T2 0,65/0,85 và T3 0,90 (`SOFT`). Các ghi chú cũ trái với quyết định này và bản chốt 28/11 đã bị thay thế.

> **Ngày lập:** 2026-10-14 (Tuần 5). **Phiên bản 5 (viết lại toàn bộ theo luồng mới).** Các bản trước lưu ở `_BACKUP_20261014_KE_HOACH_SINH_VA_DUYET_DE_AI_V1…V4.md`.
> **Cập nhật 03/11/2026 (họp GVHD):** bỏ khái niệm **gói** (`ItemPackage`, `PackageStatus`, gửi gói, ép gửi gói, DC-42). Giao việc và duyệt theo **từng câu**: mỗi câu có GV A (`reviewer_id`) và GV B (`confirmer_id`), kết quả hai vòng nằm trong `items.first_review`, `items.second_review` (JSON). Bỏ bảng `item_packages`, `item_review_assignments`, `item_batch_assignments`. Chi tiết: `D:\TLCN\20261103_QUYET_DINH_THAY_DOI_THIET_KE_CLASS_DIAGRAM.md`, `design/class/Mo_ta_So_do_Lop_ClassDiagram.md`. Chỗ ghi **⚠ chờ xác nhận** là điểm quyết định 03/11 chưa nói rõ, AI chỉ viết tạm trung lập.
> **Trạng thái:** ⛔ **CHỜ BẠN DUYỆT.** Chưa sửa SRS, Use Case, Class Diagram, Prisma, Sequence, màn hình. Tên bảng, endpoint, UC, màn hình, tên trạng thái phụ và mọi con số ngưỡng là **đề xuất của AI**; chỉ những dòng ghi nguồn "Bạn" là quyết định của bạn.
> **Giới hạn:** chưa chạy thử lời gọi AI nào; chưa đo chi phí, độ trễ, tỷ lệ trùng; tên mô hình embedding và hạn mức Gemini **chưa kiểm chứng**; chưa kiểm `pg_trgm` trên image Postgres staging.
> **Nguồn:** `Tuan2/Phuong_an_sua_doi_AI.md`, `ai-llm-gateway.md`, `DECISIONS_LOG.md` (#8, #9, #56, #60, #63, #64, #96, #102–#109), `schema.prisma`.

---

## 1. Quyết định (cột "Nguồn" cho biết ai chốt)

| ID | Nội dung | Nguồn | Log |
|---|---|---|---|
| DC-27 | **Luồng mới:** Admin tạo đề bằng **AI** hoặc **tự import file** → **AI check** → Admin xem kết quả rồi bấm **Giao việc** → **GV A duyệt** (từng câu được giao) → **B confirm** (từng câu được giao, sau khi A duyệt câu đó) → Admin bấm **Kiểm tra** (AI check lần cuối) → Admin **Import** → `FINAL_APPROVED`. | Bạn | #110 |
| DC-28 | **GV không import đề.** Chỉ Admin nhập file. (Đảo DC-28 cũ/#103.) | Bạn | #110 |
| DC-29 | **Admin không gõ câu bằng form**, chỉ AI sinh hoặc import file; Admin không soạn và không duyệt nội dung. (Sửa #104.) | Bạn + AI diễn giải | #110 |
| DC-30 | **Lọc trùng nhiều tầng, dùng chung** mọi điểm AI check (Mục 4). Chấp nhận tốn API nhưng tiết kiệm nhất có thể. | Bạn | #105 |
| DC-31 | **Giải thích AI sinh cùng lúc sinh câu hỏi**, lưu bảng `explanations` (xác nhận lại #60/#63). | Đã chốt trước | #105 |
| DC-32 | Không ai thêm từng câu bằng form (bỏ UCGV03). `ItemSource`: `MANUAL` → `IMPORTED` (tên mới là đề xuất). | Bạn + AI đặt tên | #106 |
| DC-33 | B xác nhận hoặc loại từng câu, hoặc xác nhận hàng loạt trong lô. Loại bắt buộc comment; B không sửa, không trả về A. A chỉ sửa khi câu DRAFT và lô IN_REVIEW. | Bạn | #109, #112; cập nhật 26/11 |
| DC-34 | `irt_b` hợp lệ khi lọc: **−4 đến +4** (cấu hình); khác `CLAUDE.md` (−2.5…+1.5) ⇒ sửa `CLAUDE.md`. | Bạn | #107 |
| DC-35 | **Làm đủ T3 (embedding) và G5 (kiểm đáp án độc lập) từ đầu.** | Bạn | #107 |
| DC-37 | **Hạn do Admin đặt, tính từ ngày giao**, Admin chỉnh được. Chi tiết Mục 6.3. | Bạn + AI chi tiết | #108 |
| DC-38 | Nhắc lúc 08:00 giờ Việt Nam ngày trước hạn. | Bạn | #108; cập nhật 26/11 |
| DC-39 | **Trạng thái `Item`:** `DRAFT` → `FIRST_APPROVED` → `SECOND_APPROVED` → `FINAL_APPROVED` (thay `APPROVED` cũ); `REJECTED` (người loại); thêm `AI_REJECTED` (máy loại, **tên là đề xuất**). | Bạn + AI thêm `AI_REJECTED` | #109, #112 |
| DC-40 | Nhóm A và một GV B chung toàn lô tách riêng; B do Admin chọn và lưu tại `ItemBatch.confirmerId`. | Bạn | #111; cập nhật 26/11 |
| DC-41 | **Giao việc sau khi AI check xong**, Admin xem kết quả rồi bấm "Giao việc"; hệ thống **chia đều** cho nhóm A (Mục 5). | Bạn | #111 |
| ~~DC-42~~ | ~~A duyệt xong toàn bộ phần của mình thì gửi một lần, thành một gói riêng cho B.~~ **Bị thay (03/11/2026):** không còn gói; B xử lý từng câu được giao, mỗi vòng có hạn riêng cho từng câu. | Bạn + GVHD | #111 (cũ); họp 03/11/2026 |
| DC-46 *(số do `DECISIONS_LOG` cấp)* | Giao và duyệt theo câu: `Item.reviewer_id`, `ItemBatch.confirmer_id`, `first_review`, `second_review`; ghi `ASSIGN` mỗi câu. | Bạn + GVHD | họp 03/11; cập nhật 26/11 |
| DC-43 | **Câu A loại** ⇒ `REJECTED`, giữ trong lô, Admin xem danh sách và thống kê, không dùng lại. **Câu AI loại** ⇒ `AI_REJECTED`, lưu nội dung và lý do, chỉ Admin xem, không đưa cho GV. | Bạn | #112 |
| DC-44 | Admin kiểm tra C3 rồi import câu đủ điều kiện; có thể import một phần, câu chưa xử lý không được import. | Bạn | #112; cập nhật 26/11 |
| DC-45 | **Ba điểm AI check, mỗi điểm tối ưu riêng** (Mục 4). **Câu rớt ở lần 3:** lỗi cứng tự `AI_REJECTED`, lỗi mềm Admin quyết. | Bạn **ủy quyền** AI cân nhắc, **chờ bạn xác nhận** | #113 |

**Hệ quả vai trò (sửa DC-18):** GV có thêm **duyệt (A)** và, nếu được Admin chọn, **confirm (B)** các câu được giao. GV **không** import, không tạo lô, không duyệt tùy ý. Admin: tạo lô, import file, giao việc, giao lại, chỉnh hạn, kiểm tra, import cuối; không sửa nội dung câu. *(03/11/2026: không còn "ép gửi gói".)*
**Phạm vi:** `ai-question-generator` (KL) kéo vào TL ⇒ phạm vi tăng, phải cập nhật `COMMITMENT_BASELINE.md` trước khi ký (gate G1, hết Tuần 6).

---

## 2. Vòng đời và trạng thái

### 2.1. Sơ đồ

```
Admin tạo lô (AI sinh) ──┐
                         ├─► [C1/C2: AI check] ──┬─ qua ─► DRAFT ─► (Admin Giao việc) ─► A duyệt ─► FIRST_APPROVED ─► B confirm ─► SECOND_APPROVED
Admin import file ───────┘                       └─ rớt ─► AI_REJECTED                          └─ A loại ─► REJECTED              └─ B loại ─► REJECTED

SECOND_APPROVED ─► Admin bấm Kiểm tra (C3) ───────────────────────────┬─ qua ─────────────► Admin Import ─► FINAL_APPROVED
                                                                      ├─ lỗi cứng ───────► AI_REJECTED
                                                                      └─ lỗi mềm ────────► Admin quyết: Import hoặc Loại (REJECTED)
```
Một chiều, **không có đường quay lại**. Chỉ `FINAL_APPROVED` được `CATEngine.selectNextItem()` chọn (đổi tên từ `APPROVED`, tác động Mục 11).

### 2.2. Bảng trạng thái

| Trạng thái | Ý nghĩa | Ai/cái gì chuyển |
|---|---|---|
| `DRAFT` (đã có) | Đã qua AI check, chờ Admin giao việc, hoặc đã giao và chờ A duyệt | Hệ thống (sau C1/C2) |
| `FIRST_APPROVED` (**thêm**) | A đã duyệt câu; B thấy ngay và có thể xác nhận | A bấm Duyệt |
| `SECOND_APPROVED` (**thêm**) | B đã confirm; chờ Admin kiểm tra và import | B bấm Xác nhận (từng câu hoặc "tất cả còn lại") |
| `FINAL_APPROVED` (**đổi tên từ `APPROVED`**) | Đã vào ngân hàng, dùng cho CAT, cấm sửa (#64) | Admin bấm Import |
| `REJECTED` (đã có) | Người loại: A, B hoặc Admin lúc quyết lỗi mềm; bắt buộc comment, không giao lại | A, B, Admin |
| `AI_REJECTED` (**thêm, đề xuất**) | **Máy** loại ở C1, C2 hoặc C3; lưu mã lý do (lý do của hệ thống, khác với #56 vốn nói về lý do của người) | Hệ thống |
| ~~`PENDING_REVIEW`~~, ~~`APPROVED`~~ | **Bỏ** | — |

### 2.3. Trạng thái của lô (`item_batches.status`, đề xuất)
`GENERATING|IMPORTING` → `CHECKING` → `READY_TO_ASSIGN` → `IN_REVIEW` → `READY_TO_FINALIZE` → `FINAL_CHECKED` → `PARTIALLY_IMPORTED` nếu nhập một phần, hoặc `DONE` khi mọi câu kết thúc. Lỗi: `FAILED`; hết ngân sách sinh: `PARTIAL`. Quá hạn không tự hoàn tất câu.

---

## 3. Tạo đề (Admin)

### 3.1. Bằng AI (lô sinh)
Đầu vào: `skill`, `cefr_level`, `topic_tag` (tùy chọn), **N** (tối đa **50 câu/lô**). (Nhóm GV **chưa chọn ở bước này**, chỉ chọn lúc Giao việc, DC-41.)
Chạy nền qua hàng đợi PostgreSQL có lease (`item_batch_jobs`, kind `GENERATE`/`CHECK`); Admin nhận `batchId` và xem tiến độ.

| Bước | Việc | Tốn API? |
|---|---|---|
| G1 | Lấy k = 3–5 câu mẫu đã duyệt cùng bộ lọc từ DB hiện tại (few-shot); ghi `items.generated_from_ref_ids` | Không |
| G2 | **[TL, `Q-06` B4 10/12/2026]** sinh đúng N câu chia lời gọi nhỏ, câu hỏng chỉ ghi log; **[KL]** **Sinh dư** `N' = ⌈N × (1 + overRate)⌉` (pilot khởi điểm `overRate = 0.25`), chia thành các lời gọi nhỏ (`chunkSize = 10`); mỗi lời gọi trả **một mảng JSON** gồm nội dung, 4 đáp án, đáp án đúng, `irt_b` gợi ý và **giải thích** | **Có** (lời gọi chính) |
| C1 | **AI check lần 1** (Mục 4.1) | Chỉ ở tầng cuối |
| G6 | **[KL] (`Q-06` B4; TL không làm, lô đi tiếp với số câu hợp lệ, rỗng ⇒ `FAILED`)** **Bù thiếu:** còn ít hơn N thì sinh thêm **chỉ phần thiếu**, tối đa R vòng (pilot `2`); hết R vòng ⇒ báo "thiếu x câu" | Có, nhỏ |
| G7 | Cắt về N; `irt_b` khởi tạo = trung bình `irt_b` của k mẫu, `calibrated=false`, `source=AI_GENERATED`; lưu `Explanation` | Không |

Kiểm soát chi phí (`DECISIONS_LOG:207–215`): trần **250 lượt gọi AI mỗi lô** (`item_batches.ai_call_count / ai_call_limit`, cấp lượt nguyên tử trong PostgreSQL cho sinh, embedding, G5, C2/C3 và retry); ghi tên và phiên bản mô hình thật cho từng lời gọi (TC2.3); chế độ thử hiện gọi **Gemini trực tiếp qua endpoint tương thích OpenAI** (không có LiteLLM dự phòng ở chế độ thử; trạng thái pilot / chưa kiểm chứng runtime).

### 3.2. Bằng import file (Admin)
- Dùng **lưới tạm** DC-22 (tải nhiều file, dòng lỗi bị loại + popup, bấm **Lưu** mới ghi). Cột `.xlsx` (đề xuất): `Skill`, `CEFR`, `Topic`, `Câu hỏi`, `A`, `B`, `C`, `D`, `Đáp án`, `Giải thích` (tùy chọn), `Độ khó (irt_b)` (tùy chọn).
- Bấm **Lưu** ⇒ tạo lô `source=IMPORTED`, chạy **C2** (Mục 4.2) trên các dòng trong lưới, rồi cùng luồng sau đó.
- Dòng thiếu giải thích ⇒ **[TL, `Q-06` B5 10/12/2026]** file import bắt buộc có lời giải, dòng thiếu bị loại `EXPLANATION_REQUIRED`; sinh bổ sung theo nhóm là `[KL]`. *(Thiết kế cũ: sinh theo nhóm một lượt, chỉ dòng thiếu.)*

---

## 4. AI check — ba điểm, mỗi điểm một cách tối ưu

**Nguyên tắc chung (lý do thiết kế):**
1. **Rẻ trước, đắt sau:** bộ lọc không tốn API (luật cứng, băm, `pg_trgm`) chạy trước; embedding và lời gọi AI chỉ chạy cho câu còn sống sót.
2. **Gộp nhiều câu vào một lời gọi AI**, không gọi từng câu.
3. **Không tính lại điều đã biết:** mỗi câu có `content_hash` (chuẩn hóa nội dung + đáp án + giải thích). Kết quả check gắn với hash; hash không đổi thì **tái sử dụng**, kể cả ở lần 3.
4. **Embedding tính đúng một lần cho mỗi nội dung**, lưu `item_embeddings`.
5. Mỗi lần check ghi **báo cáo có mã lý do**, để Admin hiểu và để hiệu chỉnh ngưỡng.

### 4.1. C1 — sau khi AI sinh (đầu vào chưa đáng tin, lọc nặng nhất)
Lý do làm đầy đủ ở đây: câu hỏng loại sớm nhất tiết kiệm được **toàn bộ** thời gian của A và B, và đây là lần duy nhất ta có số câu dư để loại thoải mái.

| Tầng | Việc | Tốn API | Kết quả |
|---|---|---|---|
| 1. Luật cứng | Đủ 4 đáp án khác nhau, đúng 1 đáp án đúng, độ dài hợp lệ, `irt_b` ∈ [−4,+4], đúng `skill`/`cefr`, có giải thích | Không | Hỏng ⇒ `AI_REJECTED` |
| 2. Trùng T1 | Băm chuẩn hóa so với: ngân hàng, câu đang trong mọi lô khác, các câu cùng lô | Không | Trùng ⇒ `AI_REJECTED` |
| 3. Trùng T2 | `pg_trgm` trên nội dung + đáp án | Không | ≥ ngưỡng cao: `AI_REJECTED`; giữa hai ngưỡng: **cờ mềm** |
| 4. Trùng T3 | Embedding `gemini-embedding-001@768` (pilot, chỉ câu còn lại), cosine tính trong ứng dụng | **Có** (embedding) | ≥ 0,90 (pilot): **cờ mềm `DUPLICATE_SEMANTIC_SUSPECT`** kèm câu bị nghi trùng |
| 5. G5 | Kiểm đáp án độc lập qua **Groq (`GROQ_MODEL=openai/gpt-oss-20b`, fail-closed — không fallback Gemini)** (**2 lượt gọi AI riêng**): lượt 1 chọn đáp án không nhận lời giải/đáp án gốc; lượt 2 kiểm lời giải với đáp án vừa chọn | **Có** (2 lượt Groq) | Khớp ⇒ `INDEPENDENT_ANSWER_CHECKED` (`PASS`); lệch ⇒ thêm `INDEPENDENT_ANSWER_MISMATCH` (`SOFT`, không tự loại); Groq lỗi ⇒ fail-closed |

### 4.2. C2 — khi Admin import file có sẵn (đầu vào do người soạn, chưa biết đáp án có đúng không)
Khác C1: **không sinh dư, không bù thiếu** (câu do người đưa vào, không loại số lượng bừa); **luôn có kiểm trùng nội bộ file/lưới**. Vẫn chạy đủ tầng 1–5 vì nguồn file chưa được máy kiểm; nhưng:
- Tầng 1: thêm kiểm **cột bắt buộc, kiểu dữ liệu, giá trị CEFR/Skill hợp lệ**; dòng sai ⇒ không vào lưới, popup lý do (khác C1: ở đây lỗi hiện **ngay trên lưới**, chưa lưu).
- Tầng 2–4 (trùng): chạy **ngay lúc tải file lên lưới** để Admin thấy sớm; trùng với dòng đã có trong lưới ⇒ bỏ qua (DC-22).
- Tầng 5 (G5): chạy **một lần khi bấm Lưu**, không chạy mỗi lần tải thêm file (tiết kiệm API).
- Giải thích thiếu ⇒ **[TL, `Q-06` B5 10/12/2026]** file import bắt buộc có lời giải, dòng thiếu bị loại `EXPLANATION_REQUIRED`; sinh bổ sung theo nhóm là `[KL]`.

### 4.3. C3 — trước `FINAL_APPROVED`: Admin bấm **Kiểm tra**
Chỉ chạy được khi lô ở `READY_TO_FINALIZE` (DC-44). **Mục tiêu khác C1:** không lọc chất lượng ban đầu mà **bắt các hỏng hóc xảy ra sau khi người can thiệp** và **bắt xung đột với ngân hàng đã thay đổi trong lúc lô chờ**. Vì vậy chạy **theo thay đổi (delta)**:

| Kiểm | Chạy trên | Cách tiết kiệm | Loại lỗi |
|---|---|---|---|
| Luật cứng (tầng 1) | **Mọi** câu `SECOND_APPROVED` | Không tốn API | Cứng |
| Toàn vẹn quy trình | Mọi câu | Không tốn API: A ≠ B, mọi câu có người duyệt và người confirm, trạng thái đi đúng chiều | Cứng |
| Trùng T1–T2 | Mọi câu, so với **ngân hàng hiện tại** (có thể có câu mới vào từ lô khác) và các câu cùng lô | Không tốn API | Cứng (T1, T2 ≥ ngưỡng cao); mềm (giữa hai ngưỡng) |
| Trùng T3 | Câu **đã đổi hash**, hoặc câu chưa có embedding; còn lại chỉ so với các câu ngân hàng **mới thêm kể từ lần check trước** (so theo thời điểm) | Embedding đã lưu, cosine trong ứng dụng | Mềm |
| G5 + giải thích khớp | **Chỉ câu mà A đã sửa** (hash khác hash lúc qua C1/C2) | Câu không sửa dùng lại kết quả lần trước; gộp nhóm | Mềm |
| Thống kê | — | — | Báo cáo: số câu A sửa, tỷ lệ A/B loại |

**Vì sao delta:** sau C1/C2, phần lớn câu **không đổi** nên không cần tốn AI lần nữa; hỏng hóc chỉ có thể sinh ra từ **(a) A sửa nội dung** và **(b) ngân hàng thay đổi**, và hai thứ này phát hiện được rẻ bằng so hash và so theo thời điểm.

**Kết quả C3 hiển thị cho Admin:** bảng theo câu (qua / cờ mềm / lỗi cứng, mã lý do, câu bị nghi trùng, bản gốc so với bản đã sửa), tổng hợp theo GV, thông tin phiên bản và trạng thái stale (`GET /item-batches/:id/final-check`). **Import bị khóa** cho đến khi không còn câu `DRAFT`/`FIRST_APPROVED` và có báo cáo C3 còn hiệu lực (nội dung câu, ngân hàng và chính sách kiểm tra không đổi kể từ lúc kiểm); nếu stale, hệ thống yêu cầu **chạy lại C3 trên các câu `SECOND_APPROVED` còn lại và Admin phải quyết định lại tất cả cờ mềm trên báo cáo mới** (không tự kế thừa `ACCEPT_FLAG` cũ). Lúc bấm Import, hệ thống vẫn chạy lại **T1–T2 nhanh** để chặn tranh chấp (hai Admin import cùng lúc).

### 4.4. Xử lý câu rớt C3 (AI đề xuất theo ủy quyền của bạn, **chờ xác nhận**)

| Phương án | Ưu | Nhược |
|---|---|---|
| O1. Mọi câu rớt tự `AI_REJECTED` | Đơn giản, chặt | Loại nhầm câu chỉ bị cờ nhẹ; lãng phí công của A và B |
| **O2. Lỗi cứng tự `AI_REJECTED`; lỗi mềm hiện cho Admin quyết (Import hoặc Loại)** (**đề xuất**) | Lỗi cứng là khách quan (cấu trúc, trùng gần như giống hệt) không cần phán đoán; lỗi mềm mang tính phán đoán, người đã xem hai lần, Admin chịu trách nhiệm cuối; không cần đường quay lại | Admin phải đọc các câu mềm |
| O3. Trả lại A để sửa | Cứu được câu | Mở lại vòng lặp (đảo #109), cần hạn và theo dõi, dễ kéo dài vô hạn |

Chọn **O2** vì: (1) giữ luồng một chiều như bạn đã chốt ở #109; (2) không dồn phán đoán chủ quan cho máy; (3) Admin không sửa nội dung nên không phá tính độc lập. Câu bị cờ mềm mà Admin chọn Import vẫn ghi lại "Admin chấp nhận cờ" để truy vết.

---

## 5. Giao việc (assign)

**Điều kiện:** lô ở `READY_TO_ASSIGN` (đã qua C1/C2); Admin xem được số câu còn lại, danh sách "AI đã loại" (Mục 7) và cờ mềm.

**Các bước Admin:**
1. Bấm **Giao việc**. Chọn **nhóm A** (một hoặc nhiều GV, khuyên ≥ 2 để chia việc), chọn **GV B** (một người, **không được nằm trong nhóm A**, vi phạm ⇒ `409`).
2. Đặt hạn cho hai vòng tại thời điểm giao: `first_review.dueAt` và `second_review.dueAt`; hạn B không tính lại khi A duyệt.
3. Hệ thống hiện **xem trước phân bổ** (bảng GV – số câu, theo từng kỹ năng/CEFR); Admin bấm **Xác nhận giao**.

**Cách chia đều đích:** backend preview sắp `DRAFT` theo (`skill`, `cefrTarget`, `createdAt`, `id`) và chia vòng tròn liên tục. Mỗi GV chênh tối đa 1 câu tổng và theo từng cặp skill/CEFR; không bảo đảm mỗi người có đủ các nhóm. Preview trả `batchRevision`; assign kiểm revision, tập DRAFT và quyền trong transaction. Admin được chỉnh trước khi xác nhận.

**Sau khi giao:** ghi `reviewer_id` và hai hạn trên từng câu, `confirmer_id` chung trên lô, `ASSIGN` một dòng mỗi câu; lô `IN_REVIEW`; gửi email giao việc và đặt lịch nhắc.

**Giao lại:** Admin đổi A của các câu `DRAFT` với reason, audit `REASSIGN` theo câu. Thay B chung là thao tác riêng (`reassign-confirmer`), có reason và event `REASSIGN_CONFIRMER` cấp lô (`item_id = NULL`); giữ hạn, kết quả cũ và hủy quyền Teacher Review của B cũ. Ghi `review_notice_outbox` (có lease/lastError/DEAD) trong transaction, gửi thông báo sau commit (*at-least-once*). Đổi hạn là thao tác riêng (`UPDATE_DUE_DATE`).

---

## 6. Quy trình GV A, GV B, và sau confirm

### 6.1. GV A duyệt
1. A mở "Hộp việc → Cần duyệt": **chỉ thấy câu giao cho mình**, kèm cờ mềm, giải thích, hạn còn lại.
2. A sửa câu `DRAFT` của mình khi lô `IN_REVIEW`, rồi chọn **Duyệt** (`FIRST_APPROVED`) hoặc **Từ chối** (`REJECTED`, bắt buộc comment).
3. Sau mỗi lần sửa, hệ thống chạy lại **luật cứng + T1–T2** trên bản sửa (rẻ); hỏng/trùng ⇒ chặn Duyệt, báo lý do.
4. Kết quả vòng 1 ghi vào `first_review` của câu (`action`, `reviewedAt`, `comment`, `originalSnapshot` chụp lần sửa đầu, ghi một lần). **Không còn bước "Gửi cho B"**.
5. Câu đã duyệt hoặc từ chối không còn cho A sửa; câu bị loại không giao lại.

### 6.2. GV B confirm
1. B thấy câu `FIRST_APPROVED` của lô mình ngay sau khi A duyệt, chỉ đọc; có cờ và bản gốc nếu A đã sửa.
2. B xác nhận (`SECOND_APPROVED`) hoặc loại (`REJECTED`, bắt buộc comment); `CONFIRM_ALL` chỉ áp dụng câu `FIRST_APPROVED` trong lô `IN_REVIEW` của B và ghi một event cấp lô với danh sách ID và số lượng.
3. B **không sửa**, **không trả về** A (DC-33). B ≠ A đã bảo đảm lúc giao.
4. Kết quả vòng 2 ghi vào `second_review` (`action` `CONFIRM`/`REMOVE`, `confirmedAt`, `comment`).

### 6.3. Hạn và nhắc
- Hạn A/B được xác định tại thời điểm giao. Nhắc bằng email lúc 08:00 giờ Việt Nam ngày trước hạn.
- Admin đổi hạn cho việc chưa xử lý phải nhập lý do; ghi một audit `UPDATE_DUE_DATE` cấp lô với hạn cũ/mới, actor, lý do và số câu; đặt lại lịch nhắc.
- Quá hạn chỉ cảnh báo để Admin xử lý thủ công; không tự loại, import hoặc giao lại.

### 6.4. Sau khi B confirm
1. Câu `SECOND_APPROVED` nằm chờ trong lô. **Chưa** vào ngân hàng.
2. Khi các câu đang duyệt đã được xử lý, lô sẵn sàng kiểm tra cuối; quá hạn không tự hoàn tất câu.
3. Admin bấm **Kiểm tra** (C3, Mục 4.3), đọc báo cáo, xử lý lỗi mềm.
4. Admin bấm **Import** ⇒ các câu qua (và lỗi mềm Admin chấp nhận) thành `FINAL_APPROVED`, ghi `approved_by`, `approved_at`; câu có hiệu lực cho CAT, `calibrated=false`.
5. Không C3/import khi còn `DRAFT`/`FIRST_APPROVED`; Admin có thể chủ động `cancel-pending` kèm reason, audit cấp lô và tách khỏi thống kê loại chất lượng. `PARTIALLY_IMPORTED` chỉ sau khi import ít nhất một câu và còn `SECOND_APPROVED`. C3 stale phải chạy lại và quyết lại cờ. Lô có item đã kết thúc hết có thể `DONE` kể cả 0 câu import; lô rỗng do lỗi là `FAILED`.

---

## 7. Câu bị loại sống ở đâu

| Loại bởi | Trạng thái | Lưu gì | Ai xem | Dùng lại? |
|---|---|---|---|---|
| Máy ở C1, C2, C3 | `AI_REJECTED` | Nội dung + **mã lý do** + câu bị nghi trùng (nếu có) | Chỉ Admin (tab "AI đã loại") | Không; Admin dùng để chỉnh ngưỡng. Dọn sau N ngày (cấu hình) |
| GV A hoặc GV B | `REJECTED` | Nội dung và comment bắt buộc | Admin (danh sách và thống kê theo GV) | Không; Admin muốn bù thì tạo lô mới |
| Admin (lỗi mềm ở C3 hoặc `cancel-pending`) | `REJECTED` | Nội dung và comment/reason bắt buộc (báo cáo tách riêng hủy hành chính với loại chất lượng) | Admin | Không |

Câu `AI_REJECTED` **không** được đưa cho GV. Thống kê bắt buộc: tỷ lệ loại theo tầng AI, theo A, theo B, để hiệu chỉnh.

---

## 8. Giải thích

Giải thích sinh **cùng lời gọi** G2, lưu `explanations` gắn `Item` (#63). A xem và sửa; B chỉ xem; C1 tầng 5 và C3 kiểm giải thích khớp đáp án. Câu import thiếu giải thích: **[TL, `Q-06` B5 10/12/2026]** file import bắt buộc có lời giải, dòng thiếu bị loại `EXPLANATION_REQUIRED`; sinh bổ sung theo nhóm là `[KL]`. Phải sửa tài liệu còn ghi "lazy": `CLAUDE.md`, `Tuan2/Phuong_an_sua_doi_AI.md` mục 1.4.

---

## 9. Luồng chi tiết (cơ sở cho Sequence Diagram, UC, test)

Ký hiệu: **A**=GV duyệt, **B**=GV confirm, **Ad**=Admin, **H**=hệ thống.

**L-1. Tạo lô bằng AI (UCADM11).** Ad nhập skill, CEFR, topic, N ⇒ H kiểm giới hạn, tạo lô (`GENERATING`), đẩy job ⇒ Worker: G1 → G2 → **C1** → G6 → G7 ⇒ lô `READY_TO_ASSIGN` (hoặc `PARTIAL`/`FAILED`) ⇒ thông báo Ad. Mỗi lời gọi ghi mô hình, token.
**L-2. Tạo lô bằng import file (UCADM12, đề xuất).** Ad tải một hoặc nhiều file vào lưới (C2 tầng 1–4 chạy ngay) ⇒ xem lưới/popup ⇒ **Lưu** ⇒ H tạo lô `IMPORTED`, chạy C2 tầng 5 ⇒ `READY_TO_ASSIGN`.
**L-3. Xem kết quả và giao việc (UCADM13, đề xuất).** Ad xem số câu qua, danh sách AI đã loại, cờ ⇒ **Giao việc** (chọn `reviewerIds` có thứ tự, một B chung và `firstDueAt`/`secondDueAt`) ⇒ `assign-preview` trả phân bổ và `batchRevision` ⇒ xác nhận `assign` ⇒ H ghi `Item.reviewerId` theo câu, `ItemBatch.confirmerId` trên lô, hạn hai vòng, `ASSIGN` mỗi câu, lô `IN_REVIEW`, thông báo và đặt lịch nhắc.
**L-4. A duyệt câu (UCGV14).** A sửa/duyệt/từ chối từng câu (H kiểm lại cứng + T1–T2 sau sửa) ⇒ ghi `first_review`; B thấy câu `FIRST_APPROVED` ngay sau khi A duyệt.
**L-5. B confirm (UCGV15).** B mở danh sách câu được giao ⇒ xử lý từng câu hoặc "xác nhận tất cả còn lại" ⇒ ghi `second_review`.
**L-6. Theo dõi, chỉnh hạn, giao lại và hủy tồn đọng.** Ad xem tiến độ theo GV/câu, chỉnh hạn (reason + `UPDATE_DUE_DATE` cấp lô), giao lại A (`DRAFT` + reason), đổi B chung (`reassign-confirmer` + reason + audit cấp lô + outbox) hoặc `cancel-pending` (`reason` + `CANCEL_PENDING` cấp lô).
**L-7. Kiểm tra và import (UCADM14, đề xuất).** Lô `READY_TO_FINALIZE` ⇒ Ad bấm **Kiểm tra** (C3) ⇒ xem báo cáo ⇒ quyết lỗi mềm ⇒ **Import** (H chạy lại T1–T2 nhanh) ⇒ `FINAL_APPROVED`.
**L-8. Quá hạn.** Hiển thị, không tự đổi; Ad xử lý như L-6.

### Bảng quyền

| Hành động | Admin | GV A (đúng người) | GV B (đúng người) | GV khác | SV |
|---|---|---|---|---|---|
| Tạo lô AI, import file, giao việc, giao lại, chỉnh hạn, Kiểm tra, Import, quyết lỗi mềm | ✅ | ❌ | ❌ | ❌ | ❌ |
| Sửa nội dung, Duyệt/Từ chối | ❌ | ✅ câu của mình | ❌ | ❌ | ❌ |
| Xác nhận/Loại, "xác nhận tất cả còn lại" | ❌ | ❌ | ✅ câu giao cho mình | ❌ | ❌ |
| Xem "AI đã loại" và thống kê | ✅ | ❌ | ❌ | ❌ | ❌ |

---

## 10. Dữ liệu, API, mã lỗi (đề xuất)

**Schema:**
- `ItemStatus`: `DRAFT`, `FIRST_APPROVED`, `SECOND_APPROVED`, `FINAL_APPROVED`, `REJECTED`, `AI_REJECTED`; bỏ `PENDING_REVIEW`, `APPROVED`. `ItemSource`: `AI_GENERATED`, `IMPORTED`.
- `item_batches` có `confirmer_id` cho một GV B chung, `import_operation_id`, `import_group_id`, `import_part`, `ai_call_count`, `ai_call_limit = 250`, `failure_reason VARCHAR(100)` (lý do khi `FAILED`) và `status` gồm `PARTIALLY_IMPORTED`.
- `items` có `reviewer_id` cho GV A, `first_review`, `second_review`, `generated_from_ref_ids UUID[]`, cờ nhắc hạn và cờ thông báo giao việc. Cột `items.confirmer_id` cũ chỉ giữ tạm để tương thích, không là nguồn sự thật. Tham chiếu: `design/class/schema.prisma`.
- `item_batch_jobs` (hàng đợi PG có lease cho `GENERATE`/`CHECK` và `last_error`), `review_notice_outbox` (transactional outbox đổi B có `lease_token`, `lease_until`, `last_error`, `sent_at`, `DEAD`), `item_embeddings`, `item_check_results` (`ItemCheckReasonCode`).
- `item_review_events` chốt **12 `ReviewAction`** (thêm `REASSIGN_CONFIRMER`, `CANCEL_PENDING`; không dùng `EDIT`); `CONFIRM_ALL`, `UPDATE_DUE_DATE`, `CANCEL_PENDING` và `REASSIGN_CONFIRMER` là event cấp lô có `item_id = NULL` và `details`. `ASSIGN`, `REASSIGN` A và `IMPORT` ghi theo câu.
- Chỉ mục: băm chuẩn hóa (T1), GIN `pg_trgm` (T2). `CREATE EXTENSION pg_trgm`.

**API (route thực tế đồng bộ 28/11):**

| Nhóm | Endpoint | Role |
|---|---|---|
| Lô | `POST /item-batches/generate` (AI), `GET /item-batches/import/template`, `POST /item-batches/import/upload`, `GET`/`DELETE /item-batches/import/grid[/:rowKey]`, `POST /item-batches/import/save` *(legacy `preview`)*, `GET /item-batches[/:id]`, `GET /item-batches/rejected-stats`, `POST /item-batches/:id/{retry-generation, retry-checks, refresh-status}` | Admin |
| Giao việc | `POST /item-batches/:id/assign-preview`, `/assign`, `/reassign`, `/reassign-confirmer`, `/cancel-pending`; `PATCH /item-batches/:id/deadlines` | Admin |
| Kiểm tra / import | `POST` và `GET /item-batches/:id/final-check`, `POST /item-batches/:id/import`, `POST /item-batches/:id/items/:itemId/flag-decision` | Admin |
| Chặng A | `GET /teacher/tasks/reviews[/:batchId]`, `PATCH /teacher/items/:id`, `POST /teacher/items/:id/approve` hoặc `/reject` | GV A (`@Roles(TEACHER)`) |
| Chặng B | `GET /teacher/tasks/confirms[/:batchId]`, `POST /teacher/items/:id/confirm` hoặc `/remove`, `POST /teacher/tasks/confirms/:batchId/confirm-all` | GV B (`@Roles(TEACHER)`) |

**Mã lỗi:** `VALIDATION_FAILED` (400 — thiếu/rỗng comment hoặc reason sau trim), `NOT_ASSIGNED` (403), `CONFIRMER_IN_REVIEW_GROUP` (409), `FINAL_CHECK_REQUIRED` (409), `FINAL_CHECK_STALE` (409), `BATCH_NOT_READY_TO_FINALIZE` (409), `DUPLICATE_AFTER_EDIT` (422), `INVALID_AFTER_EDIT` (422), `BATCH_BUDGET_EXCEEDED` (409), `AI_BUDGET_EXCEEDED` (409 / `lastError`), `IMPORT_GRID_EXPIRED` (410).

*(Từ điển mã kiểm AI `ItemCheckReasonCode` 6 mã và validation `CandidateRejectionReason` 15 mã chuẩn hóa tại `@apt/shared-types` v3.1.0 và Phụ lục A UI Spec).*

---

## 11. Tác động tài liệu và mã (nợ đồng bộ)

- **Đổi tên `APPROVED` → `FINAL_APPROVED`:** lọc của CAT (`selectNextItem()`), seed, SRS v3.0, `CLAUDE.md`, Class Diagram, schema, UC spec, mã BE hiện có (`item-bank`, `cat-engine`). Chưa sửa gì.
- **Use Case (ID đề xuất):** `UCADM11` Tạo lô AI, `UCADM12` Import đề (lưới tạm), `UCADM13` Giao việc và theo dõi, `UCADM14` Kiểm tra và import cuối; `UCGV14` Duyệt câu (A), `UCGV15` Confirm câu (B) *(03/11/2026: bỏ "gói" khỏi tên; ⚠ chờ xác nhận có đổi tên trong đặc tả UC `.docx` và Use Case Diagram không)*. Bỏ UCGV03 và UCGV05 cũ; sửa UCGV02/04/06 theo quyền mới. DC-18 viết lại.
- **Class:** `ItemBatch`, `FirstReviewDetail`, `SecondReviewDetail` (kiểu giá trị của `Item`), `ItemCheckResult`, `ItemGenerationService`, `ItemCheckService` (3 checkpoint), `ItemDuplicateChecker` (+ `DuplicateStrategy`), `ReviewDistributionService`, `DeadlineReminderService`.
- **Sequence mới:** sinh lô + C1; import + C2; giao việc; A duyệt; B confirm; Kiểm tra + import.
- **Màn hình (ID từ S26):** Admin: tạo lô, lưới import, giao việc, chi tiết lô và tiến độ, "AI đã loại", Kiểm tra và Import; GV: hộp việc A, màn duyệt, hộp việc B, màn confirm (danh sách câu được giao, không còn màn gói).
- **SRS:** F-ID mới, III module `item-generation`, VI/VIII DDL, X API, XIV Risk (phạm vi; chi phí API; Admin là điểm tập trung), `COMMITMENT_BASELINE.md`.

---

## 12. Câu hỏi còn mở (chưa tự quyết)

| Mã | Câu hỏi | Đề xuất của AI |
|---|---|---|
| Q-1 | **Xác nhận O2** cho câu rớt C3 (Mục 4.4): lỗi cứng tự `AI_REJECTED`, lỗi mềm Admin quyết | O2 |
| Q-2 | Quá hạn: câu chưa xử lý nằm lại lô và Admin xử lý thủ công (giao lại, chỉnh hạn, loại; không còn ép gửi gói) | Đúng như Mục 6.3, 6.4 |
| Q-3 | Mốc tính hạn vòng 2 | Đã chốt: thời điểm Admin giao việc |
| Q-4 | Giờ chốt "ngày hạn" 23:59:59 giờ Việt Nam; nhắc ngay nếu hạn < 24 giờ lúc giao | Như đề xuất |
| Q-5 | Giới hạn: số GV tối thiểu nhóm A (1 hay ≥2); Admin có bắt buộc chọn B trước khi giao không | A ≥ 1; B bắt buộc |
| Q-6 | Tên trạng thái phụ `AI_REJECTED` và `IMPORTED` (đổi từ `MANUAL`) | Như đề xuất |
| Q-7 | Các ngưỡng/tham số: **đã chốt giới hạn 50 câu/lô và 250 lượt AI/lô**; các ngưỡng khởi điểm (`overRate=0.25`, `chunkSize=10`, `maxRefillRounds=2`, T2 `0.65`/`0.85`, T3 `0.90` `SOFT`, lưu `AI_REJECTED` 90 ngày không auto-delete) giữ ở **trạng thái pilot / chưa kiểm chứng** | Đã cập nhật cấu hình pilot; hiệu chỉnh sau smoke test thật |
| Q-8 | Nguồn ngân hàng tham chiếu cho few-shot (lấy 3–5 câu đã duyệt từ DB hiện tại) và **điều khoản bản quyền** | Cần rà bằng chứng bản quyền trước phát hành |
| Q-9 | **Mô hình embedding**: mặc định pilot `gemini-embedding-001@768` qua **Gemini trực tiếp endpoint OpenAI-compatible** (không LiteLLM dự phòng ở chế độ thử) | **Trạng thái pilot / chưa kiểm chứng** đến khi smoke test sinh/C1 đạt |
| Q-10 | `pg_trgm` đã có trong migration `20261126120400_enable_pg_trgm` | Kiểm chứng `migrate deploy` trên container staging Wave 0C |
| Q-11 | Phạm vi và thời gian: sinh đề AI nay vào TL, làm đủ T3 và G5 | Cập nhật `COMMITMENT_BASELINE.md` trước khi ký; ghi rủi ro trễ |
| Q-12 | Khoảng `irt_b` −4…+4 khác `CLAUDE.md`: sửa `CLAUDE.md` và kiểm tác động chọn câu CAT | Sửa `CLAUDE.md`, kiểm test CAT |

---

## 13. Ca test bắt buộc (khi code)

- **Giao việc:** 100 câu / 5 GV A ⇒ 20 mỗi người; 103 ⇒ chênh tối đa 1; mỗi A nhận mức trộn đều skill/CEFR; B nằm trong nhóm A ⇒ `409`; thiếu B ⇒ lỗi.
- **Duyệt theo câu:** câu A loại (`REJECTED`) không tới B; B chỉ thấy câu giao cho mình; ghi `first_review`/`second_review` đúng vòng; `originalSnapshot` chỉ ghi một lần; giao việc ghi `ASSIGN` một dòng mỗi câu.
- **B:** Xác nhận/Loại từng câu; "xác nhận tất cả còn lại" chỉ ảnh hưởng câu chưa quyết; gọi API sửa hoặc "trả về" ⇒ lỗi.
- **Kiểm tra C3:** câu không đổi dùng lại kết quả; câu A sửa bị chạy lại G5; có câu mới vào ngân hàng trong lúc chờ ⇒ T1–T2 bắt trùng; lỗi cứng ⇒ `AI_REJECTED`; lỗi mềm ⇒ Admin quyết, ghi `ACCEPT_FLAG`; sửa/đổi sau khi kiểm ⇒ `FINAL_CHECK_STALE`.
- **Import & vòng đời lô:** chỉ C3/import khi lô `READY_TO_FINALIZE` (**không còn câu `DRAFT` hoặc `FIRST_APPROVED`**; quá hạn không tự mở C3 — Admin phải chờ, giao lại hoặc `cancel-pending`) và báo cáo C3 còn hiệu lực; khi C3 stale phải chạy lại và quyết lại mọi cờ mềm (không kế thừa `ACCEPT_FLAG`); import ≥ 1 câu mà còn `SECOND_APPROVED` → `PARTIALLY_IMPORTED`; lô ≥ 1 item đều kết thúc → `DONE` (kể cả 0 câu import); lô rỗng do lỗi → `FAILED`; hai Admin import cùng lúc không tạo trùng.
- **Lọc trùng:** giống hệt (T1), gần giống chữ (T2), diễn đạt lại (T3 cảnh báo), trùng giữa hai file trong lưới, trùng với câu đang chờ ở lô khác.
- **Trạng thái:** chỉ `FINAL_APPROVED` được CAT chọn; `FINAL_APPROVED` không sửa; chuyển trạng thái chỉ đi một chiều.
- **Hạn và nhắc:** hạn hai vòng xác định khi giao; Admin đổi hạn với lý do và audit; nhắc lúc 08:00 giờ Việt Nam ngày trước hạn.
- **Quyền:** GV chỉ thấy câu của mình; GV thường gọi API Admin ⇒ 403; GV không import (UC bỏ).
- **Chi phí:** vượt trần lời gọi/token ⇒ dừng và báo; cùng prompt không gọi lại; Gateway chuyển nhà cung cấp khi hết hạn mức (nhà cung cấp giả khi test).
- **Khoảng `irt_b`:** −4 và +4 hợp lệ, ngoài biên bị loại.

## 14. Bước tiếp theo

1. Bạn trả lời Q-1…Q-12 (ít nhất Q-1, Q-3, Q-5, Q-11).
2. Ghi các điều chốt thêm vào `DECISIONS_LOG`; tạo `feature-plans/ai-item-generation.md` đầy đủ.
3. Đồng bộ tài liệu theo Mục 11 (cả đổi tên `APPROVED`).
4. Thử nghiệm nhỏ trước khi code đầy đủ: sinh một lô nhỏ, đo tỷ lệ loại theo tầng, chi phí và độ trễ thật.
