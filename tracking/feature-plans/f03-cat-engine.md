# Kế hoạch triển khai: CAT Engine (Rasch 1PL + EAP + Randomized Top-5 b-matching)

- Slug: `f03-cat-engine`
- F-ID (SRS Mục IX) hoặc mô tả vấn đề nếu là bugfix: **F-03 — CAT Engine**
- Phạm vi: ✅ Tiểu luận (TL) — Rasch 1PL, EAP 41-pt, Randomized Top-5 b-matching (SRS Mục XIV: Must-have TL)
- Ngày tạo kế hoạch: 2026-09-14
- Người phụ trách: (điền tên)
- Tuần thực hiện (link): `tracking/weekly-log/Tuan-01.md`

> File này được tạo trong lúc làm rõ luồng hoạt động chi tiết của `CATEngine` với người dùng — **trước khi code** — vì phát sinh 1 điểm SRS chưa quy định rõ (Mục 3 bên dưới).

## 1. Tham chiếu bắt buộc

- SRS: Mục 4.1–4.5 (mô hình Rasch, EAP, Item Selection, Stopping Criterion), Mục 6.3 (phân bổ Item Bank theo skill), Mục VII (JSON Schema `skill_profiles`), Mục 15.5 (Redis State Machine — xác nhận `findForCAT` được gọi lại mỗi lần cần câu mới, không phải 1 lần lúc bắt đầu)
- Class Diagram liên quan: `TestSession` (orchestrator — `getNextItem()`, `submitResponse()`, `computeResult()`), `CATEngine` (`selectNextItem()`, `computeEAP()`, `checkStoppingCriterion()`), `Item`/`ItemBank` (`findForCAT()`), `AbilityEstimate`, `SessionResponse`, `SessionCacheState` — xem `Mo_ta_So_do_Lop_ClassDiagram.md` mục 5–11
- Interface/pattern có sẵn cần tuân theo: `CATEngine` là `<<service>>` không giữ state; state thật nằm ở `TestSession`/`SessionCacheState` (đã chốt ở tài liệu class diagram)
- Tiêu chí rubric bị ảnh hưởng: TC2.1 (thiết kế OOP/mở rộng), TC2.3 (log quyết định AI hỗ trợ)

## 2. Thiết kế OOP dự kiến

- Class/Interface mới hoặc bị sửa: không thêm class mới ngoài class diagram đã có; cần xác định rõ **nơi đặt logic chọn skill** (trong `CATEngine.selectNextItem()`, không đặt trong `TestSession` hay Controller — giữ đúng ranh giới `<<service>>`).
- Pattern áp dụng: Strategy có thể áp dụng cho "quy tắc chọn skill" nếu muốn dễ đổi sang tỷ lệ khác hoặc đa chiều (multidimensional) ở Khóa luận — nhưng ở Tiểu luận có thể code thẳng (round-robin) vì chỉ có đúng 1 chiến lược Must-have.
- Điểm mở rộng cho KL: nếu KL nâng cấp 2PL/multidimensional (SE riêng theo skill), điểm chọn skill này là nơi cần thay thế — nên viết như 1 hàm riêng `pickNextSkill(session): Skill` dễ tách ra thành Strategy sau, không hardcode round-robin rải rác nhiều nơi.
- **Cập nhật sau Quyết định #2:** round-robin cần nhớ "skill đã ra ở câu đầu" để alternate đúng pattern (không chỉ đếm `itemsAdministered.length % 2` vì skill bắt đầu là random, không cố định). Cần thêm field `lastSkillPicked: Skill | null` vào `SessionCacheState` (Redis) — field này **không có trong Redis Key Schema gốc của SRS** (SRS chỉ có `theta/se/items_administered/status/last_updated`), là phần mở rộng do quyết định round-robin (bản thân cũng ngoài SRS) phát sinh ra. `lastSkillPicked` do `CATEngine.pickNextSkill(session)` đọc/ghi lên `session` — không lưu trong `CATEngine` (giữ đúng nguyên tắc `<<service>>` không giữ state).
- Rủi ro "khó update về sau": nếu hardcode tỷ lệ 160:120 của Item Bank hiện tại vào logic chọn skill, khi Item Bank đổi cấu trúc (thêm skill Writing ở KL) sẽ phải sửa logic — **tránh** bằng cách không hardcode số 160/120, chỉ dùng round-robin thuần dựa trên số câu đã hỏi từng skill trong session hiện tại (đếm từ `items_administered`, không cần field cấu hình riêng).

## 3. Câu hỏi cần chốt & Quyết định

> **Quy tắc bắt buộc:** bất kỳ lựa chọn nào ảnh hưởng đến khả năng mở rộng/bảo trì về sau mà Mục 1–2 chưa có câu trả lời rõ ràng từ SRS/Class Diagram → phải dừng lại, hỏi người phụ trách/GVHD, không được tự quyết định thay.

| # | Câu hỏi | Phương án đã đưa ra & đánh đổi (trade-off) | Quyết định | Lý do chọn | Ngày chốt | Đã nhắc ở báo cáo tuần nào |
|---|---|---|---|---|---|---|
| 1 | SRS không quy định quy tắc chọn **skill nào** (Vocabulary/Grammar) cho câu hỏi tiếp theo — vì mô hình hiện tại là **unidimensional** (1 θ chung, không có SE riêng theo skill), nên không thể "dừng sớm theo skill" như đề xuất ban đầu của người dùng. | (A) Round-robin cố định — đơn giản, số câu mỗi skill gần bằng nhau, dễ test. (B) Tỷ lệ theo cấu trúc Item Bank (~57% Vocab/43% Grammar) — phản ánh đúng ngân hàng đề nhưng số câu mỗi skill không đều, khó test hơn. (C) Ưu tiên theo SE riêng từng skill — đòi hỏi nâng cấp lên mô hình đa chiều (multidimensional IRT), vượt phạm vi Must-have TL (giống việc nâng 1PL→2PL, SRS xếp Khóa luận). | **(A) Round-robin cố định** | Khớp với mô hình 1 θ chung đã chốt trong SRS cho TL; đơn giản, dễ viết unit test biết trước kết quả (vd: câu lẻ luôn Vocabulary, câu chẵn luôn Grammar); không cần thêm field cấu hình mới trong `SessionCacheState`. | 2026-09-14 | `Tuan-01.md` |
| 2 | Round-robin cần 1 skill "bắt đầu" cho câu 1 — SRS không nói skill nào hỏi trước. AI ban đầu tự chọn Vocabulary bắt đầu (chỉ vì khớp số liệu minh hoạ 14/11 trong ví dụ JSON của SRS Mục VII) mà chưa hỏi người dùng. | (A) Luôn cố định Vocabulary bắt đầu — khớp ví dụ SRS có sẵn, không cần sửa lại `Luong_Hoat_Dong_CATEngine.md`. (B) Luôn cố định Grammar bắt đầu. (C) Random 50/50 skill nào bắt đầu, từ câu 2 round-robin cố định dựa trên skill đã ra ở câu 1 — cần thêm field `lastSkillPicked` vào `SessionCacheState` để nhớ pattern, không chỉ đếm `n % 2`. | **(C) Random 50/50 lúc bắt đầu, sau đó alternate cố định theo kết quả random đó** | Người dùng cho rằng thứ tự bắt đầu "không quan trọng" — cách này vẫn giữ cân bằng số câu mỗi skill (chỉ lệch tối đa 1 câu) mà không thiên vị cố định 1 skill nào, phù hợp hơn cho việc chống đoán quy luật đề (giống lý do Randomized Top-5 tồn tại ở SRS Mục 4.4). | 2026-09-14 | `Tuan-01.md` |

## 4. Kế hoạch test

- Unit test: `pickNextSkill()` trả đúng skill theo round-robin với danh sách `itemsAdministered` biết trước (0 câu → Vocabulary; 1 câu → Grammar; 2 câu → Vocabulary...).
- Unit test: `computeEAP()` với 3 case bắt buộc theo SRS Mục 4.3 (toàn đúng, toàn sai, xen kẽ).
- Unit test: `checkStoppingCriterion()` với 4 nhánh (SE<0.35, boundary θ>1.5/θ<-2.5 + ΔSE<0.01×3 câu, đủ 25 câu, hết 45 phút) — test đúng **thứ tự ưu tiên** khi nhiều điều kiện cùng đúng.
- Integration/API test: `GET /next-item` → `POST /responses` × N lần → xác nhận state machine Redis chuyển đúng `WAITING_FOR_ANSWER` ↔ `READY_FOR_NEXT`.
- Case đặc biệt: sinh viên rất giỏi/rất yếu (θ vượt `[-2.5, 1.5]`) → phải kích hoạt Boundary Stop, không chạy hết 25 câu.

## 5. Trạng thái

- [x] Đang lên kế hoạch (Mục 1–2 đã điền, câu hỏi Mục 3 đã hỏi và chốt)
- [ ] Đang code
- [ ] Test pass
- [ ] Đã merge — commit/PR:
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md`
- [x] Đã nhắc trong `tracking/weekly-log/Tuan-01.md` tương ứng
