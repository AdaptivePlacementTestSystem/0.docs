# Kế hoạch triển khai, đóng gói và nộp hồ sơ đề tài TLCN (23/12/2026 – 18/01/2027)

> **Nguồn đối chiếu:**
> - Cổng đề tài FIT-HCMUTE: `https://projects-fit.hcmute.edu.vn/?view=student-mytopic&topic=314` (kiểm tra trực tiếp ngày `23/12/2026`).
> - Rubric chấm điểm: `D:\Rubric_Do_An_Mon_Hoc_CNPM_V2-1.docx` (Ngành Công nghệ Phần mềm — Khoa CNTT).
> - Kho minh chứng thực tế: `D:\TLCN\docs-repo\` và `D:\Nhom06_BaoCao_TLCN.pdf`.
> - File tracking & tự đánh giá đồng hành: `docs-repo/tracking/TRACKING_SOAN_VA_DANH_GIA_HO_SO.md`.

---

## 1. Thông tin đề tài & Mốc thời gian chốt

| Trường | Thông tin thực tế |
|---|---|
| **Tên đề tài** | Xây dựng hệ thống chẩn đoán năng lực ngôn ngữ toàn diện cho sinh viên tích hợp trí tuệ nhân tạo tự thích ứng |
| **Đợt / Thời lượng** | Đợt 13 — Tiểu luận chuyên ngành HK1 năm học 2026–2027 (15 tuần, bắt đầu `09/09/2026`) |
| **Thành viên** | Phạm Trần Thiên Đăng (`23110203`, Trưởng nhóm) · Huỳnh Hoài Phương (`23110289`) |
| **GVHD / GVPB** | GVHD: Mai Anh Thơ · GVPB: Vũ Đình Bảo |
| **Quy định tệp tải lên cổng** | Mỗi mục có ô `Nội dung (Markdown)` + `Tệp đính kèm (tuỳ chọn)` tối đa **5 MB** (`pdf, doc, docx, zip, ppt, pptx, xlsx`) |
| **Các mốc cứng còn lại** | `23/12/2026`: BC tuần 15 *(đang `Quá hạn`, vẫn mở form)* · **`09:54 31/12/2026`**: Mục 14 Báo cáo cuối cùng *(cần GVHD xác nhận)* · `16:48–22:36 31/12/2026`: 10 mục minh chứng còn lại · `18/01/2027`: Báo cáo hội đồng |

---

## 2. Phần A — Các hạng mục ĐÃ XONG & ĐÃ XÁC NHẬN (Không cần làm lại)

| STT | Hạng mục trên cổng | Trạng thái cổng (23/12) | Tiêu chí Rubric | Ghi chú |
|---|---|---|---|---|
| 1 | **Báo cáo tuần 1 → Tuần 14** (`16/09` – `16/12`) | `Đã duyệt` (14/14 tuần) | Bước 3, Gate G2 | Đủ tần suất ≥ 1,0 lần/tuần; đã có xác nhận GVHD |
| 2 | **Mục 1: Mục tiêu của đề tài** *(hạn `16:44 30/12`)* | `Đã nộp` · `GVHD đã xác nhận` *(17/12, đã khóa)* | TC1 | Gồm bối cảnh & 8 mục tiêu cụ thể + tệp đính kèm |
| 3 | **Mục 2: Phạm vi thực hiện của đề tài** *(hạn `16:46 30/12`)* | `Đã nộp` · `GVHD đã xác nhận` *(17/12, đã khóa)* | TC2.1 | Gồm 4 phần phạm vi + 4 bất biến toàn vẹn + phạm vi loại trừ `[KL]` |
| 4 | **Mục 4: Bản cam kết sản phẩm cuối cùng và bộ metric đánh giá** *(hạn `16:49 30/12`)* | `Đã nộp` · `GVHD đã xác nhận` *(17/12, đã khóa)* | Bước 3, Gate G1, TC1, TC2.2 | Gồm `C1–C5` và `M1–M11` đo lường được (`COMMITMENT_BASELINE.md` v2.1) |

---

## 3. Phần B — Thứ tự triển khai & nộp từ bây giờ (`23/12` → `31/12/2026`)

> **Nguyên tắc sắp xếp thứ tự:** (1) Xử lý ngay mục `Quá hạn` trước → (2) Mở Public GitHub trước để mọi mục minh chứng phía sau có URL công khai hoạt động → (3) Đóng gói & nộp sớm các mục **`Cần GVHD xác nhận`** trước `29/12` → (4) Hoàn tất toàn bộ trước tối `30/12`, chừa `31/12` để rà soát lỗi.

### Bước 1 — Khẩn cấp (Ngay trong ngày `23/12/2026`)

#### 1.1. Báo cáo Tuần 15 *(Trạng thái cổng: `Quá hạn 23/12`, vẫn mở form nộp)*
- **Tiêu chí Rubric:** Quy trình Bước 3, Gate `G2`.
- **Nguồn dữ liệu:** `docs-repo/tracking/weekly-log/Tuan-14.md`, `AI_USAGE_LOG.md` (các phiên 20–23/12), `testing/evidence/plagiarism/phieu_bao_ket_qua_1003_23110203.pdf`.
- **Việc cần làm:**
  1. Tạo `docs-repo/tracking/weekly-log/Tuan-15.md` từ `_template.md`, ghi đầy đủ công việc tuần `17/12–23/12` (nộp Mục 1/2/4 & được GVHD xác nhận, kiểm tra Turnitin `9,0%` `#DLC-SUB-1003`, rà soát sửa toàn diện báo cáo cuối cùng ngày 22/12, cập nhật template email SMTP, lập kế hoạch đóng gói 11 mục cổng).
  2. Xuất `Nhom06_HeDT_BaoCaoTuan15.docx` (≤ 5 MB).
  3. **Điền nội dung chính & phần AI hỗ trợ trực tiếp vào 2 ô text trên cổng** (không bỏ trống ô text như góp ý từ mục AI đánh giá tham khảo), đính kèm file `.docx` và bấm nộp.
- **Đầu ra đạt chuẩn (DoD):** Form Tuần 15 hiển thị `Đã nộp` trên cổng; `Tuan-15.md` lưu trong `docs-repo/tracking/weekly-log/`.

#### 1.2. Xác nhận nhanh với GVHD Mai Anh Thơ (`23/12`)
- Thống nhất giữ nguyên tên đề tài chính thức: *"Xây dựng hệ thống chẩn đoán năng lực ngôn ngữ toàn diện cho sinh viên tích hợp trí tuệ nhân tạo tự thích ứng"* (như phiếu đăng ký & cổng).
- Xác nhận xử lý **Mục 13 (Kết quả nổi bật — TC6)**: Nhóm đã thống nhất bỏ phần Kết quả nổi bật trong báo cáo ngày `22/12` theo hướng dẫn Khoa (không có bài báo/giải thưởng/xác nhận doanh nghiệp); hỏi GVHD nên để trống Mục 13 hay nộp 1 dòng ghi chú *"Nhóm không đăng ký tiêu chí Kết quả nổi bật (TC6)"* để GVHD xác nhận.

---

### Bước 2 — Mở quyền GitHub Public làm nền tảng cho mọi link (`24/12/2026`)

#### 2.1. Mục 5 — Link repository (Git) đầy đủ lịch sử commit; cấp quyền cho hội đồng *(Hạn `16:50 31/12`)*
- **Mô tả nguyên văn cổng:** `Mở link github public`
- **Tiêu chí Rubric:** TC2.2, TC2.4, **Gate `G8`** *(không cấp quyền hoặc không build được → trừ 1 mức cả TC2.2 & TC2.4)*.
- **Việc cần làm:**
  1. Commit & merge nhánh `docs/sync-review-comments-prod-perf` (gồm bằng chứng Turnitin, tracking, `Tuan-15.md`) vào `0.docs@main`; kiểm tra nhánh `backend@main` (đang có sửa email SMTP local ngày 23/12 — quyết định merge qua PR hoặc giữ sạch trước khi chốt).
  2. Chạy quét secret `gitleaks` lần cuối trên cả 4 repo (`0.docs`, `backend`, `frontend`, `shared-types`) để đảm bảo **0 secret** trước khi mở public.
  3. Chuyển visibility cả **4 repository** thuộc org `AdaptivePlacementTestSystem` sang **Public** (lưu ý đặc biệt: `shared-types` phải public để `backend` và `frontend` cài được khi hội đồng chạy `npm ci`).
  4. Thử clone sạch từ cửa sổ ẩn danh (không đăng nhập GitHub) và kiểm chứng `npm ci && npm run build`.
- **Đầu ra cần nộp lên cổng:**
  - **Markdown:** Danh sách link public của 4 repo (`0.docs`, `backend`, `frontend`, `shared-types`), tên nhánh mặc định (`main`/`develop`), tóm tắt chỉ số Git (`12/15` tuần có commit = `100%` từ khi khởi tạo repo; `95/96 = 99,0%` PR có review), hướng dẫn build/chạy nhanh.
  - **File đính kèm:** Không bắt buộc (hoặc đính kèm `README_BUILD_GUIDE.pdf` ngắn nếu muốn).

---

### Bước 3 — Nhóm hồ sơ quản lý, AI và tài liệu tham khảo (`24/12 – 25/12/2026`)

#### 3.1. Mục 3 — Bảng phân công công việc theo từng thành viên *(Hạn `16:48 31/12`)*
- **Mô tả nguyên văn cổng:** `Ghi rõ mỗi thành viên làm gì, kèm theo link tài liệu, kết quả thực hiện`
- **Tiêu chí Rubric:** Quy trình Bước 2, **Gate `G9`** *(khối lượng tương xứng 2 SV)*.
- **Nguồn sẵn có:** `docs-repo/tracking/COMMITMENT_BASELINE.md` (§5), `TRACKING.md`, lịch sử PR/commit 4 repo.
- **Đầu ra cần nộp lên cổng:**
  - **Markdown:** Bảng phân công chi tiết cho **Phạm Trần Thiên Đăng (50%)** và **Huỳnh Hoài Phương (50%)**: phân hệ phụ trách, F-ID, KPI cam kết (`C1–C5`, `M1–M11`), vai trò trong kiểm thử/báo cáo/triển khai, kèm **link GitHub trực tiếp** tới tài liệu thiết kế, PR tiêu biểu và báo cáo nghiệm thu tương ứng.
  - **File đính kèm:** `Nhom06_BangPhanCongCongViec.pdf` (≤ 5 MB) tổng hợp bảng phân công + biểu đồ/bảng thống kê đóng góp Git theo thành viên.

#### 3.2. Mục 6 — Nhật ký sử dụng AI (AI Usage Log) *(Hạn `22:32 31/12`)*
- **Mô tả nguyên văn cổng:** `Nhật ký đầy đủ các promt đã sử dụng`
- **Tiêu chí Rubric:** **TC2.3 (5đ)**, **Gate `G3`, `G4`** *(Mức 5: đủ mục + đối chiếu commit SHA; ≥ 5 lỗi AI đã phát hiện kèm phân tích & commit sửa; có quy trình kiểm soát đầu ra AI)*.
- **Nguồn sẵn có:** `docs-repo/tracking/AI_USAGE_LOG.md` (`408+` dòng đã khớp tác giả & SHA + `32` dòng phân tích lỗi/ảo giác AI + quy trình kiểm soát 4 bước).
- **Việc cần làm:**
  1. Hoàn thiện các dòng ngày `20–23/12` đang ghi `*(cần xác nhận thành viên)*` trong `AI_USAGE_LOG.md` để **100% dòng có tên thành viên rõ ràng và khớp commit SHA** (tránh rủi ro Gate G4).
  2. Kiểm tra tuyệt đối không có mật khẩu, API key hay thông tin nhạy cảm trong toàn bộ file.
  3. Xuất bản PDF/ZIP gọn (kiểm tra kích thước **≤ 5 MB**).
- **Đầu ra cần nộp lên cổng:**
  - **Markdown:** Tóm tắt thống kê (tổng số phiên, phân bổ theo thành viên, `32` lỗi AI đã phát hiện & sửa kèm 5 ví dụ tiêu biểu, quy trình kiểm soát 4 bước) + link trực tiếp tới `AI_USAGE_LOG.md` trên GitHub.
  - **File đính kèm:** `Nhom06_AI_Usage_Log.pdf` hoặc `.zip` (≤ 5 MB).

#### 3.3. Mục 12 — Danh mục tài liệu tham khảo có đánh dấu tài liệu ngoại ngữ *(Hạn `22:36 31/12`)*
- **Mô tả nguyên văn cổng:** *(Không có mô tả bổ sung)*
- **Tiêu chí Rubric:** **TC4 (10đ)** *(Mức 5: ≥ 5 tài liệu ngoại ngữ chất lượng, trích dẫn nhất quán; kiểm tra đạo văn ≤ 20%)*.
- **Nguồn sẵn có:** Danh mục `24` TLTK trong báo cáo (`22/24 = 91,7%` gắn `[Ngoại ngữ]`) + `docs-repo/testing/evidence/plagiarism/phieu_bao_ket_qua_1003_23110203.pdf` (Turnitin **`9,0%`**, `#DLC-SUB-1003`, Paper ID `3744058765`).
- **Đầu ra cần nộp lên cổng:**
  - **Markdown:** Bảng/danh sách đầy đủ `24` tài liệu tham khảo có gắn nhãn `[Ngoại ngữ]` rõ ràng, phân loại nguồn (paper khoa học, tiêu chuẩn, tài liệu kỹ thuật chính thức) + thông tin kết quả Turnitin `9,0%`.
  - **File đính kèm:** `Nhom06_TLTK_va_Turnitin.zip` (≤ 5 MB) gồm file danh mục TLTK (`.pdf`) và bản gốc `phieu_bao_ket_qua_1003_23110203.pdf`.

---

### Bước 4 — Nhóm hồ sơ thiết kế, chất lượng mã, kiểm thử, CI/CD & thực nghiệm (`25/12 – 26/12/2026`)

#### 4.1. Mục 7 — Tài liệu đặc tả yêu cầu và thiết kế (SRS/SDD) kèm các sơ đồ *(Hạn `22:33 31/12`)*
- **Tiêu chí Rubric:** **TC2.1 (10đ)** *(Mức 5: 100% UC có AC; ≥ 4 loại sơ đồ khớp 100% mã nguồn; ≥ 5 NFR định lượng; giải thích lựa chọn & nhật ký đổi thiết kế)*.
- **Nguồn sẵn có:** `docs-repo/requirements/SRS_TLCN_v3.0.md/.docx`, `20261016_MoHinhHoaYeuCau.docx` (30 UC), `design/` (6 loại sơ đồ: Use Case, Context/ERD, Class 47 lớp, 15 Sequence `SD_01–SD_15`, Component, Deployment), `tracking/DECISIONS_LOG.md`.
- **Đầu ra cần nộp lên cổng:**
  - **Markdown:** Mục lục tài liệu thiết kế + bảng ánh xạ 6 loại sơ đồ (mức khớp `100%` với `main`) + danh sách ≥ 5 NFR định lượng + link GitHub tới từng file gốc (`.md`, `.puml`, `.drawio`, `.png`).
  - **File đính kèm:** `Nhom06_SRS_SDD_SoDo.zip` (≤ 5 MB) gồm `SRS_TLCN_v3.0.pdf` (hoặc `.md`), bộ ảnh PNG nén gọn của 6 loại sơ đồ chính và `DECISIONS_LOG.md`.

#### 4.2. Mục 8 — Báo cáo phân tích tĩnh mã nguồn, báo cáo quét secret, coding convention *(Hạn `22:34 31/12`)*
- **Tiêu chí Rubric:** **TC2.4 (10đ)** *(Mức 5: 0 lỗi lint; 0 Blocker/Critical; trùng lặp ≤ 3%; 0 secret; có Coding Convention & danh mục nợ kỹ thuật)*.
- **Nguồn sẵn có:** `docs-repo/testing/evidence/static-analysis/` (5 file: `backend_main_49069681150_static_security.txt`, `frontend_main_49535314345_static_security.txt`, `frontend_lint_0warn_20261216.txt`, `codeql_main_summary.json`, `README.md`), `apt-workspace/backend/CODING_CONVENTION.md`, `TECH_DEBT.md` (BE/FE).
- **Đầu ra cần nộp lên cổng:**
  - **Markdown:** Bảng tổng hợp số liệu đối chiếu ngưỡng Mức 5 (`oxlint` 0/0, `eslint` 0/0, `CodeQL` 0 alerts, `gitleaks 8.18.4` 0 leaks, `jscpd` BE `2,85%` / FE `2,44%`) + link GitHub tới `CODING_CONVENTION.md`, `TECH_DEBT.md` và CI run ID.
  - **File đính kèm:** `Nhom06_PhanTichTinh_Secret_Convention.zip` (≤ 5 MB) chứa toàn bộ thư mục `static-analysis/` + `CODING_CONVENTION.md` + `TECH_DEBT.md`.

#### 4.3. Mục 9 — Kế hoạch kiểm thử, bộ test case, mã test tự động, coverage, danh sách defect *(Hạn `22:34 31/12`)*
- **Tiêu chí Rubric:** **TC2.5 (5đ)**, **Gate `G5`** *(Mức 5: ≥ 4 tầng kiểm thử; coverage lõi ≥ 70%; tự động hóa ≥ 70%; 100% pass CI cuối; 0 defect Critical/Blocker)*.
- **Nguồn sẵn có:** `docs-repo/testing/KE_HOACH_KIEM_THU_TLCN.md`, `testing/output/TLCN_TestCases.xlsx` (`101/101 Pass`), `testing/DEFECT_LOG.md` (`11/11 Verified`), `testing/evidence/20261212-final-acceptance/m4_coverage_develop_44bd3d3.txt` (`80,11%` Lines, 7/7 module lõi ≥ 70%), CI run IDs (`771` BE unit + `59` BE E2E + `384` FE unit + `6` Playwright = `1.220` ca tự động / `92,35%`).
- **Đầu ra cần nộp lên cổng:**
  - **Markdown:** Tóm tắt 4 tầng kiểm thử, bảng coverage 7 module lõi, tổng hợp `101/101` UAT & `11/11` defect `Verified`, link GitHub tới mã nguồn test tự động & CI artifact.
  - **File đính kèm:** `Nhom06_HoSoKiemThu_TC25.zip` (≤ 5 MB) gồm `KE_HOACH_KIEM_THU_TLCN.md`, `TLCN_TestCases.xlsx`, `DEFECT_LOG.md`, `m4_coverage_develop_44bd3d3.txt`.

#### 4.4. Mục 10 — Tệp cấu hình pipeline, lịch sử chạy & triển khai, link môi trường *(Hạn `22:35 31/12`)*
- **Tiêu chí Rubric:** **TC2.6 (5đ)**, **Gate `G6`** *(Mức 5: ≥ 6 chặng; build xanh ≥ 90%; ≥ 10 lần deploy; thời gian ≤ 15p; rollback + health check/alert)*.
- **Nguồn sẵn có:** `.github/workflows/{pipeline,rollback,devkit-checks,codeql}.yml` (BE & FE), lịch sử run CI/CD & Rollback (`49612369441`/`49612653000`), ảnh UptimeRobot Production (`73,60h`, `100% Up`) & Staging (`82,75h`, `100% Up`) tại `testing/evidence/20261212-final-acceptance/`.
- **Đầu ra cần nộp lên cổng:**
  - **Markdown:** Link môi trường triển khai (Production & Staging `https://staging.adaptiveplacementtest.id.vn`), mô tả 6 chặng pipeline + cơ chế rollback + giám sát `/health`, `/ready`, UptimeRobot + bảng lịch sử các lần chạy/deploy chính (kèm link GitHub Actions). *(Lưu ý bảo mật: không đưa mật khẩu admin thật lên công khai nếu không cần; dùng tài khoản demo riêng có kiểm soát nếu cấp cho hội đồng).*
  - **File đính kèm:** `Nhom06_CICD_TrienKhai_TC26.zip` (≤ 5 MB) gồm toàn bộ file workflow `.yml` (BE/FE), ảnh chụp UptimeRobot (Prod & Staging) và ảnh chụp lịch sử deploy/rollback xanh.

#### 4.5. Mục 11 — Báo cáo thực nghiệm người dùng *(Hạn `22:35 31/12`)*
- **Tiêu chí Rubric:** **TC2.7 (5đ)**, **Gate `G7`** *(Mức 5: ≥ 10 người dùng thật; task success ≥ 90%; SUS ≥ 80; ≥ 1 vòng cải tiến có đo lại trước–sau)*.
- **Nguồn sẵn có:** `docs-repo/tracking/user-testing/` (`BAO_CAO_THUC_NGHIEM_TC27.md`, `KICH_BAN_THUC_NGHIEM_TC27.md`, 2 file `.xlsx` phản hồi V1 & V2 ẩn danh `SV-01..SV-10`, `tc27_prod_query_20261217.md`, `prod_cat_convergence_20261219.md`).
- **Đầu ra cần nộp lên cổng:**
  - **Markdown:** Tóm tắt thiết kế thực nghiệm, đối tượng `N=10` SV thật đa ngành ghép cặp V1→V2, bảng so sánh trước–sau (`Task success 100%`, dễ dàng `74,0% → 97,5%`, `SUS 83,75 → 85,00`), danh sách 5 cải tiến `I1–I5` (`frontend#29/#30`), đối chiếu `35/35` phiên thật Production (`85,71%` hội tụ `SE_THRESHOLD`) + link GitHub.
  - **File đính kèm:** `Nhom06_ThucNghiemNguoiDung_TC27.zip` (≤ 5 MB) gồm báo cáo, kịch bản, 2 file Excel phản hồi ẩn danh và báo cáo đối chiếu Production.

---

### Bước 5 — Chốt & Nộp SỚM các mục `Cần GVHD xác nhận` (`27/12 – 28/12/2026`)

#### 5.1. Mục 14 — Báo cáo cuối cùng của đề tài ⚠️ *`Cần GVHD xác nhận`* *(Hạn **`09:54 31/12`** — SỚM NHẤT!)*
- **Mô tả nguyên văn cổng:** `Học viên tham khảo quy định, mẫu báo cáo tại link: https://drive.google.com/drive/folders/1kpEHHbUMtBsCvysdxOvRDzscA4ynjBaH?usp=sharing Học viên nộp file pdf báo cáo lên hệ thống. Học viên có thể dùng word/ latex để viết báo cáo.`
- **Tiêu chí Rubric:** **TC4 (10đ)** *(Mức 5: mạch lập luận chặt; ≥ 5 TLTK ngoại ngữ; trùng lặp ≤ 20%; 0 lỗi chính tả/định dạng; 100% hình/bảng đánh số & dẫn chiếu)*.
- **Hiện trạng thực tế (`23/12`):**
  - Bản PDF mới nhất `D:\Nhom06_BaoCao_TLCN.pdf` (xuất ngày `22/12`, `158` trang, đã có Turnitin `9,0%` ở Phụ lục I và đã bỏ Phụ lục J Kết quả nổi bật) đang có dung lượng **`7,49 MB` — VƯỢT GIỚI HẠN `5 MB` CỦA CỔNG!**
- **Việc cần làm bắt buộc trước khi nộp:**
  1. Kiểm tra lại bìa báo cáo: tên GVPB đã có trên cổng là **Vũ Đình Bảo** (quyết định có điền tên GVPB lên bìa/Mẫu 5A hay giữ trống theo mẫu Khoa).
  2. Kiểm tra bản scan chữ ký Phụ lục A (nếu cần ghép vào bản nộp chính thức) và đối chiếu lần cuối với mẫu quy định tại link Drive Khoa.
  3. **Nén file PDF từ `7,49 MB` xuống `≤ 4,8 MB`** (giữ độ sắc nét chữ 100% và ảnh biểu đồ đọc rõ ≥ 120–150 DPI), đặt tên file đúng quy định Khoa (kiểm tra quy ước đặt tên trong thư mục Drive).
  4. Lưu bản PDF đã nén + bản gốc chất lượng cao, nộp lên Mục 14 chậm nhất **28/12/2026** và nhắn GVHD Mai Anh Thơ xác nhận trên cổng trước hạn `09:54 31/12`.
- **Đầu ra cần nộp lên cổng:**
  - **Markdown:** Thông tin báo cáo (tên đề tài, phiên bản chốt, số trang, tỷ lệ Turnitin `9,0%` `#DLC-SUB-1003`, link tải bản PDF gốc chất lượng cao trên GitHub/Drive nếu hội đồng cần phóng to sơ đồ).
  - **File đính kèm (bắt buộc `.pdf`, ≤ 5 MB):** Bản báo cáo cuối cùng dạng `.pdf`.

#### 5.2. Mục 13 — Minh chứng kết quả nổi bật ⚠️ *`Cần GVHD xác nhận`* *(Hạn `22:36 31/12`)*
- **Tiêu chí Rubric:** **TC6 (5đ cộng thêm, không bắt buộc)**.
- **Hành động:** Thực hiện theo kết quả trao đổi với GVHD ở Bước 1.2 (bỏ trống hoặc nộp ghi chú xác nhận không đăng ký TC6 nếu hệ thống yêu cầu đóng mục).

---

### Bước 6 — Rà soát chéo toàn bộ cổng (`29/12 – 30/12/2026`, dự phòng `31/12`)
1. Xác nhận **14/14 mục** (trừ Mục 13 nếu bỏ trống theo hướng dẫn GVHD) và **15/15 Báo cáo tuần** đều ở trạng thái `Đã nộp` / `Đã duyệt`.
2. Xác nhận 4 mục yêu cầu duyệt (`Mục 1`, `Mục 2`, `Mục 4`, `Mục 14`) đều hiển thị **`GVHD đã xác nhận`**.
3. Dùng trình duyệt ẩn danh bấm thử toàn bộ link GitHub Public + link Production/Staging + tải lại thử từng file đính kèm trên cổng để chắc chắn không hỏng file.

---

## 4. Phần C — Kế hoạch chuẩn bị Bảo vệ Hội đồng (`01/01/2027 – 18/01/2027`)

| Hạng mục | Tiêu chí Rubric | Mốc hoàn thành | Đầu ra cụ thể để đạt Mức 5 |
|---|---|---|---|
| **Slide thuyết trình** | **TC3 (10đ)** | `08/01/2027` | Slide ít chữ, trực quan; bắt buộc có ảnh minh chứng **CI/CD pipeline**, **Coverage `80,11%`**, **Thực nghiệm người dùng SUS `83,75 → 85,00`** và **Turnitin `9,0%`**. |
| **Kịch bản & Diễn tập Demo trực tiếp** | **TC2.2, TC3** | `12/01/2027` | Kịch bản demo luồng đầu–cuối trên môi trường thật (Production/Staging) **0 lỗi chặn**: Admin sinh/giao lô AI → GV A/B duyệt → Admin import → SV thi CAT & xem Language Profile. Bấm giờ sai lệch **≤ 5%** quy định; chuẩn bị sẵn phương án mạng dự phòng (4G). |
| **Ôn tập Vấn đáp & Chống đạo văn** | **TC5 (15đ), Mục 6 (Gate G10)** | `15/01/2027` | Cả 2 thành viên tập trả lời trong **≤ 3 phút/câu** cho ≥ 15 câu hỏi ngẫu nhiên về: mã nguồn lõi (Rasch 1PL EAP 41 điểm, stopping `SE < 0.45`/Outlier, khóa `next-item`, phục hồi Redis, RBAC/IDOR, C1/C2/C3, luồng 2 vòng A/B), lý do chọn kiến trúc/đánh đổi, **≥ 5 lỗi/ảo giác AI** đã tự phát hiện & commit sửa, và nhận diện hạn chế + hướng phát triển `[KL]`. |
| **Kiểm tra hệ thống trước ngày bảo vệ** | **TC2.2, TC2.6, Gate G6/G8** | `17/01/2027` | Kiểm tra Production & Staging `/health`, `/ready` = `200`, UptimeRobot xanh, tài khoản demo sạch, 4 repo GitHub vẫn Public và CI `main` xanh. |
