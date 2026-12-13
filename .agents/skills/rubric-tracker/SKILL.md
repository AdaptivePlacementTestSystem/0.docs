---
name: rubric-tracker
description: Use whenever doing any work on the TLCN Adaptive Placement Test (CAT-Rasch) project in this repo — implementing a feature/F-ID, fixing a bug, refactoring, deciding or changing any design/scope/schema/use case/screen (then the design documents SRS + Class Diagram + Use Case spec + schema + UI description must be kept in sync), writing/generating code or docs with AI help, finishing a coding task, preparing a git commit, starting a new week of work, or when the user asks to "ghi log", "cập nhật tracking", "log AI usage", "chuẩn bị báo cáo tuần", "cập nhật tiến độ", "chốt cam kết Bước 3", "lên kế hoạch tính năng". Enforces the Khoa's grading rubric (Rubric_Do_An_Mon_Hoc_CNPM_sinhvien.docx) and OOP/extensibility discipline by keeping tracking/feature-plans/, tracking/AI_USAGE_LOG.md, tracking/weekly-log/, tracking/TRACKING.md, and tracking/COMMITMENT_BASELINE.md up to date as the project is built, and by forcing any hard-to-reverse design decision to be asked to the user and logged rather than decided silently.
---

# Rubric Tracker — nhật ký & tracking cho đồ án CAT-Rasch

Đây là skill "canh gác" — nó không sinh ra sản phẩm, nó đảm bảo mọi hành động AI hỗ trợ trong dự án này đều để lại minh chứng đúng chuẩn rubric. Đọc `process/HUONG_DAN_RUBRIC_VA_TRACKING.md` một lần để hiểu bối cảnh đầy đủ; skill này chỉ tóm tắt phần "phải làm ngay bây giờ".

## Các file quản lý (đường dẫn tương đối từ gốc repo `0.docs/`)

| File | Vai trò | Cập nhật khi nào |
|---|---|---|
| `tracking/AI_USAGE_LOG.md` | Nhật ký AI — TC2.3, chống đạo văn Mục 6 | **Mỗi khi AI sinh/sửa code hoặc tài liệu có ý nghĩa** |
| `tracking/weekly-log/Tuan-XX.md` | Nhật ký tuần — Bước 3, TC2.1 (lý do đổi thiết kế), gate G2 | Đầu tuần tạo mới từ `_template.md`; cập nhật cuối mỗi phiên làm việc |
| `tracking/TRACKING.md` | Dashboard số liệu vs ngưỡng Mức 3/4/5 | Khi có số liệu mới (coverage, lint, số commit, kết quả khảo sát...) |
| `tracking/COMMITMENT_BASELINE.md` | Cam kết Bước 3 — gate G1 | Phải ký xong **trước khi qua 50% thời gian đồ án** |
| `tracking/GIT_CONVENTIONS.md` | Quy ước commit/PR — TC2.4 | Tham chiếu trước khi commit/tạo PR |
| `tracking/evidence-checklist.md` | Checklist hồ sơ minh chứng — Mục 8 | Cập nhật trạng thái ⬜→✅ khi có hồ sơ mới |
| `tracking/HUONG_DAN_BAO_CAO_TUAN.md` | Hướng dẫn chi tiết cách viết/xác nhận báo cáo tuần, ngưỡng tần suất Mức 3/4/5, ví dụ tốt/yếu | Đọc trước khi giúp soạn hoặc rà soát một báo cáo tuần |
| `tracking/PROMPT_TEMPLATE_FEATURE.md` | Mẫu prompt chuẩn (đầy đủ, 7 phần) khi triển khai 1 chức năng/vấn đề — bám SRS/Class Diagram, OOP, quy tắc "không tự quyết định" | Đọc trước khi bắt đầu triển khai bất kỳ F-ID/chức năng/bugfix không tầm thường nào |
| `tracking/PROMPT_TEMPLATE_SIMPLE.md` | Mẫu prompt rút gọn cho người ra lệnh — chỉ mô tả yêu cầu, mọi ràng buộc OOP/SRS/log ở trên vẫn áp dụng đầy đủ | Dùng khi người dùng ra lệnh nhanh; **không làm giảm** nghĩa vụ ở mục "Hành vi bắt buộc" bên dưới |
| `tracking/feature-plans/<slug>.md` | File kế hoạch cho TỪNG chức năng/vấn đề — tham chiếu SRS/Class Diagram, thiết kế OOP, bảng câu hỏi cần chốt & quyết định, kế hoạch test | Tạo từ `_template.md` **trước khi code**; cập nhật liên tục trong lúc code, đặc biệt Mục 3 (câu hỏi/quyết định) |

> ⚠️ **Không nhầm lẫn hai văn bản "cam kết":** `COMMITMENT_BASELINE.md` (Bước 3 — cam kết sản phẩm/KPI) là bắt buộc cho **mọi** đồ án, không liên quan gì đến AI. "Bản cam kết KHÔNG sử dụng AI" nhắc trong TC2.3 chỉ áp dụng cho nhóm **không** dùng AI — nhóm này có dùng AI nên không cần văn bản đó, chỉ cần duy trì `AI_USAGE_LOG.md` đầy đủ.

## Hành vi bắt buộc

### 0. Trước khi triển khai một chức năng/vấn đề (F-ID, bugfix không tầm thường, refactor) — QUAN TRỌNG NHẤT

1. **Tạo hoặc mở file kế hoạch** `tracking/feature-plans/<slug>.md` (từ `_template.md`) trước khi viết dòng code đầu tiên. Điền Mục 1–2 (tham chiếu SRS/Class Diagram, thiết kế OOP dự kiến) dựa trên ngữ cảnh đã biết. Xem đầy đủ cách dùng tại `tracking/PROMPT_TEMPLATE_FEATURE.md` (bản đầy đủ) hoặc `tracking/PROMPT_TEMPLATE_SIMPLE.md` (bản rút gọn cho người ra lệnh) — dù người dùng gõ theo bản nào, AI vẫn phải tự suy ra và điền đủ các mục còn thiếu, không được bỏ qua vì prompt ngắn.
2. **Luôn áp dụng OOP & tính mở rộng:** SOLID (đặc biệt Single Responsibility, Open/Closed), Dependency Injection qua constructor thay vì `new` trực tiếp, Value Object bất biến, không hardcode giá trị/nhánh logic có khả năng đổi (ngưỡng, thuật toán chọn item, mapping CEFR...). Nếu SRS Mục XIV đã báo trước phần này sẽ mở rộng ở Khóa luận → bắt buộc thiết kế qua interface/Strategy ngay từ Tiểu luận.
3. **Quy tắc "KHÔNG tự quyết định" (tuyệt đối, không có ngoại lệ):** nếu trong lúc code phát sinh một lựa chọn ảnh hưởng đến khả năng mở rộng/bảo trì về sau — đặt tên, cấu trúc module, chọn pattern, mức coupling giữa 2 lớp, thêm field cứng, đổi schema — và **SRS/Class Diagram không có chỉ dẫn rõ ràng** cho lựa chọn đó, thì:
   - **DỪNG LẠI ngay**, không tự chọn giúp và không code tiếp phần phụ thuộc vào lựa chọn đó.
   - Trình bày rõ câu hỏi, tối thiểu 2 phương án kèm đánh đổi (trade-off) cụ thể của từng phương án (dùng `AskUserQuestion` khi phù hợp thay vì chỉ hỏi bằng văn bản trôi nổi).
   - Sau khi người dùng chốt: ghi ngay vào Mục 3 ("Câu hỏi cần chốt & Quyết định") của `tracking/feature-plans/<slug>.md` — kể cả phương án không được chọn — **và** tóm tắt lại trong `tracking/weekly-log/Tuan-XX.md` (mục "Thay đổi thiết kế & lý do") của đúng tuần hiện tại.
4. Việc này áp dụng cho *mọi* lựa chọn kiểu vậy, không chỉ những lựa chọn "lớn" — tiêu chí là **có ảnh hưởng đến việc sửa/mở rộng về sau hay không**, không phải quy mô của thay đổi.

### 1. Sau khi sinh/sửa code hoặc tài liệu dự án có ý nghĩa
Trước khi coi phiên làm việc là xong, thêm một dòng vào bảng trong `tracking/AI_USAGE_LOG.md` với: ngày, thành viên (hỏi nếu không rõ ai đang thao tác), công cụ, phạm vi (file/module), tóm tắt prompt chính, phần AI sinh, phần cần người dùng tự sửa/kiểm chứng, commit liên quan (nếu đã biết hash thì điền, nếu chưa thì ghi "sẽ cập nhật sau commit").

Không cần ghi log cho các thao tác không tạo ra artefact cho đồ án (đọc file để tìm hiểu, trả lời câu hỏi thuần lý thuyết không đưa vào sản phẩm/báo cáo).

Nếu phiên làm việc liên quan đến thuật toán học thuật nhạy cảm (Rasch, EAP trên lưới đều 41 điểm θ ∈ [-4, +4] bước 0,2 (DC-26), IRT calibration, mapping θ→CEFR, stopping criterion) — **luôn nhắc người dùng đối chiếu công thức với SRS/tài liệu gốc trước khi merge**, và gợi ý viết case test cụ thể (SRS đã tự liệt kê 3 case bắt buộc cho EAP ở Mục 4.3 của SRS: toàn đúng, toàn sai, xen kẽ).

### 2. Trước khi giúp tạo git commit/PR
Nhắc nhanh (không cần hỏi xác nhận nếu rõ ràng): commit message theo Conventional Commits, không có secret trong diff, đã cập nhật `AI_USAGE_LOG.md` chưa nếu commit có phần AI sinh. Xem đầy đủ tại `tracking/GIT_CONVENTIONS.md`.

### 3. Đầu một tuần làm việc mới
Nếu chưa có file `tracking/weekly-log/Tuan-XX.md` cho tuần hiện tại (dựa theo ngày hệ thống và ngày trong `Tuan-01.md`/tuần gần nhất), tạo file mới từ `tracking/weekly-log/_template.md`, điền sẵn phần "Công việc đã hoàn thành" dựa trên những gì vừa làm trong phiên, để trống các phần cần con người điền (vướng mắc, xác nhận GVHD).

### 4. Khi kết thúc một phiên có thay đổi thiết kế/kiến trúc
Nếu phiên làm việc dẫn tới thay đổi so với SRS hiện tại (đổi thuật toán, schema, ngưỡng dừng, kiến trúc...), **chủ động hỏi** người dùng có muốn ghi lý do thay đổi vào nhật ký tuần hiện tại không — đây là điều kiện bắt buộc của Mức 5, TC2.1. Đồng thời chạy mục **4b** (đồng bộ bộ tài liệu thiết kế) và báo cáo tình trạng từng tài liệu trước khi kết thúc.

### 4b. Đồng bộ bộ tài liệu thiết kế khi có thay đổi — BẮT BUỘC (không để tài liệu lệch nhau)

**Lý do:** rubric TC2.1 chấm "sơ đồ/đặc tả khớp mã" và hội đồng có thể đối chiếu ngẫu nhiên. Ví dụ lịch sử: Quyết định #22 từng ghi "cần đồng bộ diagram, `Mo_ta`, `CLAUDE.md` — chưa làm", khiến `ClassDiagram.puml` giữ `WRITING` trong enum `Skill` một thời gian sau khi đã bỏ. Tài liệu lệch nhau là nợ phải trả về sau.

**Khi nào áp dụng:** mỗi khi một quyết định thiết kế được chốt, hoặc một thay đổi hoàn tất, liên quan tới: phạm vi/chức năng, use case, thực thể/thuộc tính/quan hệ, schema DB, API, luồng nghiệp vụ, phân quyền, màn hình, hay tham số thuật toán.

**Bộ tài liệu phải rà soát (các repo đặt cạnh nhau trong thư mục hệ thống: `0.docs/`, `backend/`, `frontend/`, `shared-types/`):**

| # | Tài liệu | Cần sửa khi... | Cách cập nhật |
|---|---|---|---|
| 1 | **SRS** `0.docs/requirements/SRS_TLCN_v3.0.docx` (và bản text `requirements/SRS_TLCN_v3.0.md`) | đổi phạm vi, F-ID, schema (Mục 6.2/6.2b), API (Mục X), luồng, NFR, ngưỡng | **KHÔNG sửa trực tiếp bản Final `.docx`.** Cập nhật bản text `requirements/SRS_TLCN_v3.0.md` cho thay đổi đã chốt & merge; đồng thời lập mục "Đề xuất cập nhật `SRS_TLCN_v3.0.docx` (v3.1 / cập nhật v3.0)" trong `tracking/weekly-log/Tuan-XX.md` và ghi vào `tracking/DECISIONS_LOG.md`. Chỉ sửa `.docx` khi người dùng yêu cầu rõ ở đúng phiên đó |
| 2 | **Đặc tả Use Case** `0.docs/requirements/20261016_MoHinhHoaYeuCau.docx` | thêm/bỏ/đổi UC, luồng chính/ngoại lệ, tiền/hậu điều kiện, thông báo | Như SRS `.docx`: **KHÔNG sửa trực tiếp bản Final `.docx`**, ghi bảng đề xuất cập nhật (mã UC + bước bị ảnh hưởng) vào `tracking/weekly-log/Tuan-XX.md` |
| 3 | **Use Case Diagram** `0.docs/design/usecase/AdaptivePlacementTest.xml` (+ `AdaptivePlacementTest.png`, `UC_*.png`) | thêm/bỏ UC hoặc actor, đổi quan hệ include/extend | Sửa trực tiếp file `.xml` (XMI text) bằng script; ghi nợ/nhắc xuất lại ảnh `.png` nếu chưa render lại |
| 4 | **Class Diagram** `0.docs/design/class/ClassDiagram.puml` + `ClassDiagram.mmd` + `Mo_ta_So_do_Lop_ClassDiagram.md` (+ `TLCN.drawio.xml`/`.png`) | thêm/bỏ/đổi class, thuộc tính, quan hệ, enum, phương thức | Sửa **cả 3 file text cùng lúc** để không lệch nhau; định danh giữ **tiếng Anh** (quy ước đã chốt); cập nhật bảng mô tả/số lượng trong `Mo_ta_So_do_Lop_ClassDiagram.md` (và `CLAUDE.md` nếu đổi nền tảng); ảnh `.png`/`.drawio` ghi nợ để người dùng xuất lại |
| 5 | **Schema** `backend/prisma/schema.prisma` (+ migration, seed) và bản tham chiếu `0.docs/design/class/schema.prisma` | đổi bảng/cột/quan hệ/enum | Chỉ sửa sau khi người dùng chốt (quy tắc 0.3); giữ `0.docs/design/class/schema.prisma` khớp 100% với `backend/prisma/schema.prisma`, đối chiếu lại Class Diagram và SRS Mục 6.2 |
| 6 | **Mô tả giao diện** `0.docs/design/ui/20261017_MO_TA_LUONG_ROLE_VA_MAN_HINH_CHI_TIET_CHO_AI_AGENT.md`, `0.docs/design/ui/DANH_SACH_MAN_HINH_THEO_ROLE.md`, `0.docs/tracking/feature-plans/frontend-ui.md` | đổi màn hình, luồng, chuỗi tiếng Việt, mã lỗi, view-model | Sửa các file này; đối chiếu trực tiếp mã FE (`frontend/src`) |
| 7 | **Kế hoạch tính năng** `0.docs/tracking/feature-plans/<slug>.md` | mọi quyết định liên quan | Mục 3 (câu hỏi/quyết định), Mục 1 (tham chiếu) |
| 8 | **Nhật ký** `0.docs/tracking/DECISIONS_LOG.md`, `tracking/weekly-log/Tuan-XX.md`, `tracking/AI_USAGE_LOG.md` | luôn luôn | Theo mục 0, 1, 4 |
| 9 | **`0.docs/CLAUDE.md`** | đổi tech stack, quy tắc, trạng thái triển khai hoặc danh sách tài liệu | Chỉ khi thật sự đổi nội dung nền (xem ghi chú cuối `CLAUDE.md`) |

**Quy trình (mỗi khi áp dụng):**
1. **Liệt kê tài liệu bị ảnh hưởng** cho người dùng dưới dạng bảng: tài liệu → phần cần đổi → trạng thái (☑ đã sửa / ☐ đề xuất, chờ người dùng / ⏸ hoãn, kèm lý do). Làm ngay sau khi người dùng chốt quyết định, không đợi cuối đồ án.
2. **Sửa luôn các tài liệu dạng text** (`.puml`, `.mmd`, `.md`, `.xml`, `schema.prisma`, mô tả giao diện) trong cùng phiên **nếu quyết định đã chốt**. Với `.docx` (SRS, đặc tả UC) thì ghi đề xuất như bảng trên.
3. **Không sửa tài liệu theo một thay đổi chưa được chốt.** Phương án còn đang bàn chỉ ghi vào file phân tích/kế hoạch, không đưa vào Class Diagram hay schema.
4. **Nếu hoãn:** ghi vào `tracking/weekly-log/Tuan-XX.md` mục "Nợ đồng bộ tài liệu" (tên tài liệu + việc còn thiếu) và nhắc lại ở phiên sau. Không coi thay đổi là hoàn tất khi còn tài liệu lệch mà chưa ghi nợ.
5. **Kiểm tra chéo trước khi kết thúc phiên:** các định danh (tên class, bảng, cột, enum, mã UC, mã lỗi) giống nhau giữa Class Diagram ↔ schema ↔ SRS đề xuất ↔ mô tả giao diện. Nếu thấy lệch có sẵn từ trước (không do phiên này gây ra), **báo cho người dùng**, không tự sửa lan rộng.

### 5. Theo dõi mốc 50% thời gian (gate G1)
Nếu người dùng cho biết ngày bắt đầu đồ án, tính mốc 50% (ví dụ 12 tuần → cuối tuần 6) và ghi nhớ/nhắc khi phiên làm việc diễn ra gần hoặc sau mốc đó mà `tracking/COMMITMENT_BASELINE.md` vẫn còn "⬜ CHƯA KÝ" — đây là gate nghiêm trọng nhất, không đạt = toàn bộ đồ án bị đánh giá Không đạt.

### 6. Khi người dùng yêu cầu "cập nhật tracking" / "chuẩn bị báo cáo tuần"
Đọc `tracking/TRACKING.md`, cập nhật các số liệu đo được thực tế (coverage report, kết quả lint/static analysis, số commit/tuần từ `git log`, kết quả khảo sát...) — nếu cần số liệu từ git/CI, chủ động chạy lệnh để lấy (`git log --since=... --oneline`, coverage report tool tương ứng) thay vì chỉ hỏi người dùng.

Khi giúp soạn hoặc rà soát nội dung một báo cáo tuần cụ thể, đọc `tracking/HUONG_DAN_BAO_CAO_TUAN.md` trước — kiểm tra báo cáo có đủ 7 phần bắt buộc, có cụ thể/kiểm chứng được (không viết chung chung), và nhắc người dùng về hình thức xác nhận GVHD hợp lệ (chữ ký, email reply, comment trên tài liệu — xem Mục 4 của file đó) nếu phần xác nhận còn để trống. Cũng tính giúp tần suất báo cáo hiện tại (số tuần có xác nhận ÷ tổng số tuần) và so với ngưỡng 0,5/0,8/1,0 lần/tuần khi được hỏi hoặc khi phát hiện đã lâu không có báo cáo mới.

## Ranh giới của skill này

- Không tự quyết định thay người dùng bất kỳ lựa chọn thiết kế nào ảnh hưởng khả năng mở rộng/bảo trì mà SRS/Class Diagram chưa quy định rõ — luôn hỏi trước (xem mục "0" ở trên), kể cả khi có vẻ "hiển nhiên nên chọn cách nào đó".
- Không để thay đổi thiết kế đã chốt mà không rà soát bộ tài liệu ở mục **4b**; cũng không sửa trực tiếp `requirements/SRS_TLCN_v3.0.docx` hoặc `requirements/20261016_MoHinhHoaYeuCau.docx` nếu người dùng chưa yêu cầu rõ — ghi bảng đề xuất cập nhật v3.0 / v3.1 vào `tracking/weekly-log/Tuan-XX.md` thay vào đó.
- Không tự ý ký hoặc coi như đã hoàn tất `tracking/COMMITMENT_BASELINE.md` — chỉ con người (SV + GVHD) mới xác nhận được văn bản này.
- Không tự bịa số liệu (KPI, coverage, kết quả khảo sát) để điền vào tracking — nếu chưa đo được, để trống hoặc ghi "N/A" và nói rõ với người dùng.
- Không thay thế việc đọc kỹ `process/HUONG_DAN_RUBRIC_VA_TRACKING.md` — khi người dùng hỏi cách đạt Mức 5 cho một tiêu chí cụ thể, tra cứu tài liệu đó trước khi trả lời.
