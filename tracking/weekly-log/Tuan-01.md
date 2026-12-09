# Tuần 1 ({dd/mm} – {dd/mm}) — điền lại đúng ngày bắt đầu thực tế

## Thành viên tham gia & vai trò tuần này
- (điền 2 thành viên)

## Công việc đã hoàn thành
- [x] Hoàn thiện SRS v2.4/2.5 (Rasch/EAP/Item Bank/Dual-Write/RBAC/NFR) — đã có sẵn trước khi lập hệ thống tracking này.
- [x] Xác định bài toán và xác định các yêu cầu của bài toán (đối chiếu SRS).
- [x] Phân tích mô hình lớp (Class Diagram) 31 lớp, 10 enum theo 5 bounded context — đối chiếu SRS.
- [x] Đọc và phân tích Rubric chấm điểm của Khoa (`Rubric_Do_An_Mon_Hoc_CNPM_sinhvien.docx`).
- [x] Thiết lập hệ thống tracking: `tracking/` (AI Usage Log, Commitment Baseline, Git Conventions, Evidence Checklist, Dashboard, Weekly Log) và Skill Claude Code `.claude/skills/rubric-tracker/`.
- [x] Họp làm việc với GVHD — ClassDiagram được đánh giá đạt, cần tinh chỉnh một vài điểm (đã chốt và cập nhật, xem mục "Thay đổi thiết kế & lý do" bên dưới).
- [ ] Khởi tạo `git init` cho repository chính thức (chưa làm — cần làm ngay khi bắt đầu viết code).
- [ ] Bắt đầu khảo sát/phỏng vấn bên liên quan cho TC1 (SV, GV).

## Đối chiếu với khối lượng cam kết (Bước 3)
- Chưa áp dụng — `COMMITMENT_BASELINE.md` chưa ký (đúng kế hoạch, hạn là trước Tuần 6).

## Vướng mắc / rủi ro phát sinh
- Chưa có git repository → rủi ro cho gate G2/G8 nếu trì hoãn; cần init trong tuần tới.
- Cần xác định chính xác ngày bắt đầu 12 tuần với GVHD để các mốc (Tuần 6, 7-8, 9-10, 11) trong `docs/HUONG_DAN_RUBRIC_VA_TRACKING.md` khớp lịch thật.

## Thay đổi thiết kế & lý do
- **2026-09-14 — Bỏ `EduZServiceAccount` khỏi phạm vi Tiểu luận.** Sơ đồ gốc `TLCN-Phương.drawio.png` (và bản mô tả `Mo_ta_So_do_Lop_ClassDiagram.md`) vẽ `EduZServiceAccount` như một class/entity riêng (`<<M2M>>`). Khi được hỏi "dựa vào đâu mà có entity này?", đối chiếu lại `SRS_TLCN (3).md` dòng 691 (bảng chốt phạm vi Must-have TL vs Spec KL) thì "RBAC chi tiết (M2M, EduZ Service Account)" được SRS xếp rõ vào **Spec/Khóa luận**, không phải Must-have Tiểu luận.
  - **Quyết định (do người dùng chốt, không phải AI tự quyết):** Ở Tiểu luận, EduZ chỉ là actor bên ngoài xác thực bằng **API Key cấu hình qua `.env`/config**, kiểm tra qua middleware/guard (gán role tương đương `EDUZ_SERVICE` cho request) — **không** tạo bảng/entity riêng trong DB.
  - **Lý do:** Khớp đúng phạm vi Must-have SRS đã chốt, tránh code dư (over-engineering) một phần đã được SRS xếp lịch cho Khóa luận.
  - Đã sửa `0.docs/Mo_ta_So_do_Lop_ClassDiagram.md` (mục 2, bảng quan hệ, tóm tắt luồng Mục IX) để ghi rõ điều chỉnh này, có ghi chú "sơ đồ gốc vẫn đúng cho tầm nhìn Khóa luận".
  - **Còn cần làm:** Xác nhận với người đã vẽ `TLCN-Phương.drawio.png` xem có đồng ý cập nhật lại sơ đồ gốc hay không; khi triển khai Guard RBAC (F-01/NFR 15.4) code đúng theo hướng API Key config, không tạo bảng `eduz_service_account`.
- **2026-09-14 — Chốt quy tắc chọn skill cho `CATEngine.selectNextItem()`: Round-robin cố định.** SRS Mục 4.1 chỉ đặc tả mô hình Rasch 1PL **unidimensional** (1 θ chung cho cả bài thi), không quy định quy tắc chọn skill (Vocabulary/Grammar) cho từng câu hỏi, và không có SE riêng theo skill để dùng làm điều kiện dừng riêng như đề xuất ban đầu.
  - **Quyết định (do người dùng chốt):** dùng **Round-robin cố định** — `pickNextSkill()` xen kẽ Vocabulary/Grammar dựa trên số câu đã hỏi trong session (`itemsAdministered.length % 2`), không dựa vào tỷ lệ Item Bank (160:120) hay SE riêng từng skill.
  - **Lý do:** khớp đúng mô hình 1 θ chung đã chốt cho Tiểu luận; đơn giản, dễ viết unit test biết trước kết quả; phương án "ưu tiên theo SE riêng từng skill" đòi hỏi nâng cấp lên mô hình đa chiều (multidimensional IRT) — vượt phạm vi Must-have TL, tương tự việc nâng 1PL→2PL mà SRS đã xếp cho Khóa luận.
  - Đã tạo `tracking/feature-plans/f03-cat-engine.md` (kế hoạch cho F-03 CAT Engine, ghi đầy đủ câu hỏi/quyết định này ở Mục 3) và `0.docs/Luong_Hoat_Dong_CATEngine.md` (mô tả luồng chi tiết bắt đầu→kết thúc bài thi kèm ví dụ số liệu, áp dụng đúng quyết định này).
  - **Còn cần làm:** Khi code `pickNextSkill()`, viết đúng như đã chốt (đếm số câu trong session, không đọc tỷ lệ Item Bank); nếu KL sau này đổi chiến lược, chỉ sửa đúng hàm này (đã thiết kế để dễ tách thành Strategy).
- **2026-09-14 — Chốt phạm vi quyền của `Admin` (RBAC ngoài phạm vi SRS đã đặc tả).** SRS Mục 15.4 chỉ xác nhận "Admin toàn quyền" ở đúng 1 endpoint (`GET /placement-profiles/:student_id`); các module khác (`ItemBank` CRUD/Approve — F-02, `ClassReport` — F-09) SRS chỉ nói đến quyền của `Teacher`, không nhắc đến `Admin`.
  - **Quyết định (do người dùng chốt):** hiểu theo nghĩa đen "toàn quyền" — `Admin` = mọi quyền của `Teacher` (CRUD/duyệt `ItemBank`, xem `ClassReport`) nhưng **không giới hạn theo `institution_id`**, cộng thêm quyền quản lý `User`/`Institution` mà `Teacher` không có.
  - **Lý do:** khớp nghĩa đen "toàn quyền" đã có trong SRS; nhất quán với cách `ProfileAccessGuard` hiện tại đã cho `ADMIN` pass through không cần so `institutionId`.
  - Đã note vào `0.docs/Mo_ta_So_do_Lop_ClassDiagram.md` (mục 4, subsection "Phân biệt quyền chi tiết") — phân biệt rõ 4 vai trò `Student`/`Teacher`/`Admin`/`EduZ System (M2M)`.
  - **Còn cần làm:** Khi viết Guard cho `ItemBank`/`ClassReport` (F-02/F-09), áp dụng đúng quy tắc "Admin luôn pass qua check institution_id" — SRS chưa có sẵn code guard mẫu cho 2 module này như đã có cho `placement-profiles`, cần tự viết theo đúng quyết định trên.
- **2026-09-14 — Chốt skill bắt đầu cho round-robin: random 50/50 (không cố định Vocabulary).** Sau khi chốt round-robin (quyết định cùng ngày ở trên), phát sinh tiếp 1 điểm nhỏ: skill nào hỏi ở **câu 1**? AI ban đầu tự chọn Vocabulary (chỉ vì khớp số liệu ví dụ 14/11 trong SRS) mà chưa hỏi — bị người dùng phát hiện khi hỏi lại "vậy ban đầu nó chọn skill như nào".
  - **Quyết định (do người dùng chốt):** câu 1 random 50/50 giữa Vocabulary/Grammar; từ câu 2 alternate cố định dựa trên skill đã ra ở câu 1 (không phải đếm chẵn/lẻ số câu).
  - **Lý do:** người dùng cho rằng thứ tự bắt đầu không quan trọng; random giữ được tinh thần "chống đoán quy luật đề" giống lý do Randomized Top-5 tồn tại (SRS Mục 4.4), tránh mọi sinh viên luôn bắt đầu bằng cùng 1 skill.
  - **Hệ quả kỹ thuật phát sinh (AI tự phát hiện, không phải quyết định mới):** cần thêm field `lastSkillPicked` vào `SessionCacheState` (ngoài Redis Key Schema gốc của SRS) để nhớ pattern; và **phải khôi phục đúng `lastSkillPicked` trong `reconstructFromResponses()`** sau khi Redis mất dữ liệu (suy ra từ `skill` của `SessionResponse` cuối cùng), nếu không sẽ random lại giữa bài thi và phá vỡ alternate pattern.
  - Đã sửa `tracking/feature-plans/f03-cat-engine.md` (thêm quyết định #2, cập nhật Mục 2 thiết kế OOP) và `0.docs/Luong_Hoat_Dong_CATEngine.md` (Mục II, ví dụ số liệu, Mục V).
- **2026-09-18 — Tinh chỉnh ClassDiagram theo góp ý GVHD (ClassDiagram đã đạt, đây là các điều chỉnh nhỏ trước khi triển khai code).**
  - **Institution ↔ User:** đổi từ quan hệ 1-nhiều sang **association** (không còn multiplicity 1-nhiều một chiều); bỏ luôn field `institutionId` trong `User`.
  - **Item:** bỏ các field cuối lớp dùng để hiệu chuẩn độ khó câu hỏi (calibration fields) — không thuộc phạm vi Must-have Tiểu luận ở giai đoạn này.
  - **Bỏ hẳn class `ItemBank`** khỏi Class Diagram.
  - **Thêm field tường minh** `responses: List<SessionResponse>` (vào lớp giữ quan hệ với `SessionResponse`) để thể hiện rõ mối quan hệ, thay vì chỉ suy ra ngầm.
  - **Thêm class `EAPComputationState`** gồm: `theta` hiện tại, `se` hiện tại, `posteriorWeights: float[41]` (mảng xác suất sinh viên thuộc 41 điểm năng lực tương ứng). Cache sẽ tham chiếu tới class này thay vì giữ rời rạc 2 field `theta` + `se` như trước.
  - **Quyết định (do người dùng chốt, không phải AI tự quyết):** các điều chỉnh trên đến từ buổi họp trực tiếp với GVHD.
  - **Còn cần làm:** ~~cập nhật lại file mô tả Class Diagram (`0.docs/Mo_ta_So_do_Lop_ClassDiagram.md`) và sơ đồ gốc cho khớp 5 thay đổi trên~~ — **đã làm, xem bullet bên dưới** (2026-09-18, sau khi có ảnh `TLCN-Trang-1.drawio.png`).
- **2026-09-18 — Bỏ kế hoạch tự tổ chức Pre-test cho ≥60 SV để calibrate Item Bank Cold-Start; chuyển sang sourcing nguồn câu hỏi có độ khó chuẩn.** SRS v2.1–v2.5 (Mục 6.1 giai đoạn 2, Mục 6.4 giai đoạn 1, Mục XII) đặc tả tổ chức một đợt thi "Pre-test" (40 câu, tuyến tính) cho ≥60 sinh viên tình nguyện ở Tuần 7–8, sau đó tự chạy IRT calibration (py-irt, MMLE) ở Tuần 9–10 để tính $b_i$.
  - **Quyết định (do người dùng chốt cùng GVHD Phương, không phải AI tự quyết — xem `tracking/DECISIONS_LOG.md` #1):** Bỏ hẳn đợt Pre-test tự tổ chức. Thay vào đó, $b_i$ ban đầu của Item Bank được lấy/quy đổi từ một **nguồn câu hỏi/ngân hàng đề đã có độ khó chuẩn hóa từ trước** (CEFR-graded hoặc đã IRT-calibrated). Item không tìm được độ khó chuẩn từ nguồn sẽ dùng fallback CEFR anchor + GV Ngoại ngữ review. Việc tự chạy calibration MMLE (py-irt) từ dữ liệu tự thu thập được dời sang giai đoạn "học liên tục" — không bắt buộc cho Tiểu luận, chỉ là hướng mở rộng Khóa luận (F-12).
  - **Lý do:** GVHD Phương nhận xét khối lượng công việc tổ chức riêng một đợt thi cho ≥60 SV (tuyển tình nguyện viên, tổ chức thi, thu thập dữ liệu) là quá lớn so với quy mô Tiểu luận 2 người/12 tuần — cần thu hẹp phạm vi.
  - Đã sửa `SRS_TLCN_v2.6_Final.docx` (bản mới, giữ nguyên `SRS_TLCN_v2.5_Final.docx` làm lịch sử): cập nhật Mục 4.2 (θ₀), 4.4 (footnote exposure), Mục V (Quyết định 2 — Offline Calibration không bắt buộc TL), Mục 6.1 (bảng Kế hoạch Bootstrap: thay giai đoạn "Pre-test Run"/"IRT Calibration" bằng "Sourcing độ khó chuẩn"/"Validate & Fallback"; NOTE fallback CEFR anchor), Mục 6.4 (Giai đoạn 1 Cold-Start viết lại), Mục IX (F-12 mô tả lại là tinh chỉnh liên tục, không phải Cold-Start), Mục XII (lộ trình Người 2 Tuần 1–2/7/9–10), Risk Register (R1 bỏ "tuyển SV", R2 đổi thành rủi ro "nguồn độ khó chuẩn không đủ/không khớp"), bảng Must-Have TL vs Spec KL (thêm dòng ghi nhận Pre-test bị loại khỏi phạm vi), Changelog (thêm dòng v2.6).
  - **Còn cần làm:** xác định nguồn câu hỏi/ngân hàng đề độ khó chuẩn cụ thể (chưa chốt, xem `tracking/DECISIONS_LOG.md` #1) — cần làm trước Tuần 7; khi tìm được nguồn, cập nhật lại tên/link nguồn cụ thể vào SRS Mục 6.1 và ghi log quyết định mới nếu có thay đổi kỹ thuật phát sinh (ví dụ cách quy đổi thang đo về logit).
- **2026-09-18 — Cập nhật `0.docs/Mo_ta_So_do_Lop_ClassDiagram.md` theo sơ đồ mới `TLCN-Trang-1.drawio.png`.** Người dùng gửi ảnh sơ đồ lớp đã vẽ lại theo đúng 5 thay đổi chốt với GVHD (mục bullet phía trên), yêu cầu cập nhật tài liệu mô tả cho khớp.
  - AI đọc trực tiếp ảnh, đối chiếu từng field/method/quan hệ với bản `.md` cũ, viết lại toàn bộ tài liệu theo cấu trúc cũ (giữ phong cách diễn giải "vì sao cần" cho khách hàng/hội đồng).
  - **Không tự quyết định** với các điểm đọc từ ảnh nhưng không rõ ràng/mâu thuẫn với bản cũ — đánh dấu ⚠️ ngay đầu tài liệu và tại đúng mục liên quan, thay vì tự suy luận rồi viết như thể đã chốt:
    1. Nhóm `AuthProvider`/`JwtAuthProvider`/`EduZSSOAdapter`/`EduZSSOClient` không xuất hiện trong `TLCN-Trang-1.drawio.png` — tên file gợi ý có thể chỉ là 1 trang trong nhiều trang; **giữ nguyên** mô tả Auth cũ, không xoá.
    2. `Explanation` chuyển từ gắn với `SessionResponse` sang gắn với `Item` (1 Item — 0..1 Explanation) — thay đổi nghiệp vụ thật (giải thích dùng chung cho mọi SV cùng làm 1 câu, thay vì riêng từng lượt trả lời).
    3. `AIExplainerService.generateRecommendations()` không còn trong sơ đồ dù `LanguageProfile.aiRecommendations` vẫn còn field.
    4. `ClassReport` không có đường nối tới `LanguageProfile` trong hình.
    5. `Item` không vẽ field audit (`approvedBy`/`approvedAt`/`createdAt`/`updatedAt`) ngoài các field hiệu chỉnh độ khó đã chốt bỏ.
  - **Còn cần làm:** gửi lại 5 điểm ⚠️ trên cho Phương (người vẽ sơ đồ) xác nhận từng điểm là chủ đích hay chỉ giản lược khi vẽ; nếu xác nhận Auth đã bị bỏ khỏi phạm vi thật thì phải xoá mục II.3 và cập nhật lại SRS (hiện SRS chưa nhắc gì đến việc bỏ Auth); `ClassDiagram.mmd`/`ClassDiagram.puml` ở gốc repo **chưa được đồng bộ** theo sơ đồ mới này.

## Cập nhật AI Usage Log tuần này?
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md`.
- Tóm tắt: Claude Code hỗ trợ đọc/đối chiếu rubric + SRS + class diagram, sinh toàn bộ tài liệu hướng dẫn và hệ thống tracking/Skill trong `docs/`, `tracking/`, `.claude/skills/rubric-tracker/`. Nhóm cần đọc lại và điều chỉnh số liệu KPI trong `COMMITMENT_BASELINE.md` cho khớp thực tế trước khi ký.

## Kế hoạch tuần tiếp theo (Tuần 2)
- Cập nhật lại Class Diagram + file mô tả theo đúng các tinh chỉnh đã chốt với GVHD (Institution-User association, bỏ institutionId, bỏ calibration fields ở Item, bỏ ItemBank, thêm responses, thêm EAPComputationState).
- Làm Use Case (xác định danh sách use case) và đặc tả Use Case chi tiết.
- Vẽ lược đồ Sequence Diagram cho các luồng chính (đặc biệt luồng CAT).
- Khởi tạo repository (NestJS + Next.js scaffold), cấu hình ESLint/Prettier/Husky theo `tracking/GIT_CONVENTIONS.md`.
- Bắt đầu khảo sát SV/GV cho TC1 (mục tiêu ≥30 phiếu hoặc ≥3 phỏng vấn).
- Soạn thảo bảng ánh xạ user story + acceptance criteria từ F-01→F-10 (SRS Mục IX) để bổ sung cho TC2.1.

## Xác nhận
- Sinh viên: _____________ Ngày: _______
- GVHD (chữ ký/email xác nhận): _____________ Ngày: _______
