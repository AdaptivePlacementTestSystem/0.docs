# CHƯƠNG 2. CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ
Chương này trình bày nền tảng lý thuyết mà hệ thống dựa vào. Phần đầu là các khái niệm đo lường: lý thuyết ứng đáp câu hỏi, mô hình Rasch, hàm thông tin, ước lượng EAP, cơ chế chọn câu và quy tắc dừng của CAT, ánh xạ năng lực sang CEFR. Phần tiếp theo trình bày cơ sở cho việc sinh câu hỏi bằng LLM và các độ đo phát hiện trùng lặp. Phần cuối giải thích lý do chọn từng công nghệ. Mọi công thức trong chương được đối chiếu với mã nguồn tại commit nghiệm thu `backend@44bd3d3`.

## 2.1. LÝ THUYẾT ỨNG ĐÁP CÂU HỎI VÀ KIỂM TRA THÍCH ỨNG
### 2.1.1. Từ lý thuyết trắc nghiệm cổ điển đến IRT
Lý thuyết trắc nghiệm cổ điển (*Classical Test Theory*) coi điểm quan sát là tổng của điểm thực và sai số; độ khó, độ phân biệt của câu hỏi và độ tin cậy của đề đều phụ thuộc vào mẫu thí sinh cụ thể. Vì vậy hai thí sinh làm hai đề khác nhau không thể so sánh trực tiếp. IRT khắc phục điều này bằng cách mô hình hóa xác suất trả lời đúng một câu hỏi như một hàm của năng lực tiềm ẩn θ và các tham số của câu hỏi [7], [10]. Khi các câu hỏi đã được đặt trên cùng một thang đo, năng lực của thí sinh có thể được ước lượng từ bất kỳ tập con câu hỏi nào. Tính chất này là điều kiện tiên quyết để mỗi thí sinh nhận một bộ câu khác nhau mà kết quả vẫn so sánh được.

### 2.1.2. Mô hình Rasch một tham số và hàm thông tin
Mô hình Rasch (logistic một tham số, 1PL) [17] chỉ dùng tham số độ khó bᵢ của câu hỏi i. Xác suất thí sinh có năng lực θ trả lời đúng câu i được cho bởi công thức (2.1).

EQ: rasch | 2.1

Trong đó θ và bᵢ cùng nằm trên thang logit; khi θ = bᵢ thí sinh có xác suất đúng 50%. Hệ thống lưu bᵢ ở cột `irt_b` của bảng `items`, khoảng hợp lệ [−4, +4] được cấu hình qua biến `CAT_ITEM_B_MIN` và `CAT_ITEM_B_MAX` (quyết định `DC-34`). Mô hình Rasch được chọn cho Tiểu luận vì chỉ cần một tham số cho mỗi câu, ước lượng ổn định khi ngân hàng nhỏ và chưa có dữ liệu thi thật để hiệu chỉnh tham số phân biệt aᵢ của mô hình 2PL.

Lượng thông tin Fisher mà câu i cung cấp tại năng lực θ là tích của xác suất đúng và xác suất sai, công thức (2.2). Hàm này đạt cực đại khi θ = bᵢ, công thức (2.3).

EQ: info | 2.2

EQ: imax | 2.3

Hình 2.1 minh họa đường cong đặc trưng và hàm thông tin của hai câu có độ khó khác nhau. Câu hỏi chỉ đo tốt ở vùng năng lực gần độ khó của nó; đây là cơ sở để CAT chọn câu có bᵢ gần năng lực hiện tại.

FIG: thesis-report/assets/fig/h2_1_icc_info.png | Hình 2.1. Đường cong đặc trưng và hàm thông tin của câu hỏi trong mô hình Rasch | 15.5

Sai số chuẩn của ước lượng năng lực sau n câu xấp xỉ nghịch đảo căn bậc hai của tổng thông tin, cộng thêm thông tin của phân phối tiên nghiệm có phương sai σ², công thức (2.4).

EQ: sebound | 2.4

Vì mỗi câu Rasch đóng góp tối đa 0,25, với prior N(0, 1) và giả định mọi câu đều đặt đúng tại năng lực thí sinh (trường hợp lý tưởng nhất), sai số chuẩn sau 25 câu vẫn không nhỏ hơn 1/√(1 + 25·0,25) ≈ 0,3714. Tính trực tiếp trên lưới 41 điểm của hệ thống cho 0,3771 sau 25 câu, 0,3530 sau 29 câu và chỉ xuống 0,3475 khi đạt 30 câu. Nói cách khác, ngưỡng dừng `SE < 0,35` ghi trong đặc tả ban đầu **không thể đạt được** với mô hình Rasch trong giới hạn 25 câu. Đây là cơ sở toán học của quyết định `DC-46` ngày 03/12/2026: nâng ngưỡng dừng lên 0,45 cho Tiểu luận và giữ ngưỡng 0,35 cho mô hình 2PL ở Khóa luận, khi tham số phân biệt a ≈ 1,5 nâng thông tin cực đại lên 0,25·a² ≈ 0,56 (Hình 2.2).

FIG: thesis-report/assets/fig/h2_2_se_bound.png | Hình 2.2. Cận dưới sai số chuẩn theo số câu của mô hình 1PL và 2PL | 14

Kết quả mô phỏng 200 thí sinh ảo trước khi chốt quyết định được tóm tắt trong Bảng 2.1. Với ngưỡng 0,35, không phiên nào dừng vì đạt độ chính xác và số câu trung bình tiến sát trần 25; với ngưỡng 0,45, số câu trung bình giảm còn khoảng 17,3 câu trong khi độ chính xác quy đổi CEFR (sai lệch không quá một bậc) vẫn đạt 100%.

TABLE: Bảng 2.1. Mô phỏng so sánh ngưỡng dừng SE (N = 200, Randomized Top-5, tối đa 25 câu) {w=4.4/1.8/2.4/2.6/2.2/2.6, font=11}
| Ngân hàng mô phỏng | Ngưỡng SE | Số câu TB | % phiên đạt SE < ngưỡng | RMSE(θ) | CEFR lệch ≤ 1 bậc |
| 250 câu, b đều trên [−4, +4] | 0,35 | 24,41 | 0,0% | 0,3767 | 100,0% |
| 250 câu, b đều trên [−4, +4] | 0,42 | 20,43 | 93,0% | 0,4581 | 100,0% |
| 250 câu, b đều trên [−4, +4] | 0,45 | 17,29 | 91,5–96,5% | 0,4463 | 100,0% |
| 237 câu CLOTH + C1_PLUS | 0,42 | 20,64 | 92,5% | 0,4162 | 100,0% |
| 237 câu CLOTH + C1_PLUS | 0,45 | 17,45 | 92,5–96,0% | 0,4151 | 100,0% |
NOTE: Nguồn: `decisions/20261203_QUYET_DINH_CHOT_NGUONG_SE_045.md`. Đây là mô phỏng trước khi chốt; kết quả đo trên ngân hàng thật lúc nghiệm thu trình bày ở Mục 6.4.

### 2.1.3. Ước lượng năng lực bằng EAP trên lưới 41 điểm
Có hai phương pháp ước lượng θ phổ biến. Ước lượng hợp lý cực đại (MLE) không tồn tại khi thí sinh trả lời toàn đúng hoặc toàn sai, vì hàm hợp lý tăng đơn điệu về vô cực. Ước lượng hậu nghiệm kỳ vọng (EAP) [3] kết hợp hàm hợp lý với một phân phối tiên nghiệm, nên luôn cho giá trị hữu hạn kể cả ở câu đầu tiên. Hệ thống chọn EAP và không dùng MLE làm phương án dự phòng (chốt ngày 11/12/2026, SRS Mục 4.3).

Tích phân hậu nghiệm được tính xấp xỉ bằng tổng đều trên lưới 41 điểm cách nhau 0,2 trên đoạn [−4, +4], với prior chuẩn tắc N(0, 1), công thức (2.5). Mọi điểm lưới có cùng trọng số (tổng Riemann đều, không nhân ½ ở hai đầu mút); đây không phải cầu phương Gauss–Hermite (quyết định #101, `DC-26`). Với vectơ đáp án u = (u₁, …, uₙ), hàm hợp lý tại mỗi điểm lưới là công thức (2.6).

EQ: grid | 2.5

EQ: lik | 2.6

Ước lượng năng lực là kỳ vọng hậu nghiệm (2.7), sai số chuẩn là độ lệch chuẩn hậu nghiệm (2.8).

EQ: eap | 2.7

EQ: se | 2.8

Trong mã nguồn, `ComputeEapUseCase` tính tổng log của hàm hợp lý để tránh tràn số dưới khi số câu lớn, chặn xác suất trong khoảng [10⁻¹², 1 − 10⁻¹²], kẹp θ về [−4, +4] và đặt sàn SE ≥ 0,1. Khi chưa có câu trả lời, hệ thống trả về θ₀ = −0,5 (`CAT_THETA_INIT`). Giá trị này lệch về phía dưới để câu đầu tiên hơi dễ, giảm áp lực tâm lý cho thí sinh và chỉ ảnh hưởng đến việc chọn câu đầu. Tham số prior được đọc từ `ConfigService`, còn số điểm lưới là hằng số dùng chung `EAP_GRID_POINTS`.

### 2.1.4. Chọn câu hỏi và chọn kỹ năng
Chiến lược kinh điển là chọn câu có thông tin cực đại tại θ̂ hiện tại; với Rasch, đó là câu có |bᵢ − θ̂| nhỏ nhất. Cách này làm một số ít câu gần vùng năng lực phổ biến bị dùng lặp lại nhiều lần và dễ lộ đề [18]. Hệ thống dùng **Randomized Top-5 b-matching**: lấy 5 câu `FINAL_APPROVED` chưa dùng trong phiên có |bᵢ − θ̂| nhỏ nhất (tham số `CAT_TOP_N_ITEMS`), rồi chọn ngẫu nhiên đều một câu. Phương án này giảm một phần thông tin mỗi câu nhưng đơn giản, dễ kiểm chứng, và để dành kỹ thuật kiểm soát phơi bày Sympson–Hetter cho Khóa luận. Điều kiện lọc `FINAL_APPROVED` đặt ở tầng repository chứ không ở service, để mọi đường truy vấn của CAT đều bị ràng buộc.

Bài thi đo hai kỹ năng Từ vựng và Ngữ pháp trên cùng một thang θ. `PickNextSkillUseCase` chọn ngẫu nhiên 50/50 cho câu đầu, sau đó luân phiên cố định theo kỹ năng của câu trước (`lastSkillPicked`). Nếu kỹ năng đến lượt đã hết câu phù hợp, hệ thống chuyển sang kỹ năng còn lại; khi cả hai đều hết, phiên dừng với lý do `ITEM_BANK_BOUNDARY`.

### 2.1.5. Quy tắc dừng đa điều kiện
`CheckStoppingCriterionUseCase` kiểm tra bốn điều kiện theo thứ tự ưu tiên (SRS Mục 4.5), kết hợp quy tắc dừng theo độ chính xác với quy tắc độ dài cố định như các hệ CAT ứng dụng trong giáo dục [23]:
- **`SE_THRESHOLD`:** sai số chuẩn nhỏ hơn 0,45 (`CAT_SE_THRESHOLD`).
- **`ITEM_BANK_BOUNDARY` (Outlier Early Stop):** sau ít nhất 8 câu, θ̂ > 1,5 hoặc θ̂ < −2,5 và SE đã đi ngang, nghĩa là chênh lệch SE giữa hai cặp câu liên tiếp đều nhỏ hơn 0,01. Điều kiện này dừng sớm thí sinh ở biên năng lực mà ngân hàng không còn câu đủ khó hoặc đủ dễ để giảm SE thêm.
- **`MAX_ITEMS_REACHED`:** đủ 25 câu.
- **`TIMEOUT`:** quá hạn phiên `expires_at = min(startedAt + durationMinutes, closesAt)`, với `durationMinutes` mặc định 45 phút (cho phép 5–180). Phiên quá hạn có ít nhất 8 câu được tính `COMPLETED` với lý do `TIMEOUT`; ít hơn 8 câu được tính `ABANDONED` và không sinh hồ sơ năng lực (quyết định `Q-03`).

### 2.1.6. Ánh xạ năng lực sang CEFR và mức tin cậy
CEFR mô tả sáu bậc năng lực ngôn ngữ từ A1 đến C2 [5]. Do ngân hàng câu hỏi chưa được hiệu chỉnh bằng dữ liệu thật, hệ thống dùng các ngưỡng θ cách đều một logit theo SRS Mục 4.6 và gộp C1, C2 thành `C1_PLUS`, vì bài trắc nghiệm hai kỹ năng không đủ phân biệt hai bậc này. Mức tin cậy `CEFRConfidence` được suy từ sai số chuẩn cuối. Ngưỡng `MEDIUM` được nâng từ 0,50 lên 0,60 sau `DC-46` để dải này giữ độ rộng 0,15 (quyết định `C-4`). Toàn bộ quy tắc được tóm tắt trong Bảng 2.2.

TABLE: Bảng 2.2. Ánh xạ θ sang bậc CEFR và mức tin cậy {w=4.0/4.0/4.0/4.0}
| Khoảng θ | Bậc (`CEFRLevel`) | Sai số chuẩn cuối | Mức tin cậy (`CEFRConfidence`) |
| θ < −2,0 | `PRE_A1` | SE < 0,45 | `HIGH` |
| −2,0 ≤ θ < −1,0 | `A1` | 0,45 ≤ SE < 0,60 | `MEDIUM` |
| −1,0 ≤ θ < 0,0 | `A2` | SE ≥ 0,60 | `LOW` |
| 0,0 ≤ θ < 1,0 | `B1` | | |
| 1,0 ≤ θ < 2,0 | `B2` | | |
| θ ≥ 2,0 | `C1_PLUS` | | |
NOTE: Nguồn: SRS v3.0 Mục 4.6; `compute-result.use-case.ts` tại `backend@44bd3d3`. Ngưỡng là giá trị cấu hình, sẽ được hiệu chỉnh khi có dữ liệu thật ở Khóa luận.

## 2.2. SINH CÂU HỎI BẰNG MÔ HÌNH NGÔN NGỮ LỚN VÀ KIỂM ĐỊNH TỰ ĐỘNG
### 2.2.1. Rủi ro của câu hỏi do LLM sinh
Các nghiên cứu tổng quan về sinh câu hỏi tự động [8] chỉ ra ba nhóm lỗi thường gặp: câu sai hoặc có nhiều đáp án đúng, câu trùng lặp nguyên văn hoặc gần nguyên văn với câu đã có, và câu lệch mức độ so với yêu cầu. LLM còn có xu hướng tạo phương án nhiễu để lộ đáp án (ví dụ phương án đúng dài vượt trội) và có thể "tự tin" khẳng định đáp án sai trong lời giải. Vì vậy hệ thống không cho câu do AI sinh đi thẳng vào ngân hàng thi mà buộc qua hai lớp kiểm soát: kiểm định tự động và hai vòng duyệt của giảng viên.

### 2.2.2. Kiểm định tự động nhiều tầng
Câu hỏi và lời giải được sinh trong cùng một lời gọi bằng mô hình `gemini-3.5-flash-lite`, dựa trên tối đa năm câu mẫu đã duyệt cùng kỹ năng và bậc CEFR (*few-shot*). Mỗi câu sau đó qua các tầng kiểm định:
- **Kiểm tra cấu trúc:** đủ bốn phương án, đáp án thuộc A–D, các phương án không trùng nhau, có lời giải, độ khó nằm trong khoảng hợp lệ.
- **T1 – trùng nguyên văn:** so dấu vân tay SHA-256 của nội dung đã chuẩn hóa (Unicode NFKC, chữ thường, gộp khoảng trắng) với các câu còn hiệu lực ở lô khác; trùng thì loại cứng.
- **T2 – trùng gần:** độ tương tự trigram, trình bày ở Mục 2.2.3; từ 0,85 trở lên loại cứng (`DUPLICATE_NEAR`), từ 0,65 đến dưới 0,85 chỉ gắn cờ mềm (`DUPLICATE_NEAR_SUSPECT`) để người duyệt xem xét.
- **T3 – trùng ngữ nghĩa:** độ tương tự cosin giữa hai vectơ nhúng `gemini-embedding-001` 768 chiều; từ 0,90 trở lên gắn cờ mềm (`DUPLICATE_SEMANTIC_SUSPECT`), không tự loại.
- **G5 – giải độc lập:** một mô hình khác họ (`openai/gpt-oss-20b` qua Groq) giải lại câu hỏi mà không được biết đáp án gốc, gom tối đa 5 câu mỗi lượt; lượt thứ hai kiểm lời giải với đáp án vừa chọn. Nếu đáp án không khớp, câu được gắn cờ `INDEPENDENT_ANSWER_MISMATCH`.

Việc dùng một mô hình khác họ cho G5 nhằm giảm rủi ro hai lời gọi của cùng một mô hình mắc cùng một lỗi. Các ngưỡng T2/T3 được chốt theo `DG-04` và đọc từ biến môi trường, chưa được hiệu chỉnh bằng dữ liệu gán nhãn; đây là một hạn chế được nêu ở Mục 9.3.

### 2.2.3. Các độ đo tương tự văn bản
Khoảng cách Levenshtein [9] d_L(a, b) là số phép chèn, xóa, thay ký tự tối thiểu để biến chuỗi a thành b; dạng chuẩn hóa về [0, 1] là công thức (2.9).

EQ: lev | 2.9

Độ đo này trực quan nhưng có độ phức tạp O(|a|·|b|) cho mỗi cặp và không có chỉ mục hỗ trợ trong PostgreSQL. Để so một câu mới với toàn bộ ngân hàng, hệ thống dùng độ tương tự trigram của tiện ích `pg_trgm` [16], tức hệ số Jaccard trên tập các bộ ba ký tự liên tiếp T(·) của chuỗi đã chuẩn hóa, công thức (2.10). Độ đo này truy vấn được qua chỉ mục GIN. Trong lô đang kiểm, hàm `trigramSimilarity` viết lại cùng công thức bằng TypeScript để so các câu với nhau. Như vậy Levenshtein chỉ là phương án tham chiếu đã cân nhắc, không được dùng trong mã.

EQ: trgm | 2.10

Trùng lặp về nghĩa nhưng khác từ ngữ không phát hiện được bằng độ đo ký tự. Tầng T3 biểu diễn mỗi câu bằng vectơ nhúng u ∈ ℝᵈ (d = 768) và so bằng độ tương tự cosin, công thức (2.11). Vectơ được lưu trong bảng `item_embeddings` dưới dạng mảng số thực và tính trong ứng dụng thay vì dùng phần mở rộng pgvector, vì quy mô ngân hàng ở Tiểu luận chỉ vài trăm câu.

EQ: cos | 2.11

### 2.2.4. Duyệt hai vòng có con người tham gia
Sau kiểm định tự động, câu đạt được Admin giao cho giảng viên A theo từng câu. GV A được sửa nội dung, đáp án, lời giải rồi duyệt hoặc từ chối (`FIRST_APPROVED` / `REJECTED`). Một GV B chung cho cả lô, khác mọi GV A, xác nhận hoặc loại câu nhưng không được sửa (`SECOND_APPROVED` / `REJECTED`). Cuối cùng Admin chạy kiểm tra C3 và import câu thành `FINAL_APPROVED`. Mọi thao tác được ghi vào nhật ký kiểm toán `item_review_events`. Thiết kế "bốn mắt" này cùng nguyên tắc người sửa khác người xác nhận nhằm đáp ứng mong đợi của 69% sinh viên được khảo sát: lời giải AI chỉ đáng tin khi có giảng viên duyệt.

## 2.3. CÔNG NGHỆ SỬ DỤNG VÀ LÝ DO LỰA CHỌN
Lựa chọn công nghệ dựa trên bốn tiêu chí: (1) cả hai thành viên đã quen TypeScript nên dùng chung một ngôn ngữ cho hai phía; (2) có kiểu tĩnh và hợp đồng sinh tự động để giảm lỗi tích hợp; (3) chi phí vận hành gần bằng không trên một máy chủ Staging; (4) mở rộng được lên Khóa luận mà không phải viết lại. Bảng 2.3 trình bày công nghệ đã chọn, phương án thay thế đã cân nhắc và lý do.

TABLE: Bảng 2.3. Công nghệ sử dụng, phương án cân nhắc và lý do lựa chọn {w=2.6/3.6/3.2/6.6, font=11}
| Thành phần | Công nghệ chọn | Phương án cân nhắc | Lý do / đánh đổi |
| Máy chủ | NestJS 12 (TypeScript) [14], Clean Architecture | Express thuần; Spring Boot | Có DI, module, guard sẵn để tổ chức 14 mô-đun theo tầng; cùng ngôn ngữ với giao diện. Đánh đổi: nhiều mã khung hơn Express |
| Giao diện | Next.js 16 [21], React 19, Tailwind CSS 4 | React SPA (Vite) | Route group theo vai trò, BFF giữ JWT trong cookie HttpOnly thay vì lộ ra trình duyệt. Đánh đổi: phải vận hành thêm một tiến trình Node |
| Hợp đồng API | OpenAPI → `schema.d.ts`; gói `@apt/shared-types` v3.1.0 | Viết tay kiểu ở hai repo | Đổi DTO phía máy chủ thì giao diện báo lỗi biên dịch; enum và mã lỗi dùng chung một nguồn (#122) |
| Cơ sở dữ liệu | PostgreSQL 16, Prisma 6 | MongoDB; TypeORM | Dữ liệu quan hệ chặt (kỳ thi, phiên, câu, duyệt), cần transaction và `pg_trgm`; Prisma sinh migration và kiểu |
| Trạng thái phiên, bộ đệm | Redis 7 | Chỉ dùng PostgreSQL | Đọc/ghi trạng thái phiên dưới 1 ms, khóa `SET NX PX` chống cấp hai câu; mất bộ đệm thì khôi phục từ PostgreSQL |
| Hàng đợi việc nền | Bảng `item_batch_jobs` có lease, `review_notice_outbox`, `InProcessMailQueue` | BullMQ | Không thêm thành phần vận hành; ghi trong cùng transaction với dữ liệu nghiệp vụ (`DG-05`); BullMQ để dành cho Khóa luận |
| AI | Gemini [6] `gemini-3.5-flash-lite`, `gemini-embedding-001`; Groq `openai/gpt-oss-20b`; qua `llm-gateway` | Một nhà cung cấp duy nhất | Gói miễn phí; mô hình khác họ cho G5; cổng `llm-gateway` cho phép đổi nhà cung cấp qua cấu hình |
| Bảo mật | argon2, JWT, `@nestjs/throttler`, guard RBAC | bcrypt | argon2 chống tấn công bằng GPU tốt hơn; giới hạn tần suất theo email và IP |
| Email | nodemailer + SMTP (Brevo cho Staging) | Dịch vụ API riêng của nhà cung cấp | Không khóa vào nhà cung cấp, thay bằng cấu hình |
| Kiểm thử | Vitest, Playwright, MSW | Jest, Cypress | Vitest nhanh, tương thích ESM; Playwright chạy được trên CI không giao diện |
| Triển khai | Docker Compose, Cloudflare Tunnel, GitHub Actions, GHCR | Nginx + Let's Encrypt; Kubernetes | Không mở cổng vào máy chủ, có HTTPS miễn phí; Nginx giữ làm kiến trúc tham chiếu cho Production |
NOTE: Phiên bản lấy từ `package.json` và `deploy/docker-compose.yml` tại `backend@44bd3d3`, `frontend@855b4e8`.

Các công nghệ đã cân nhắc nhưng chưa dùng ở Tiểu luận gồm py-irt hoặc catR [11], [12] để hiệu chỉnh tham số ngoại tuyến và BullMQ cho hàng đợi phân tán. Chúng được giữ làm điểm mở rộng có giao diện rõ ràng (Mục 4.6) chứ không được mô tả là đã triển khai.

## 2.4. TỔNG HỢP TÀI LIỆU NGOẠI NGỮ ĐÃ VẬN DỤNG
Để đáp ứng yêu cầu vận dụng tài liệu học thuật và tiêu chuẩn quốc tế của tiêu chí TC4 trong Rubric đánh giá đồ án [1], nhóm tổng hợp các tài liệu ngoại ngữ trọng tâm đã được vận dụng trực tiếp vào thiết kế thuật toán, quy trình kiểm định câu hỏi, kiến trúc phần mềm và quy chuẩn bảo mật trong Bảng 2.4.

TABLE: Bảng 2.4. Tổng hợp các tài liệu ngoại ngữ trọng tâm đã vận dụng {w=4.4/7.8/3.8, font=11}
| Tài liệu ngoại ngữ | Nội dung vận dụng trực tiếp trong đề tài | Vị trí trong báo cáo |
| Rasch (1960) [17]; Hambleton et al. (1991) [7] | Công thức xác suất trả lời đúng của mô hình Rasch 1PL, hàm thông tin Fisher cực đại 0,25 và chứng minh cận dưới sai số chuẩn cho quyết định `DC-46` | Mục 2.1.2, Mục 6.4.3 |
| Bock & Mislevy (1982) [3]; van der Linden & Glas (2010) [20] | Thuật toán ước lượng năng lực hậu nghiệm kỳ vọng (EAP) và sai số chuẩn hậu nghiệm trên lưới rời rạc 41 điểm với phân phối tiên nghiệm chuẩn tắc | Mục 2.1.3, Mục 4.2.1 |
| Weiss & Kingsbury (1984) [23]; Sympson & Hetter (1985) [18] | Thiết kế chọn câu hỏi ngẫu nhiên Top-5 chống lộ đề và quy tắc dừng đa điều kiện kết hợp ngưỡng sai số chuẩn với Outlier Early Stop | Mục 2.1.4, Mục 2.1.5 |
| Council of Europe – CEFR Companion Volume (2020) [5]; CEFR-J [19] | Quy chiếu năng lực sang sáu bậc CEFR (`Pre-A1` đến `C1+`) và gán nhãn từ vựng tham chiếu khi chuẩn bị dữ liệu mẫu | Mục 1.9, Mục 2.1.6 |
| Xie et al. – CLOTH (2018) [24]; Kurdi et al. (2020) [8] | Quy trình lọc bộ dữ liệu điền khuyết CLOTH và phân tích các nhóm lỗi sinh câu hỏi tự động để thiết kế ba tầng kiểm định T1–T3 và G5 | Mục 1.9, Mục 2.2.1, Mục 2.2.2 |
| PostgreSQL `pg_trgm` [16]; Martin – Clean Architecture (2017) [13] | Công thức độ tương tự bộ ba ký tự có chỉ mục GIN cho tầng kiểm trùng T2 và kiến trúc phân bốn tầng độc lập hạ tầng cho 14 mô-đun máy chủ | Mục 2.2.3, Mục 4.2 |
| OWASP ASVS 4.0.3 (2021) [15]; Brooke – SUS (1996) [4] | Kiểm soát xác thực argon2, khóa M2M fail-closed, chống dò mã sinh viên (R-11) và thiết kế bảng hỏi đánh giá khả năng sử dụng 10 câu | Mục 3.4, Mục 6.4.1, Mục 8.1 |
NOTE: Danh mục chi tiết và thông tin xuất bản đầy đủ của từng tài liệu được liệt kê tại phần Tài liệu tham khảo.
