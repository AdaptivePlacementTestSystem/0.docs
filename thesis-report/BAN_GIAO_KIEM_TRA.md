# BIÊN BẢN BÀN GIAO KIỂM TRA — BÁO CÁO TIỂU LUẬN CHUYÊN NGÀNH

## 1. Thông tin chung

| Hạng mục | Nội dung |
|---|---|
| **Tên đề tài** | Xây dựng hệ thống chẩn đoán năng lực ngôn ngữ toàn diện cho sinh viên tích hợp trí tuệ nhân tạo tự thích ứng *(hệ thống Adaptive Placement Test — CAT–Rasch 1PL)* |
| **Tệp báo cáo chính** | `docs-repo/thesis-report/build/Nhom06_BaoCao_TLCN_CAT-Rasch.docx` *(kèm bản `.pdf` kết xuất đồng bộ cùng thư mục)* |
| **Quy mô báo cáo** | **108 trang** tổng cộng: **15 trang đầu** (2 trang bìa có viền đôi + 13 trang đánh số La Mã `i`–`xiii` gồm Phiếu nhận xét GVHD/GVPB, Lời cảm ơn, Tóm tắt, Abstract, Mục lục, Danh mục hình/bảng/chữ viết tắt), **thân báo cáo 71 trang** (Chương 1–9, đánh số Ả Rập `1`–`71`, nằm chuẩn trong khung 50–100 trang của Mẫu 5), **2 trang** Tài liệu tham khảo và **20 trang** Phụ lục A–K (gồm 5 trang ngang A4 Landscape cho Sơ đồ thành phần, Sơ đồ triển khai và 3 trang Sơ đồ lớp); **39 bảng**, **25 hình**, **11 công thức OMML**, **24 tài liệu tham khảo** |
| **Ngày cập nhật bàn giao** | 12/12/2026 |
| **Công cụ biên soạn & chuẩn hóa** | Claude Code (`Opus 5.5` — soạn bản đầu) & Antigravity (`Gemini 4 Carbon` — chuẩn hóa đồng bộ hình thức, sơ đồ, hình ảnh, mục lục và quy cách Mẫu 5); đã ghi nhận tại `docs-repo/tracking/AI_USAGE_LOG.md` |
| **Căn cứ số liệu nghiệm thu** | `backend@44bd3d3`, `frontend@855b4e8`, `0.docs@9e5cab3`, `testing/BAO_CAO_NGHIEM_THU_CAM_KET.md` v2.0 (12/12/2026) |
| **Trạng thái Git** | **Chưa commit, chưa push** (`thesis-report/` là thư mục mới chưa theo dõi trong `docs-repo`) |

---

## 2. Danh mục bàn giao

| Đường dẫn (tính từ `docs-repo/thesis-report/`) | Vai trò & Nội dung |
|---|---|
| `build/Nhom06_BaoCao_TLCN_CAT-Rasch.docx`, `.pdf` | Báo cáo hoàn chỉnh đã cập nhật trường Mục lục/Danh mục tự động và kết xuất PDF (sản phẩm chính để kiểm tra) |
| `content/00_front.md`, `00_abbrev.md` | Lời cảm ơn, Tóm tắt, Abstract, Danh mục chữ viết tắt |
| `content/11_chuong1.md` … `19_chuong9.md` | Nội dung văn bản, bảng biểu và lệnh chèn hình/công thức của Chương 1 đến Chương 9 (đã bổ sung Mục 2.4 Bảng tổng hợp tài liệu ngoại ngữ và khớp tên đề mục theo mẫu Thầy Phụng) |
| `content/20_tltk.md`, `21_phuluc.md` | Tài liệu tham khảo (24 mục chia Tiếng Việt / Tiếng nước ngoài, sắp xếp theo thứ tự chữ cái tên tác giả) và Phụ lục A–K |
| `scripts/build_report.py` | Bộ sinh `.docx` tái lập từ `content/*.md` (khung bìa viền đôi, phiếu nhận xét Mẫu 5A/5B, style chuẩn Mẫu 5, bảng chữ 11–12pt có padding, khung placeholder nét đứt, xoay trang ngang Landscape cho sơ đồ lớn) |
| `scripts/equations.py` | Định nghĩa MathML → OMML cho 11 công thức toán học (Rasch 1PL, Fisher Information, cận dưới SE, EAP 41 điểm, Levenshtein, trigram, cosine) |
| `scripts/make_figs_ch2.py`, `make_diagrams.py` | Script vẽ lại Hình 2.1, 2.2 và các sơ đồ khối Hình 3.1–3.4 (as-is và to-be), 4.1, 4.3, 7.1 (đã xử lý hộp nền trắng cho nhãn và đường nối vuông góc không cắt đè qua hộp/chữ) |
| `scripts/prepare_assets.py` | Script cắt chuẩn và đóng khung viền mảnh cho ảnh giao diện Chương 5 (`assets/ui/`) và biểu đồ quỹ đạo `DEF-026` Chương 6 (`h6_1_def026.png`) từ `testing/evidence/` |
| `scripts/word_finalize.ps1` | Script PowerShell gọi Word COM cập nhật Mục lục, Danh mục hình/bảng, đồng bộ style TOC, xuất `.pdf` và kiểm tra tổng số trang |
| `scripts/render_pages.py` | Tiện ích xuất từng trang PDF ra ảnh PNG để rà soát trực quan |
| `assets/logo_fit_hcmute.png`, `assets/fig/`, `assets/ui/` | Logo Khoa, hình vẽ lý thuyết/sơ đồ khối và ảnh chụp giao diện thực tế đã chuẩn hóa |
| `BAN_GIAO_KIEM_TRA.md` | Văn bản bàn giao và hướng dẫn rà soát này |

> **Phạm vi tác động ngoài thư mục `thesis-report/`:** Chỉ sửa duy nhất tệp `docs-repo/tracking/AI_USAGE_LOG.md` để ghi nhật ký sử dụng AI theo quy tắc TC2.3. Hoàn toàn không chỉnh sửa mã nguồn trong `apt-workspace/` hay tài liệu gốc trong `docs-repo/requirements/`.

---

## 3. Cách dựng lại báo cáo

Yêu cầu môi trường trên Windows: Python 3 (`python-docx`, `lxml`, `matplotlib`, `Pillow`, `PyMuPDF`) và Microsoft Word.

Chạy hai lệnh sau tại thư mục `D:\TLCN\docs-repo\thesis-report`:

```powershell
python scripts/build_report.py
powershell -ExecutionPolicy Bypass -File scripts/word_finalize.ps1
```

*(Nếu có chỉnh sửa sơ đồ khối hoặc ảnh giao diện gốc, chạy `python scripts/make_diagrams.py` và `python scripts/prepare_assets.py` trước khi chạy hai lệnh trên).*

- Kết quả hợp lệ khi màn hình in: `TOTAL_PAGES=108`.
- **Lưu ý quan trọng:** Khi cần chỉnh sửa câu chữ hoặc số liệu, **chỉ sửa trong các tệp `content/*.md` rồi chạy lại hai lệnh dựng báo cáo**, tuyệt đối **không sửa trực tiếp vào tệp `.docx`** vì lần dựng kế tiếp sẽ ghi đè toàn bộ tệp `.docx`.

---

## 4. Những gì đã tự kiểm tra

| Hạng mục kiểm tra tự động & trực quan | Kết quả |
|---|---|
| Chuỗi hướng dẫn/ví dụ của tệp mẫu (`"Hướng dẫn:"`, `"Ví dụ minh họa"`, `"Nguyễn Văn An"`, `"Trần Thị Bình"`, `"đặt lịch phòng thực hành"`) | **0 phát hiện** (đã xóa sạch) |
| Ký hiệu LaTeX thô (`$`), khối mã Markdown rò rỉ ra văn bản | **0 phát hiện** |
| Địa chỉ IP máy chủ, khóa API, mật khẩu, JWT/token, email thật chưa che | **0 phát hiện** |
| Thứ tự đánh số bảng (39 bảng), hình (25 hình), công thức (11 công thức) theo từng chương và phụ lục | **Liên tục, không nhảy số, 100% tham chiếu chéo khớp bảng/hình có thật** |
| Trích dẫn và sắp xếp Tài liệu tham khảo | **24/24 tài liệu đều được trích dẫn trong văn bản**; chia 2 nhóm Tiếng Việt / Tiếng nước ngoài và **xếp đúng thứ tự chữ cái tên tác giả** |
| Trang trắng, trang rớt 1–2 dòng mục lục, lỗi đè chữ trên sơ đồ, ảnh UI dính thanh cuộn/vỡ sticky sidebar | **Không còn** (đã kiểm tra trực quan toàn bộ 108 trang PDF) |
| Quy cách trình bày Mẫu 5 (`Mau-5-TrinhBay-KLTN.pdf`) & Mẫu Thầy Phụng (`BaoCao-Mau-ThayPhung.docx`) | Khổ A4, lề trái 3 cm – trên/dưới/phải 2 cm; Times New Roman 13pt, giãn dòng 1,5; Heading 1 (14pt IN HOA đậm giữa), Heading 2 (13pt IN HOA đậm trái), Heading 3 (13pt thường đậm trái), Heading 4 (13pt thường nghiêng trái); chữ trong bảng 11–12pt; tên bảng 11pt đậm trên bảng, chú thích bảng 10pt nghiêng dưới bảng, tên hình 11pt đậm dưới hình; đánh số La Mã phần đầu, số Ả Rập từ Chương 1; 5 trang sơ đồ lớn xoay ngang A4 Landscape sắc nét |

---

## 5. Danh sách để người kiểm tra soát kỹ

### 5.1. Thông tin hành chính
- [ ] **Tên đề tài trên trang bìa và hai phiếu nhận xét:** Hiện đang lấy theo phiếu đăng ký và báo cáo cũ (*"Xây dựng hệ thống chẩn đoán năng lực ngôn ngữ toàn diện cho sinh viên tích hợp trí tuệ nhân tạo tự thích ứng"*). Cần xác nhận giữ tên này hay đổi sang tên hẹp hơn theo phạm vi Tiểu luận.
- [ ] **Thông tin trường, khoa, bộ môn, sinh viên, GVHD:** Kiểm tra chính xác cách ghi tên trường trên bìa (*"TRƯỜNG ĐẠI HỌC CÔNG NGHỆ KỸ THUẬT TP. HỒ CHÍ MINH"* theo mẫu mới của Thầy Phụng vs tên cũ trong Mẫu 5 PDF), MSSV (`23110289`, `23110203`), khóa (`2023 – 2027`) và học vị/họ tên GVHD (`TS. Mai Anh Thơ`).
- [ ] **Lời cảm ơn:** Đọc soát nội dung để đảm bảo phù hợp với mong muốn của hai thành viên.

### 5.2. Bảng 12 số liệu chính cần đối chiếu ngẫu nhiên với nguồn

| # | Số liệu trong báo cáo | Vị trí trong báo cáo | Nguồn gốc để đối chiếu |
|---|---|---|---|
| 1 | 13/16 hạng mục cam kết `PASS`, 3 `PARTIAL` (C5, M3, M5), 0 `FAIL` | Tóm tắt, Mục 6.4.1, Chương 9 | `testing/BAO_CAO_NGHIEM_THU_CAM_KET.md` v2.0 |
| 2 | BE: 771/771 unit + 59/59 E2E (`0 skipped`); FE: 380/380 unit + 6/6 Playwright | Bảng 6.1, Mục 6.4.1 | CI run `48930929521` (BE), `48931041064` (FE) |
| 3 | Độ phủ tổng BE 80,11% (4.024/5.023 dòng); thấp nhất `item-generation` 74,11% | Bảng 6.4 | `testing/evidence/20261212-final-acceptance/m4_coverage_develop_44bd3d3.txt` |
| 4 | UAT 101 ca kiểm thử: 99 `Pass`, 2 `Suspended` (`STU_028`, `TCH_025`) | Bảng 5.1, Bảng 6.3, Bảng F.1 | `testing/cases/*.yaml`, `testing/output/TLCN_TestCases.xlsx` |
| 5 | 11 lỗi UAT (2 Critical, 5 Major, 4 Minor), 11/11 `Verified` | Bảng 6.5, Mục 6.5 | `testing/DEFECT_LOG.md` |
| 6 | Mô phỏng N = 200: trung bình 17,91 câu, 98,5% dừng do SE, RMSE 0,4524 | Mục 6.4.3, Bảng 9.1 | `BAO_CAO_NGHIEM_THU_CAM_KET.md` v2.0; `npm run simulate:cat -- --seed=20261211` |
| 7 | 611 câu `FINAL_APPROVED` (100% có lời giải); 91,67% (55/60) đạt C1; sinh lô trung vị 7,39 s | Bảng 6.3, Bảng 9.1 | `BAO_CAO_NGHIEM_THU_CAM_KET.md` v2.0 (C3, M9, M10, M11) |
| 8 | Trùng lặp mã `jscpd`: 2,85% (BE) / 2,75% (FE); `oxlint` 0 lỗi; `ESLint` 0 lỗi, 2 cảnh báo | Bảng 5.2 | Log GitHub Actions các run CI nghiệm thu |
| 9 | 80/80 PR đã merge trên 3 repo (`30` BE, `22` FE, `28` docs) đều có review chéo (100%) | Bảng 5.3, Mục 5.5 | `gh pr list --state merged` trên tổ chức `AdaptivePlacementTestSystem` |
| 10 | Lịch sử chạy `pipeline.yml` (100 run BE, 68 run FE) và thời lượng trung vị từng chặng | Bảng 7.2 | `gh run list --workflow pipeline.yml` ngày 12/12/2026 |
| 11 | 388 dòng nhật ký AI và 31 lỗi/ảo giác AI (trước khi ghi thêm các dòng soạn báo cáo) | Mục 5.6, Bảng 5.4, Bảng B.1 | `tracking/AI_USAGE_LOG.md` |
| 12 | Khảo sát 36 sinh viên (23 đã thi phần mềm / 13 chưa thi) và các tỉ lệ thống kê | Mục 1.3, Bảng 1.2, Phụ lục D | Tệp biểu mẫu `tracking/survey/` — **cần đối chiếu tệp phản hồi gốc** |

### 5.3. Nội dung chuyên môn, công thức & ranh giới phạm vi
- [ ] Kiểm tra 11 công thức (2.1)–(2.11) khớp với SRS Mục IV: Rasch 1PL, $I_{\max} = 0{,}25$, cận dưới SE dẫn tới `DC-46` (`SE < 0,45`), EAP lưới đều 41 điểm $[-4, +4]$ bước $0{,}2$ với prior $\mathcal{N}(0,1)$ và không dùng MLE fallback.
- [ ] Kiểm tra thứ tự ưu tiên 4 điều kiện dừng tại Mục 2.1.5 khớp SRS Mục 4.5 và `CheckStoppingCriterionUseCase` (`SE_THRESHOLD` → `ITEM_BANK_BOUNDARY` / Outlier Early Stop có $\Delta\text{SE} < 0{,}01$ → `MAX_ITEMS_REACHED` → `TIMEOUT` theo luật 8 câu `Q-03`).
- [ ] Kiểm tra Mục 2.2.3 nêu đúng thực tế mã nguồn: Levenshtein chỉ là phương án tham chiếu đã cân nhắc, còn mã thật dùng `pg_trgm` (T2) và cosine trên `gemini-embedding-001` (T3).
- [ ] Kiểm tra mọi hạng mục `[KL]` (`Writing`, IRT 2PL `SE < 0,35`, Sympson–Hetter, EduZ SSO, Multi-tenant, `BullMQ`, `refresh`/`logout` server-side) chỉ nằm ở Mục 1.6.2 (Ngoài phạm vi), điểm mở rộng kiến trúc (Mục 4.6) và Hướng phát triển (Mục 9.4), không chỗ nào viết như đã triển khai.

### 5.4. Hình ảnh giao diện & sơ đồ
- [ ] Ảnh giao diện (Hình 5.1–5.5) được trích từ bộ bằng chứng nghiệm thu Staging (`testing/evidence/20261212-final-acceptance/` và `20261212-staging-verify/`), hiển thị tên tài khoản kiểm thử (`"Sinh viên Giả Một"`, `"Nguyễn Văn B"`, `"Quản trị viên (dữ liệu giả)"`). Nhóm xác nhận giữ nguyên minh chứng nghiệm thu thật này hay chụp lại với tên hiển thị khác.
- [ ] Kiểm tra khi in thử các trang ngang A4 Landscape (Hình 4.2, Hình 4.6, Hình E.1–E.3) và các sơ đồ tuần tự (Hình 4.4, 4.5, E.4–E.7).

---

## 6. Chín (09) tồn tại đã biết và việc cần làm

*(6 mục đầu hiện đang được đóng khung viền nét đứt ghi rõ **`[CẦN BỔ SUNG MINH CHỨNG THẬT – …]`** trong báo cáo để đảm bảo nguyên tắc không bịa minh chứng).*

| # | Tồn tại đã biết | Vị trí trong báo cáo | Việc con người cần thực hiện |
|---|---|---|---|
| 1 | Chưa có tệp xuất phản hồi gốc của 36 phiếu khảo sát SV; chưa khảo sát GV/khảo thí | Mục 1.3, Phụ lục D | Xuất CSV/PDF phản hồi từ Google Form (ẩn danh email/tên) và đính kèm vào Phụ lục D |
| 2 | Bản cam kết v2.1 (Gate G1) và 13 báo cáo tuần (Gate G2) chưa có chữ ký/xác nhận GVHD | Mục 1.8, 1.10, Phụ lục A, C | Xin chữ ký hoặc email xác nhận của GVHD, chèn bản scan vào Phụ lục A và Phụ lục C |
| 3 | Workflow `rollback.yml` mới kiểm ở mức đọc mã, chưa từng kích hoạt chạy thật trên Staging | Mục 7.3 | Chạy thử 1 lần quay lui trên Staging, lưu mã run + log và cập nhật lại đoạn `PLACEHOLDER:` ở `17_chuong7.md` |
| 4 | Chỉ số Uptime 72 giờ liên tục (`M5`) chưa đo đủ cửa sổ 72 giờ (đợt cũ mới đo 22,17 giờ) | Mục 7.4 | Bật UptimeRobot / Better Stack probe 5 phút vào `/api/v1/ready` đủ ≥ 72 giờ, xuất báo cáo thay vào `17_chuong7.md` |
| 5 | Chưa tổ chức thực nghiệm khả năng sử dụng với người dùng ngoài nhóm, chưa có điểm SUS | Chương 8, Phụ lục H | Tổ chức thực nghiệm vòng 1 (≥ 10 SV + 2 GV), thu phiếu SUS 10 câu, cập nhật `18_chuong8.md` và Phụ lục H |
| 6 | Chưa có kết quả quét kiểm tra trùng lặp / đạo văn cho cuốn báo cáo này | Phụ lục I | Chạy phần mềm kiểm tra trùng lặp theo quy định của Khoa và chèn báo cáo vào Phụ lục I |
| 7 | Sơ đồ ca sử dụng (`AdaptivePlacementTest.xml`) chưa cập nhật sau quyết định 03/11 (còn chữ `"package"` và 8 UC cũ) | Mục 3.3.1 (Hình 3.5), Bảng 4.2, Mục 9.3 | Cập nhật tệp XMI trong `design/usecase/`, xuất lại `AdaptivePlacementTest.png` rồi dựng lại báo cáo |
| 8 | Ngân hàng Staging còn 34 câu dữ liệu giả lộ đáp án ở trạng thái `FINAL_APPROVED` (`OBS-03`) | Bảng 5.5, Mục 6.5, Mục 9.3 | Thống nhất nhóm để gỡ/hạ trạng thái 34 câu giả trước khi tổ chức thi thử với người dùng thật |
| 9 | Dòng nhật ký AI của phiên soạn báo cáo trong `tracking/AI_USAGE_LOG.md` đang đề `"Phương (cần xác nhận)"` | `docs-repo/tracking/AI_USAGE_LOG.md` | Xác nhận và điền chính xác tên thành viên thực hiện phiên làm việc |

---

## 7. Ghi nhận ý kiến kiểm tra và quy trình hoàn tất

### 7.1. Bảng ghi nhận xét của người kiểm tra

| # | Trang / Mục | Nội dung nhận xét / Điểm cần chỉnh sửa | Mức độ *(Phải sửa / Nên sửa / Góp ý)* | Người xử lý | Trạng thái |
|---|---|---|---|---|---|
| 1 | | | | | ☐ |
| 2 | | | | | ☐ |
| 3 | | | | | ☐ |
| 4 | | | | | ☐ |
| 5 | | | | | ☐ |
| 6 | | | | | ☐ |

### 7.2. Các bước sửa và commit sau khi kiểm tra xong

1. Chỉnh sửa nội dung hoặc thay các dòng `PLACEHOLDER:` trong `docs-repo/thesis-report/content/*.md`, sau đó chạy lại hai lệnh ở **Mục 3** để sinh lại `.docx` và `.pdf`.
2. Mở tệp `build/Nhom06_BaoCao_TLCN_CAT-Rasch.docx` trên Microsoft Word kiểm tra nhanh lần cuối trước khi in ấn / xuất đĩa CD.
3. Tạo nhánh mới từ `develop` và commit theo đúng quy ước `docs-repo/tracking/GIT_CONVENTIONS.md` (không commit thẳng vào nhánh bảo vệ):
   ```powershell
   cd D:\TLCN\docs-repo
   git checkout -b docs/add-thesis-report
   git add thesis-report tracking/AI_USAGE_LOG.md
   git commit -m "docs(report): add reproducible thesis report generator and content"
   ```
4. Điền bổ sung mã commit SHA vừa tạo vào cột Commit của dòng nhật ký tương ứng trong `docs-repo/tracking/AI_USAGE_LOG.md` rồi mở Pull Request vào `develop`.

---

## 8. Ký xác nhận bàn giao

| Thông tin | Người bàn giao | Người nhận kiểm tra |
|---|---|---|
| **Họ và tên** | | |
| **Ngày thực hiện** | ....../....../2026 | ....../....../2026 |
| **Chữ ký** | | |
