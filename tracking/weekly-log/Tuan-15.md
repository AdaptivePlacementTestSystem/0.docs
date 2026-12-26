# Tuần 15 (21/12/2026 – 26/12/2026)

> *Ghi chú căn chỉnh mốc thời gian:* Báo cáo Tuần 15 bao phủ trọn giai đoạn **`21/12/2026 – 26/12/2026`**, nối tiếp liền mạch sau [`Tuan-14.md`](Tuan-14.md) (`14/12/2026 – 20/12/2026`), đã **gộp toàn bộ nội dung kỹ thuật từ `Tuan-16.md` cũ (`24/12 – 26/12/2026`)** vào đây để sổ nhật ký `Tuan-01.md` → `Tuan-15.md` khớp 1–1 với `15` tuần trên cổng `projects-fit.hcmute.edu.vn` và đồng bộ 100% với tệp `Nhom06_HeDT_BaoCaoTuan15.docx`. Các thao tác giai đoạn `17–20/12/2026` (mở rộng Production `587/587` câu, `M1/M2/M5/M7/M11`, Phụ lục A–K, Sơ đồ lớp 3 trang) đã được chốt trong [`Tuan-14.md`](Tuan-14.md).

## Thành viên tham gia & vai trò tuần này
- **Huỳnh Hoài Phương (`23110289`):** Chèn phiếu báo đạo văn Turnitin (`9,0%`), rà soát đối chiếu báo cáo cuối, bỏ mục TC6 và xuất PDF nén (`2,08 MB`); nâng cấp template email SMTP (`FRONTEND_URL`) và vá advisory `es-toolkit`; kiểm tra cổng `projects-fit.hcmute.edu.vn` (`topic=314`) và lập kế hoạch đóng gói 14 mục hồ sơ; triển khai 3 tính năng vận hành & xuất PDF A4 (`backend#40`, `frontend#37`, `0.docs#57`); mở Issue `#59–#68`, vá `#69–#75` & `#80–#85` kèm lỗi `Serializable P2034` (`backend#42, #45, #46`, `frontend#39, #41, #42`); thực thi kiểm thử Đợt 2 Staging (`64` TC: `27` Teacher + `30` Student + `7` Auth), đóng `#59–#75, #78` (`status:verified`); thiết kế bộ `15` slide bảo vệ Canva tối giản v4 (xác nhận phụ trách các dòng `449, 450, 457, 458` trong `AI_USAGE_LOG.md`).
- **Phạm Trần Thiên Đăng (`23110203`):** Phối hợp thực hiện kiểm tra đạo văn Turnitin (`phieu_bao_ket_qua_1003_23110203.pdf`), rà soát đối chiếu báo cáo cuối; mở Issue Admin `#69–#75`, chuẩn hóa bộ Test Case Đợt 2 `student.yaml`/`teacher.yaml` (`STU_001..030`, `TCH_001..027`); vá trọn gói `#59–#68` (`backend#43`, `frontend#40`, `0.docs#77`), sửa Issue `#78` PDF A4 (`backend#44`, `0.docs#79`) và lỗi hồi quy redirect `0.0.0.0:3000` của `#64` (`frontend#43`); thực thi kiểm thử Đợt 2 Staging (`50` TC: `9` Auth + `41` Admin), mở & re-test đóng `#80–#85` (`status:verified`).

## Công việc đã hoàn thành
- [x] **Kiểm tra đạo văn Turnitin, rà soát báo cáo cuối & nén PDF nộp cổng (`22/12/2026`):**
  - Tỷ lệ tương đồng Turnitin đạt **`9,0%`** (`≤ 20%`, mã `#DLC-SUB-1003`, Paper ID `3744058765`), lưu bản gốc tại `testing/evidence/plagiarism/phieu_bao_ket_qua_1003_23110203.pdf` và chèn `Hình I.1` vào `Phụ lục I`.
  - Rà soát đối chiếu toàn diện báo cáo cuối với mã nguồn và dữ liệu gốc; xóa bỏ mục Kết quả nổi bật (`Phụ lục J` / `Mục 9.2` — TC6) vì nhóm không đăng ký theo hướng dẫn Khoa; khắc phục lỗi kỹ thuật/hình thức (`Bảng 1.2`, `Bảng 8.3`, trích dẫn `[2]`, `TÓM TẮT` 285 từ, 7 ảnh bố cục, danh mục viết tắt); xuất bản nén `Nhom06_BaoCao_TLCN.pdf` (`160` trang PDF, **`2,08 MB ≤ 5 MB`**).
- [x] **Mở Public `4/4` repo GitHub, nâng cấp email SMTP & vá bảo mật (`23/12/2026`):**
  - Chuyển toàn bộ **`4/4`** repository (`0.docs`, `backend`, `frontend`, `shared-types`) sang **`PUBLIC`**; quét `gitleaks 8.18.4` đạt **`0` secret thật**.
  - Nâng cấp giao diện HTML/plain-text email cấp mật khẩu tạm & OTP đồng bộ bảng màu hệ thống, thêm cấu hình tùy chọn `FRONTEND_URL` (`backend#36–#39`) và vá advisory `es-toolkit` (`frontend#36`).
  - Kiểm tra hiện trạng 14 mục nộp + 15 báo cáo tuần trên cổng `projects-fit.hcmute.edu.vn` (`topic=314`), soạn `KE_HOACH_NOP_HO_SO_VA_BAO_VE.md` & `TRACKING_SOAN_VA_DANH_GIA_HO_SO.md` (`0.docs#55`), đóng gói sơ bộ các mục `5, 7, 9, 11, 12`.
- [x] **Nâng cấp 3 tính năng vận hành & xuất báo cáo PDF A4 (`25/12/2026` — `backend#40`, `frontend#37`, `0.docs#57`):**
  - **Chuẩn hóa đặt tên file Excel/CSV/PDF toàn hệ thống:** Tạo helper `src/shared/utils/export-filename.util.ts` (đã sửa cảnh báo CodeQL `js/polynomial-redos` bằng vòng lặp `trimDashes` $O(n)$), áp dụng thống nhất cho 8 điểm tải/xuất (phân tách rõ `mau-import-*.xlsx` và `ket-qua-*` / `bao-cao-*` / `phieu-ho-so-*` kèm ngữ cảnh kỳ thi/bộ lọc/MSSV + timestamp UTC+7 `YYYYMMDD-HHmm`, hỗ trợ `filename*=UTF-8''...`); nâng cấp `apiDownload` phía Frontend giải mã đúng `filename*` và fallback đuôi file theo `Content-Type`.
  - **Gửi email tư vấn học thuật trực tiếp trong hệ thống:** Mở rộng `IMailPort` / `SmtpMailAdapter` hỗ trợ `replyTo` và phương thức `sendAcademicAdvice()`; thêm endpoint `POST /api/v1/placement-profiles/:studentCode/advice` (`ADMIN` & `TEACHER`, rate-limit `advice` `10 req/phút` qua `AuthThrottlerGuard`, không đổi schema DB) và modal `AcademicAdviceDialog` điền sẵn gợi ý theo trình độ CEFR, $\theta$, chủ đề hay sai (nhãn `topicTag` tiếng Việt).
  - **Xuất phiếu PDF Hồ sơ năng lực chuẩn A4 phía Backend:** Cài `pdfkit` và nhúng font tiếng Việt mã nguồn mở `Be Vietnam Pro` (SIL OFL) tại `src/assets/fonts/` (copy vào `dist/assets/fonts/` qua `nest-cli.json` để `Dockerfile` đóng gói sẵn); thêm cổng `IProfilePdfGenerator` / `PdfKitProfileGenerator` và endpoint `GET /api/v1/placement-profiles/:studentCode/pdf`, thay thế `window.print()` bằng nút **"Xuất phiếu PDF"** trên `StudentProfileView`.
  - **Đồng bộ OpenAPI & tài liệu:** Cập nhật hợp đồng OpenAPI (`95 → 97` operations, không breaking change), sinh lại `src/lib/api/schema.d.ts`, cập nhật unit/E2E tests và đồng bộ `SRS_TLCN_v3.0.md`, `CAU_TRUC_BACKEND_FRONTEND.md` cùng 2 tài liệu UI.
- [x] **Kiểm thử chấp nhận toàn diện Đợt 2 trên Staging & đóng toàn bộ lỗi (`26/12/2026` — `0.docs#89`, `backend#42–#46`, `frontend#39–#43`):**
  - Lập bộ Test Case Đợt 2 tách biệt (`testing/cases-round2/*.yaml`, `TLCN_TestCases_Round2.xlsx`; giữ nguyên bản Đợt 1 `TLCN_TestCases_Round1_20261213.xlsx`).
  - Thực thi trực tiếp trên Staging (`https://staging.adaptiveplacementtest.id.vn/`) đạt **`114/114 PASS`** (`16` Auth, `41` Admin, `30` Student, `27` Teacher; `50` TC Đăng + `64` TC Phương), lưu **`312` tệp minh chứng** tại `testing/evidence/20261226-round2/`.
  - Phát hiện, khắc phục và xác minh triệt để **`24` defect Đợt 2** (`#59–#75`, `#78`, `#80–#85`), gồm `5` Critical (`#59, #63, #64, #65, #69`), lỗi PDF A4 tràn 6 trang/thiếu glyph/mồ côi header (`#78`, sửa tuyến tính O(n) chống ReDoS), lỗi `Serializable P2034` (`#83`, helper `runSerializableTransaction` + hiển thị email GV) và lỗi hồi quy redirect `0.0.0.0:3000` (`#64`, `relativeRedirect`).
  - Xuất lại `testing/DEFECT_LOG.md`: **`32/32 Verified` (`0` defect mở)** trên GitHub (cùng `3` defect tiền-GitHub `DEF-001..003` đã `Verified`).
- [x] **Triển khai Production thành công & CI/CD xanh 100% (`26/12/2026` — `backend#48`, `frontend#45`):**
  - **`backend@251ef59`:** pipeline run `51961492471` (`840/840` unit + `59/59` E2E), CodeQL **`0`** cảnh báo mở.
  - **`frontend@c7d9d25`:** pipeline run `51961447048` (`425/425` unit + `6/6` Playwright), CodeQL **`0`** cảnh báo mở.
  - **Production `https://adaptiveplacementtest.id.vn`:** `/api/v1/health` và `/api/v1/ready` đều trả **`200 OK`** (`database: up`, `redis: up`).
- [x] **Thiết kế bộ slide bảo vệ Canva tối giản v4 (`26/12/2026`):**
  - Dựng `15` slide mới (`Pages 15–29` trên Canva `DAHen0eO3xc`, bản sao lưu độc lập `DAHewq9u8a0`) kèm `13` biểu đồ số liệu thật tối giản (`11–14 pt`) và Speaker Notes tiếng Việt (~10:50 + Demo Live).

## Đối chiếu với khối lượng cam kết (Bước 3 / `tracking/COMMITMENT_BASELINE.md`)
- % hoàn thành tuần này so với kế hoạch: **100% khối lượng cam kết sản phẩm (`16/16` hạng mục `C1–C5`, `M1–M11` đạt `PASS`)** và hoàn thành toàn diện đợt kiểm thử hồi quy/chấp nhận Đợt 2 (**`114/114 PASS`**, **`32/32` defect `Verified`**).
- Lệch kế hoạch (nếu có) & lý do: Tuần 15 là slot báo cáo tiến độ cuối cùng trên cổng `projects-fit.hcmute.edu.vn`; báo cáo được chốt đến hết ngày `26/12/2026` để phản ánh trọn vẹn kết quả kiểm thử Đợt 2 và triển khai Production trước hạn nộp hồ sơ cuối `31/12/2026`.

## Vướng mắc / rủi ro phát sinh
- **Hạn nộp sớm Mục 14 (`09:54 31/12/2026` — cần GVHD duyệt):** Bản PDF nén đã sẵn sàng (`Nhom06_BaoCao_TLCN.pdf`, `2,08 MB ≤ 5 MB`), cần nộp sớm ngày `27–28/12` và nhắn GVHD xác nhận duyệt.
- **Nhánh `0.docs@develop` (`370f4c6`) chưa merge `main` (`e44536a`):** Còn `12` commit trước nhánh này (`370f4c6..e44536a`), và sẽ là `13` commit chờ merge `develop → main` sau khi PR `docs/sync-submission-evidence-20261226` được squash-merge vào `develop` (gồm QA Đợt 2 `114/114`, `DEFECT_LOG`, log `26/12`); cần hoàn tất trước khi gửi link cổng.
- **Mục 13 (Kết quả nổi bật — TC6):** Nhóm đã bỏ khỏi báo cáo cuối theo hướng dẫn Khoa; cần xác nhận cách đóng mục với GVHD trước `22:36 31/12`.
- **Nợ đồng bộ tài liệu:** `requirements/SRS_TLCN_v3.0.docx` và các sơ đồ liên quan chưa xuất lại cho các nâng cấp ngày `25/12` (`GET /placement-profiles/:studentCode/pdf`, `POST /placement-profiles/:studentCode/advice` và quy ước đặt tên file mẫu/xuất; đã cập nhật đầy đủ trên `SRS_TLCN_v3.0.md`).
- **Môi trường Playwright cục bộ (đã xử lý qua CI):** Trên máy cục bộ trước đó Playwright không chạy được `flows.spec.ts` do thiếu `chromium_headless_shell-1248` (cache có `chromium-1243`); job `e2e` trên GitHub Actions cài đúng phiên bản trình duyệt và kiểm chứng xanh `6/6` Playwright.
- **Cảnh báo moderate `next@16.4.3` (`ISS-009`):** Đóng băng có chủ đích `[KL]` để giữ ổn định bản Production đã kiểm thử `114/114 PASS`; nâng cấp ở nhánh hậu tiểu luận.
- **Ổn định môi trường đến `18/01/2027`:** Cần dọn dữ liệu test tạm `[R2-TEST]` trên Staging (không đụng DB Production) và theo dõi `/api/v1/ready` đến ngày bảo vệ.

## Thay đổi thiết kế (nếu có) & lý do
> Bắt buộc điền nếu có đổi kiến trúc/thuật toán/schema so với SRS — đây là điều kiện Mức 5 của TC2.1.
- **2026-12-22:** Bỏ phần Kết quả nổi bật (`Phụ lục J` / `Mục 9.2` — TC6) khỏi báo cáo cuối theo hướng dẫn Khoa để đảm bảo trung thực.
- **2026-12-23:** Thêm biến môi trường tùy chọn `FRONTEND_URL` (fallback `CORS_ORIGINS[0]`) cho template email SMTP cấp mật khẩu tạm & OTP (`backend#36–#39`), không đổi API/DB.
- **2026-12-25 (`backend#40`, `frontend#37`, `0.docs#57`; `DECISIONS_LOG.md`, `tracking/feature-plans/admin-export-advice-pdf.md`):** Chốt quy ước đặt tên file mẫu/xuất tiếng Việt không dấu kèm ngữ cảnh + timestamp UTC+7 `YYYYMMDD-HHmm`; gửi tư vấn học thuật trực tiếp qua SMTP (`IMailPort`, `POST /placement-profiles/:studentCode/advice`, `Reply-To`, rate-limit `10 req/phút`, không thêm bảng DB); xuất phiếu PDF A4 phía Backend (`pdfkit` + `Be Vietnam Pro` SIL OFL, `GET /placement-profiles/:studentCode/pdf`, thay `window.print()`, OpenAPI `95 → 97` operations).
- **2026-12-26 (`backend#44, #46`, `frontend#43`):** Bổ sung helper `runSerializableTransaction` (retry tối đa 2 lần cho lỗi Prisma `P2034` trên 5 use-case `Serializable`), bộ ánh xạ `topic-label.util.ts` tuyến tính O(n) chống ReDoS cho PDF A4, và `relativeRedirect` trả `Location` tương đối an toàn cho `/api/auth/session-expired`.

## Cập nhật AI Usage Log tuần này?
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` đầy đủ cho các phiên ngày `22/12`, `23/12`, `25/12` và `26/12/2026` (xác nhận tác giả Huỳnh Hoài Phương cho các dòng `449, 450, 457, 458` về QA Đợt 2 Staging & slide Canva).
- Tóm tắt phạm vi AI hỗ trợ tuần này: Chèn Turnitin & rà soát báo cáo cuối (`22/12`), nâng cấp email SMTP & lập kế hoạch cổng (`23/12`), triển khai 3 tính năng vận hành/PDF A4 (`25/12`), audit & vá `24` defect Đợt 2 + thực thi/tổng hợp `114/114 PASS` trên Staging (`26/12`), thiết kế `15` slide Canva v4 kèm `13` biểu đồ số liệu thật (`26/12`). Xem chi tiết prompt và phần nhóm tự sửa lỗi AI tại `PROMPT(2112-26122026).txt` (trong gói nộp Tuần 15 bên ngoài repo).

## Kế hoạch tiếp theo (`27/12/2026 – 18/01/2027`)
- **27–28/12/2026:** Merge `0.docs@develop` (`370f4c6`) → `main` (`e44536a`); nộp báo cáo Tuần 15 (`Nhom06_HeDT_BaoCaoTuan15.docx`, `PROMPT(2112-26122026).txt`, nội dung Markdown dán cổng); nộp sớm **Mục 14** (`Nhom06_BaoCao_TLCN.pdf`, `2,08 MB`) và nhắn GVHD duyệt; xác nhận cách đóng **Mục 13** (TC6).
- **29–30/12/2026:** Hoàn tất nộp toàn bộ các mục còn lại (`Mục 3, 5–12`), rà soát ẩn danh `15/15` báo cáo tuần & `14/14` mục trên cổng trước hạn `22:36 31/12/2026`.
- **01/01–17/01/2027:** Đồng bộ `SRS_TLCN_v3.0.docx` & sơ đồ cho 2 tính năng `25/12`; dọn dữ liệu test tạm `[R2-TEST]` trên Staging; chốt slide Canva, diễn tập demo live & ôn vấn đáp chống đạo văn (`TC5` / Gate `G10`).
- **18/01/2027:** Bảo vệ Tiểu luận chuyên ngành trước hội đồng.

## Xác nhận
- Sinh viên: Phạm Trần Thiên Đăng (`23110203`), Huỳnh Hoài Phương (`23110289`) — Ngày: `26/12/2026`
- GVHD (chữ ký/email/xác nhận cổng): _____________ Ngày: _______
