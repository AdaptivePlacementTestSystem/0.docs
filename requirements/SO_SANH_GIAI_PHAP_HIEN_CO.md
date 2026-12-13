# ĐỐI CHIẾU & SO SÁNH CÁC GIẢI PHÁP THI XẾP LỚP HIỆN CÓ (TC1)

- **Tài liệu:** Khảo sát hiện trạng & phân tích lựa chọn giải pháp (`T-W1-06` — tiêu chí Rubric `TC1`)
- **Đề tài:** Xây dựng hệ thống chẩn đoán năng lực ngôn ngữ toàn diện cho sinh viên tích hợp trí tuệ nhân tạo tự thích ứng (*Adaptive Placement Test System*)
- **Ngữ cảnh áp dụng:** Trường Cao đẳng đơn trường (50–500 sinh viên/đợt, 5–20 giảng viên & quản trị viên), tích hợp Plug-and-Play với hệ sinh thái giáo dục số **EduZ**
- **Căn cứ đối chiếu:** [SRS_TLCN_v3.0.md](./SRS_TLCN_v3.0.md), [DECISIONS_LOG.md](../tracking/DECISIONS_LOG.md), [20261203_QUYET_DINH_CHOT_NGUONG_SE_045.md](../decisions/20261203_QUYET_DINH_CHOT_NGUONG_SE_045.md)

---

## 1. Bối cảnh bài toán & Mục tiêu đối chiếu

Sinh viên năm nhất đầu vào tại các trường Cao đẳng thường có trình độ tiếng Anh phân hóa rất rộng (từ chưa đạt chuẩn `Pre-A1` đến `B2`/`C1+`). Việc tổ chức kỳ thi xếp lớp đầu khóa cần giải quyết đồng thời bốn bài toán thực tiễn:

1. **Đánh giá chính xác trong thời lượng gọn:** Không bắt sinh viên yếu làm quá nhiều câu quá khó gây nản, cũng không bắt sinh viên khá làm lại hàng loạt câu quá dễ gây mất tập trung; đồng thời phải phân loại được theo 6 mức CEFR (`Pre-A1`, `A1`, `A2`, `B1`, `B2`, `C1+`) cho hai kỹ năng cốt lõi ở giai đoạn Tiểu luận là **Vocabulary** và **Grammar**.
2. **Giảm chi phí vận hành & hạn chế lộ đề ở môi trường phòng thi tập trung:** Ngân sách triển khai ở quy mô trường Cao đẳng có giới hạn, các ca thi diễn ra nối tiếp nhau trong ngày với 50–500 sinh viên/đợt nên đề thi tuyến tính cố định rất dễ bị ghi nhớ/tuồn đề giữa ca sáng và ca chiều.
3. **Chuẩn hóa dữ liệu chẩn đoán để tích hợp EduZ:** Kết quả thi không thể chỉ là một con số tổng điểm rời rạc, mà phải xuất được **Language Competency Profile (JSON v1)** gồm ước lượng năng lực $\hat{\theta}$, sai số chuẩn $\mathrm{SE}(\hat{\theta})$, độ tin cậy (`HIGH`/`MEDIUM`/`LOW`), cờ vùng biên (`boundary_effect`), thống kê theo kỹ năng, nhóm chủ điểm yếu (`error_patterns`) và gợi ý học tập cá nhân hóa (`ai_recommendations`) để hệ sinh thái **EduZ** tiêu thụ tự động qua API M2M.
4. **Phù hợp quy mô Tiểu luận 12 tuần & kiến trúc tự chủ:** Hệ thống phục vụ mô hình đơn trường (`DC-19`), vận hành trên hạ tầng gọn nhẹ (Node.js/NestJS + Next.js + PostgreSQL + Redis, không cần cụm xử lý phức tạp như `BullMQ` ở giai đoạn Tiểu luận theo `DG-05`), nhưng vẫn đảm bảo quy trình kiểm soát chất lượng ngân hàng câu hỏi (duyệt 2 vòng bởi giảng viên kết hợp kiểm định tự động C1/C2/C3).

Tài liệu này đối chiếu **4 nhóm giải pháp hiện có** trên thực tế với **Giải pháp đề xuất (CAT–Rasch 1PL + Duyệt đề 2 vòng có AI hỗ trợ + Language Profile tích hợp EduZ)** nhằm làm rõ căn cứ khoa học, đánh đổi kỹ thuật và tính cấp thiết của kiến trúc lựa chọn.

---

## 2. Phân tích chi tiết các giải pháp hiện có & Giải pháp đề xuất

### 2.1. Giải pháp 1: Thi xếp lớp trên giấy truyền thống (Paper-based Fixed-Form Test)

- **Đặc điểm:** Giảng viên soạn một hoặc vài mã đề cố định (thường 40–50 câu trắc nghiệm bao phủ nhiều mức độ từ A1 đến B2), in đề giấy/phiếu trả lời và tổ chức thi tập trung, chấm thủ công hoặc qua máy quét phiếu OMR.
- **Ưu điểm:**
  - Quy trình quen thuộc với giảng viên và sinh viên, không phụ thuộc mạng Internet hay máy tính phòng thi tại thời điểm làm bài.
  - Dễ kiểm soát không gian vật lý trong phòng thi có giám thị trực tiếp.
- **Hạn chế trong bối cảnh trường Cao đẳng:**
  - **Lãng phí câu hỏi và sai số đo lường không đều:** Mọi thí sinh đều phải làm cùng một tập câu cố định bất kể năng lực thực tế; thí sinh yếu mất động lực khi gặp các câu vượt ngưỡng, còn thí sinh khá tốn thời gian ở các câu nền tảng.
  - **Không có cơ chế thích ứng và sai số chuẩn $\mathrm{SE}$:** Chỉ thu được điểm thô (số câu đúng), không ước lượng được vị trí năng lực liên tục $\theta$ trên thang logit hay đo độ tin cậy thống kê của từng thí sinh.
  - **Rủi ro lộ đề cao và tốn công in ấn/nhập liệu:** Số lượng mã đề giấy hữu hạn dễ bị chép lại qua các ca thi; sau khi chấm xong vẫn phải nhập tay bảng điểm mới có thể đưa vào hệ thống quản lý học tập.
  - **Không tạo được hồ sơ chẩn đoán tự động cho EduZ:** Không có lời giải chi tiết cá nhân hóa theo từng câu đã làm hay JSON Profile phân tích chủ điểm yếu.

### 2.2. Giải pháp 2: Biểu mẫu / Quiz trực tuyến dạng tĩnh (Google Forms / Microsoft Forms)

- **Đặc điểm:** Đưa bộ đề trắc nghiệm cố định (hoặc chia section tĩnh) lên công cụ biểu mẫu trực tuyến miễn phí; hệ thống tự chấm điểm ngay sau khi nộp và xuất bảng tính Excel/CSV.
- **Ưu điểm:**
  - Chi phí khởi tạo gần như bằng 0 (tận dụng bộ công cụ văn phòng có sẵn), triển khai nhanh trong vài giờ mà không cần đội ngũ phát triển phần mềm.
  - Tự động hóa khâu chấm trắc nghiệm và tổng hợp danh sách điểm thô theo cột.
- **Hạn chế trong bối cảnh trường Cao đẳng:**
  - **Không hỗ trợ mô hình IRT/CAT:** Không thể chọn câu hỏi kế tiếp dựa trên lịch sử trả lời của từng thí sinh hay tính toán sai số chuẩn $\mathrm{SE}(\hat{\theta})$ để dừng bài thi sớm.
  - **Dễ lộ đề & gian lận cơ học:** Nếu không xây dựng ngân hàng câu đủ lớn và cơ chế phân nhánh thích ứng, cùng một bộ câu hỏi lặp lại sẽ nhanh chóng bị chia sẻ giữa các sinh viên; các công cụ form tĩnh cũng thiếu cơ chế State Machine chống double-submit hay quản lý hạn phiên theo kỳ thi kết hợp danh sách thí sinh (`ExamRound` / roster).
  - **Thiếu quy trình kiểm duyệt ngân hàng câu hỏi:** Không có luồng sinh/nhập lô câu hỏi, kiểm tra trùng lặp hay rà soát chéo 2 vòng giữa các giảng viên trước khi phát hành đề.
  - **Không tương thích trực tiếp với EduZ:** Dữ liệu đầu ra chỉ là bảng tính phẳng theo từng câu trả lời hoặc tổng điểm, không có API M2M chuẩn hóa `Language Competency Profile` và không có giải thích AI theo từng câu.

### 2.3. Giải pháp 3: Hệ thống khảo thí CAT thương mại (Duolingo English Test, ETS TOEFL/TOEIC, Pearson/Cambridge Placement)

- **Đặc điểm:** Các nền tảng khảo thí thích ứng thương mại quy mô toàn cầu, sử dụng ngân hàng câu hỏi được hiệu chuẩn IRT nhiều tham số (1PL/2PL/3PL), thuật toán kiểm soát độ phơi bày câu hỏi chặt chẽ và hệ thống giám sát thi trực tuyến chuyên sâu.
- **Ưu điểm:**
  - Độ tin cậy tâm trắc học rất cao nhờ kho câu hỏi khổng lồ đã qua hiệu chuẩn thực nghiệm trên hàng triệu thí sinh.
  - Hỗ trợ đầy đủ thích ứng thời gian thực, rút ngắn số lượng câu hỏi nhưng vẫn giữ độ chính xác đo lường cao.
- **Hạn chế trong bối cảnh trường Cao đẳng:**
  - **Chi phí vận hành theo lượt thi không phù hợp ngân sách xếp lớp nội bộ:** Các hệ thống thương mại thu phí bản quyền/lượt thi tính theo từng thí sinh mỗi lần kiểm tra đầu vào; với quy mô 50–500 sinh viên/đợt qua nhiều kỳ thi trong năm, chi phí lặp lại vượt quá khả năng chi trả của bài toán xếp lớp nội bộ một trường Cao đẳng.
  - **Không tự chủ dữ liệu và mã nguồn:** Toàn bộ ngân hàng câu hỏi, lịch sử làm bài và thuật toán đều đóng kín (black-box) ở nhà cung cấp bên thứ ba; nhà trường không thể tùy chỉnh chuẩn đầu ra hay đưa bộ đề nội bộ chuyên ngành vào thi.
  - **Khó tích hợp sâu với hệ sinh thái EduZ:** Đầu ra thường chỉ là chứng chỉ/phiếu điểm tổng quát hoặc bảng báo cáo theo chuẩn riêng của hãng, không phát sinh đúng cấu trúc JSON `error_patterns` (`topic_tag`, `severity`), `ai_recommendations` và endpoint REST Pull M2M phục vụ lộ trình học tập nội bộ của EduZ (`SRS Mục VII`).

### 2.4. Giải pháp 4: Nền tảng LMS mã nguồn mở có plugin Quiz (Moodle Quiz / Canvas LMS)

- **Đặc điểm:** Triển khai một hệ thống quản lý học tập (LMS) mã nguồn mở hoàn chỉnh như Moodle hoặc Canvas, sử dụng module Quiz tích hợp sẵn (hỗ trợ ngân hàng câu hỏi phân loại theo category, chọn ngẫu nhiên câu hỏi từ pool và xem lại điểm).
- **Ưu điểm:**
  - Mã nguồn mở, tự chủ hạ tầng lưu trữ dữ liệu trên máy chủ của trường, không mất phí bản quyền theo đầu sinh viên.
  - Cộng đồng lớn, có sẵn quản lý lớp học, phân quyền giảng viên/sinh viên và xuất file bảng điểm CSV.
- **Hạn chế trong bối cảnh trường Cao đẳng:**
  - **Chức năng Quiz mặc định chưa hỗ trợ CAT–IRT chuẩn:** Moodle/Canvas tiêu chuẩn chỉ hỗ trợ rút câu ngẫu nhiên theo độ khó gán tay tĩnh hoặc chia nhánh điều kiện cứng, không có sẵn động cơ ước lượng năng lực **EAP theo mô hình Rasch 1PL** trên lưới điểm liên tục, cũng như không có **Outlier Early Stop** khi chạm biên ngân hàng đề.
  - **Cồng kềnh so với vai trò microservice chẩn đoán (node đầu tiên của EduZ):** Triển khai cả một LMS nguyên khối chỉ để làm bước Placement Test tạo ra dư thừa module (diễn đàn, nộp bài tập, quản trị khóa học...), làm phức tạp việc bảo trì và tích hợp Plug-and-Play với EduZ.
  - **Thiếu quy trình tạo và duyệt câu hỏi AI 2 vòng khép kín:** Các plugin quiz truyền thống không tích hợp sẵn pipeline sinh đề theo cặp `(skill, CEFR)`, lọc trùng 3 tầng (`T1` băm chuẩn hóa, `T2` `pg_trgm`, `T3` embedding cosine), kiểm tra đáp án độc lập `G5`, và luồng duyệt 2 giảng viên A/B lưu vết `originalSnapshot`.

### 2.5. Giải pháp đề xuất: Adaptive Placement Test System (CAT–Rasch 1PL + Duyệt đề 2 vòng có AI + Language Profile EduZ)

- **Kiến trúc cốt lõi:** Microservice độc lập (NestJS Clean Architecture + Next.js + PostgreSQL + Redis, công bố HTTPS cho môi trường Staging gọn nhẹ qua Cloudflare Tunnel `cloudflared`), phục vụ mô hình đơn trường (`DC-19`), đóng vai trò node chẩn đoán đầu tiên (`DIAGNOSE`) trong hệ sinh thái **EduZ**.
- **Động cơ thi thích ứng CAT–Rasch 1PL:**
  - Mô hình Rasch 1PL $P(\theta, b_i) = \frac{e^{(\theta - b_i)}}{1 + e^{(\theta - b_i)}}$ với độ khó câu hỏi hiệu chuẩn trong dải `irt_b ∈ [-4, +4]` (`DC-34`), khởi tạo $\theta_0 = -0.5$ (giữa dải A2, phù hợp phân phối sinh viên Cao đẳng đầu vào).
  - Ước lượng năng lực theo thời gian thực bằng phương pháp Bayes **EAP** trên **lưới đều 41 điểm** $\theta_k \in [-4, +4]$, bước $0.2$, phân phối tiên nghiệm chuẩn $\mathcal{N}(0, 1)$ (`DC-26`, tích phân số kiểu hình thang chạy in-process TypeScript `< 50 ms`).
  - Chọn câu hỏi theo chiến lược **Randomized Top-5 $b$-matching** lọc trên các câu `FINAL_APPROVED` theo vòng luân phiên kỹ năng (Vocabulary / Grammar), giảm xác suất lộ đề cùng câu đầu từ 100% xuống 20%.
  - Cơ chế dừng đa tầng ưu tiên: $\mathrm{SE}(\hat{\theta}) < 0.45$ (`DC-46`), **Outlier Early Stop** ($\theta > 1.5$ hoặc $\theta < -2.5$ kèm $\Delta\mathrm{SE} < 0.01$ trong 3 câu liên tiếp sau $\ge 8$ câu), trần tối đa **25 câu**, và hạn phiên theo kỳ thi (`expires_at = min(startedAt + durationMinutes, closesAt)`).
- **Quy trình xây dựng & kiểm soát ngân hàng câu hỏi (2 vòng + AI):**
  - Admin khởi tạo lô câu hỏi (AI sinh theo lô tối đa 50 câu với trần 250 lượt AI/lô hoặc import `.xlsx`), hệ thống tự động chạy 3 tầng lọc trùng (`T1` hash, `T2` `pg_trgm` `0.65`/`0.85`, `T3` `gemini-embedding-001` `0.90` theo `DG-04`) và kiểm định độc lập `G5` qua kiến trúc lai Gemini + Groq tại 3 điểm kiểm (`C1`/`C2`/`C3`).
  - Giảng viên duyệt 2 vòng độc lập: **GV vai A** sửa nội dung (lưu `originalSnapshot` lần sửa đầu) và duyệt/từ chối (`FIRST_APPROVED`/`REJECTED`); **GV vai B** chung cấp lô xác nhận (`SECOND_APPROVED`/`REJECTED`), sau đó Admin kiểm tra `C3` và import chính thức (`FINAL_APPROVED`).
- **Tích hợp EduZ & Bền vững dữ liệu:**
  - Dual-Write đồng bộ PostgreSQL + Redis State Machine (`DG-05`, bỏ `BullMQ` ở giai đoạn Tiểu luận để giữ kiến trúc gọn nhẹ nhưng không mất dữ liệu phiên khi Redis miss).
  - Xuất **Language Competency Profile JSON v1** đúng chuẩn `SRS Mục VII` (`Q-05`, có `formatCefrLabel` ánh xạ `PRE_A1` → `Pre-A1`, `C1_PLUS` → `C1+`) qua cổng M2M bảo vệ bằng `EDUZ_API_KEY` fail-closed (`503`/`401`).

---

## 3. Bảng so sánh đa tiêu chí (10 tiêu chí)

| STT | Tiêu chí đánh giá | 1. Thi giấy truyền thống | 2. Google / Microsoft Forms | 3. CAT thương mại (DET / ETS / Pearson) | 4. LMS mở (Moodle / Canvas Quiz) | 5. Giải pháp đề xuất (CAT–Rasch 1PL + AI + EduZ) |
|---|---|---|---|---|---|---|
| **1** | **Cơ chế thích ứng IRT/CAT** | Không (đề tuyến tính cố định) | Không (tối đa rẽ nhánh section tĩnh thủ công) | Có (IRT 1PL/2PL/3PL chuyên sâu, đóng kín) | Mặc định không có CAT–IRT; plugin cộng đồng hạn chế, khó tùy biến EAP | **Có:** Rasch 1PL + EAP lưới đều 41 điểm $[-4, +4]$ (`DC-26`) + Randomized Top-5 |
| **2** | **Số câu & thời lượng** | Cố định dài (thường 40–50 câu, ~45–60 phút) | Cố định theo độ dài biểu mẫu đã tạo | Ngắn gọn (thích ứng theo độ chính xác đạt chuẩn) | Cố định theo số câu cấu hình trong Quiz | **Ngắn gọn thích ứng:** Tối đa 25 câu; mô phỏng $N=200$ dừng sớm TB **17,29–17,80 câu** với `SE < 0.45` (`DC-46`) |
| **3** | **Độ chính xác / Sai số chuẩn `SE`** | Chỉ có điểm thô, không đo được `SE` từng thí sinh | Chỉ có điểm thô, không có khoảng tin cậy | Rất cao (kho đề đã hiệu chuẩn quy mô lớn) | Không tính `SE(θ)` theo Bayes EAP | **Định lượng rõ:** Tính $\hat{\theta}$, $\mathrm{SE}(\hat{\theta})$, KTC 95%, phân tầng `HIGH`/`MEDIUM`/`LOW` (`<0.45` / `<0.60` / $\ge 0.60$) & cờ `boundary_effect` |
| **4** | **Chống lộ đề** | Kém (vài mã đề giấy cố định dễ sao chép giữa các ca) | Kém (chỉ xáo trộn thứ tự câu/đáp án trong cùng bộ đề) | Rất tốt (ngân hàng rất lớn + kiểm soát exposure) | Trung bình (rút ngẫu nhiên từ pool nhưng không ghép theo $\theta$) | **Khá tốt ở quy mô TL:** Randomized Top-5 $b$-matching giảm xác suất trùng câu đầu từ 100% → 20%; định hướng KL nâng lên Sympson-Hetter |
| **5** | **Kiểm duyệt ngân hàng câu hỏi** | Kiểm duyệt thủ công trên file Word/giấy, khó truy vết | Không có quy trình duyệt hay lịch sử sửa câu | Do đội ngũ chuyên gia khảo thí nội bộ hãng kiểm soát | Có phân loại ngân hàng đề, thiếu luồng duyệt 2 vòng & check trùng tự động | **Chặt chẽ & có vết:** AI check C1/C2/C3 (T1–T3 + G5) + duyệt 2 vòng độc lập GV A/B + lưu `originalSnapshot` & `ItemReviewEvent` |
| **6** | **Giải thích đáp án cá nhân hóa** | Không (chỉ công bố đáp án chung nếu có) | Chỉ hiện phản hồi tĩnh soạn tay sẵn theo từng câu | Thường không trả giải thích sư phạm chi tiết theo từng câu | Chỉ hiện feedback tĩnh do GV nhập sẵn | **Có:** Lời giải AI sinh đồng bộ cùng câu hỏi (`explanations`) + gợi ý lộ trình (`ai_recommendations`) & thống kê `error_patterns` theo chủ điểm |
| **7** | **Chi phí vận hành** | Tốn chi phí in ấn, giấy thi, nhân công coi/chấm thi | Thấp (gần 0đ nếu dùng bản miễn phí/trường sẵn có) | Cao (phí bản quyền / tính tiền theo từng lượt thí sinh) | Trung bình (chi phí VPS tự host một LMS nguyên khối) | **Thấp & kiểm soát được:** Mã nguồn tự chủ, tận dụng gói Free/pay-per-use Gemini + Groq và trần cứng **50 câu/lô, 250 lượt AI/lô** |
| **8** | **Khả năng tích hợp nội bộ EduZ** | Không (phải nhập liệu thủ công từ bảng điểm giấy) | Kém (export CSV/Google Sheet thủ công, không có schema chuẩn) | Thấp (đóng, không xuất cấu trúc `error_patterns` nội bộ EduZ) | Trung bình (cần viết plugin/adapter LTI hoặc đồng bộ riêng) | **Tích hợp sẵn (Plug-and-Play):** REST Pull M2M (`EDUZ_API_KEY`) trả `Language Competency Profile JSON v1` khớp `SRS Mục VII` (`Q-05`) |
| **9** | **Tự chủ dữ liệu / Mã nguồn** | Toàn quyền nội bộ nhưng dữ liệu nằm rời rạc trên giấy | Phụ thuộc nền tảng đám mây Google/Microsoft | Không tự chủ (vendor lock-in hoàn toàn) | Cao (mã nguồn mở tự host, nhưng cấu trúc DB nặng cho LMS chung) | **Hoàn toàn tự chủ:** 100% mã nguồn, schema PostgreSQL (`schema.prisma`), OpenAPI contract và dữ liệu phản hồi thuộc quyền nhà trường |
| **10** | **Độ phù hợp quy mô Tiểu luận 12 tuần** | Không có giá trị kỹ thuật phần mềm mới để bảo vệ | Quá đơn giản, không đáp ứng yêu cầu thiết kế kiến trúc phần mềm | Không khả thi tự xây dựng lại thuật toán 3PL/giám sát AI trong 12 tuần | Quá dư thừa ở phần LMS nhưng lại thiếu lõi thuật toán CAT + AI workflow | **Tối ưu & cân bằng:** Tập trung đúng lõi CAT–Rasch 1PL, quy trình duyệt đề 2 vòng & cổng EduZ; cắt hạng mục nặng sang `[KL]` (`DG-05`, `Q-04`) |

---

## 4. Phân tích đánh đổi (Trade-offs) & Kết luận lựa chọn kiến trúc đề xuất

Việc lựa chọn **Adaptive Placement Test System** thay cho 4 giải pháp hiện có đi kèm những đánh đổi kỹ thuật có chủ đích, đã được phân tích và chốt thống nhất trong quá trình thực hiện đồ án:

1. **Chọn mô hình Rasch 1PL + ngưỡng `SE < 0.45` thay vì IRT 2PL/3PL ngay ở Tiểu luận (`DC-46`, `DC-26`):**
   - *Đánh đổi:* Không có tham số phân biệt $a_i$ nên thông tin Fisher tối đa mỗi câu là $I_{\max}(\theta) = 0.25$, khiến $\mathrm{SE}$ tối thiểu sau 25 câu trên lưới EAP 41 điểm vào khoảng $0.377 > 0.35$. Do đó, nhóm chứng minh định lượng và điều chỉnh ngưỡng dừng sớm từ `0.35` lên **`0.45`** (giữ dải `MEDIUM` là `[0.45, 0.60)` theo đồng thuận `C-4`), giúp đạt trung bình 17,29–17,80 câu và >91% phiên dừng sớm trong trần 25 câu thay vì giữ ngưỡng `0.35` làm 94,5% thí sinh phải thi kịch trần.
   - *Lý do chấp nhận:* Rasch 1PL không cần tổ chức Pre-test hiệu chuẩn hàng trăm mẫu cho tham số $a_i, c_i$, phù hợp hoàn toàn với giai đoạn Tiểu luận 12 tuần; mô hình **IRT 2PL** và ngưỡng `SE < 0.35` được bảo lưu rõ cho giai đoạn **Khóa luận tốt nghiệp**.
2. **Chọn Randomized Top-5 $b$-matching thay vì Sympson-Hetter Exposure Control:**
   - *Đánh đổi:* Với ngân hàng mục tiêu 280 câu (trong đó vùng A2–B1 mật độ câu trung bình), Randomized Top-5 chỉ giảm xác suất lặp câu đầu tiên xuống còn 20% chứ không áp trần phơi bày cứng $\le 0.3$ cho toàn đợt thi 50–500 sinh viên.
   - *Lý do chấp nhận:* Phù hợp kích thước ngân hàng câu hỏi ban đầu và chi phí tính toán đơn giản (1 truy vấn SQL kết hợp chọn ngẫu nhiên); Sympson-Hetter sẽ kích hoạt ở Khóa luận khi dữ liệu lịch sử `session_responses` đủ lớn.
3. **Chọn kiến trúc đơn trường (`DC-19`) & Dual-Write đồng bộ (`DG-05`) thay vì Multi-tenant & `BullMQ`:**
   - *Đánh đổi:* Không hỗ trợ nhiều trường học dùng chung một cụm triển khai và chấp nhận độ trễ ghi PostgreSQL đồng bộ trong từng request nộp đáp án (vẫn đạt `< 300 ms p95` ở quy mô 50–500 SV/đợt) cùng việc hoãn `POST /auth/refresh` và `POST /auth/logout` sang `[KL]` (`Q-04`).
   - *Lý do chấp nhận:* Loại bỏ rủi ro mất phản hồi khi Redis sập (reconstruct 100% phiên thi từ PostgreSQL), loại bỏ các thành phần vận hành nặng nề (`BullMQ`, multi-tenant guard), giúp hoàn thành trọn vẹn 22 chức năng cốt lõi đúng tiến độ 12 tuần với độ ổn định cao.
4. **Chọn kiến trúc AI lai Gemini + Groq & giới hạn cứng theo lô (`DG-04`, quyết định 27/11 & 04/12/2026):**
   - *Đánh đổi:* Giới hạn mỗi lô tối đa 50 câu và trần 250 lượt gọi AI/lô; chất lượng câu hỏi phụ thuộc kiểm duyệt hai vòng của giảng viên A/B trước khi lên `FINAL_APPROVED`.
   - *Lý do chấp nhận:* Kiểm soát triệt để chi phí API và lỗi giới hạn tốc độ (`429`), vừa tận dụng được khả năng sinh câu/giải thích/embedding của Gemini (`gemini-embedding-001`) vừa tận dụng khả năng kiểm đáp án độc lập `G5` chéo mô hình qua Groq.

### Kết luận

Trong bối cảnh một trường Cao đẳng cần bài thi xếp lớp đầu vào **ngắn gọn, có cơ sở đo lường tâm trắc học, kiểm soát được chất lượng ngân hàng câu hỏi, chi phí hợp lý và xuất được hồ sơ năng lực chuẩn hóa tích hợp EduZ**, cả bốn giải pháp hiện có đều tồn tại khoảng trống lớn về kỹ thuật hoặc chi phí. **Adaptive Placement Test System** giải quyết trực diện các khoảng trống này với phạm vi được kiểm soát chặt chẽ cho Tiểu luận 12 tuần và lộ trình mở rộng mạch lạc lên Khóa luận tốt nghiệp.

---

## 5. Tài liệu tham chiếu

1. [SRS_TLCN_v3.0.md](./SRS_TLCN_v3.0.md) — Đặc tả kỹ thuật & thiết kế hệ thống (Mục I, III, IV, VI, VII, VIII, XIV, XV, XVI, XVII).
2. [DECISIONS_LOG.md](../tracking/DECISIONS_LOG.md) — Nhật ký quyết định kỹ thuật (`DC-19`, `DC-26`, `DC-34`, `DG-04`, `DG-05`, `C-1..C-5`, `Q-04`, `Q-05`).
3. [20261203_QUYET_DINH_CHOT_NGUONG_SE_045.md](../decisions/20261203_QUYET_DINH_CHOT_NGUONG_SE_045.md) — Chứng minh toán học và kết quả mô phỏng cho `DC-46` (`SE < 0.45`).
