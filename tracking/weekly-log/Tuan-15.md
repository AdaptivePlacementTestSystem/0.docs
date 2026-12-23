# Tuần 15 (17/12/2026 – 23/12/2026)

> *Ghi chú mốc thời gian:* Báo cáo tuần 14 trên cổng FIT-HCMUTE chốt đến `16/12/2026`; báo cáo tuần 15 tổng hợp toàn bộ hoạt động hoàn thiện sản phẩm, kiểm tra đạo văn, nộp cổng và lập kế hoạch đóng gói hồ sơ giai đoạn `17/12/2026 – 23/12/2026` (các thao tác chi tiết ngày `17–19/12` về số liệu Production và Phụ lục Google Docs đã được ghi nhận song song trong `Tuan-14.md`).

## Thành viên tham gia & vai trò tuần này
- **Huỳnh Hoài Phương (`23110289`):** Nộp Mục 1, Mục 2, Mục 4 lên cổng FIT-HCMUTE; bổ sung 10 câu sạch `PRE_A1`/`C1_PLUS` lên Production DB (`587/587`), mở rộng Kỳ thi thử lần 3 đạt `35/35` phiên (`85,71%` `SE_THRESHOLD`), đo trực tiếp `M1`/`M2`/`M5`/`M11` trên Production (`docs/sync-review-comments-prod-perf`, `8a2d85c`); chuẩn hóa hình thức Word báo cáo, rà soát cổng topic 314 và lập kế hoạch đóng gói 11 mục hồ sơ (`KE_HOACH_NOP_HO_SO_VA_BAO_VE.md`, `TRACKING_SOAN_VA_DANH_GIA_HO_SO.md`).
- **Phạm Trần Thiên Đăng (`23110203`):** Phối hợp nộp & xác nhận Mục 1, Mục 2, Mục 4; thực hiện kiểm tra đạo văn Turnitin qua Trung tâm Học liệu và Dạy học số HCM-UTE (`#DLC-SUB-1003`, Paper ID `3744058765`, `9,0%`); phối hợp rà soát đối chiếu toàn diện báo cáo cuối cùng ngày `22/12`, tinh gọn loại bỏ phần TC6 (Kết quả nổi bật) theo hướng dẫn Khoa, và cập nhật template email SMTP / vá bảo mật lockfile trên nhánh `feat/improve-email-templates` (`backend`, cần xác nhận thành viên thao tác cụ thể trong `AI_USAGE_LOG.md`).

## Công việc đã hoàn thành
- [x] **Nộp và được GVHD xác nhận Mục 1, Mục 2, Mục 4 trên cổng FIT-HCMUTE (`17/12/2026`):**
  - Hoàn tất nộp 3 hạng mục nền tảng trên cổng `projects-fit.hcmute.edu.vn` (`topic=314`): **Mục 1** (Mục tiêu đề tài), **Mục 2** (Phạm vi thực hiện), **Mục 4** (Bản cam kết sản phẩm cuối cùng & bộ metric `C1–C5`, `M1–M11` v2.1).
  - Cả 3 mục đã hiển thị trạng thái **`Đã nộp · GVHD đã xác nhận`** (đã khóa trên cổng), chính thức khóa **Gate `G1`**.
- [x] **Hoàn tất nghiệm thu Production (`M1`, `M2`, `M5`, `M7`, `M11`) và chuẩn hóa báo cáo Word (`18/12 – 20/12/2026`):**
  - Bổ sung 10 câu sạch `PRE_A1`/`C1_PLUS` lên Production DB (nâng lên `587/587` câu `FINAL_APPROVED`, `0` `OBS-03`); mở rộng Kỳ thi thử lần 3 đạt `35/35` phiên `COMPLETED` (`30/35 = 85,71%` dừng `SE_THRESHOLD`, vượt ngưỡng `M7 ≥ 85%`).
  - Ghi nhận UptimeRobot Production đạt `73,60 giờ` (`100% Up`, `0` sự cố, song song Staging `82,75 giờ`) và hoàn tất đo trực tiếp `M1`, `M2`, `M11` trên Production (commit `docs-repo@8a2d85c`).
  - Chuẩn hóa hình thức tệp báo cáo Word theo Mẫu 5, xử lý 27 bình luận nhận xét, chèn 7 siêu liên kết GitHub bấm được dưới các ảnh sơ đồ `Hình E.1–E.7`.
- [x] **Kiểm tra đạo văn Turnitin & bổ sung Minh chứng `#11` (`22/12/2026`):**
  - Thực hiện kiểm tra đạo văn toàn văn tệp `Nhom06_BaoCao_TLCN.pdf` qua Trung tâm Học liệu và Dạy học số HCM-UTE: mã `#DLC-SUB-1003`, Paper ID `3744058765`, tỷ lệ tương đồng **`9,0%`** (đạt Mức 5 TC4 `≤ 20%`).
  - Lưu bản gốc tại `docs-repo/testing/evidence/plagiarism/phieu_bao_ket_qua_1003_23110203.pdf`, chèn ảnh phiếu kết quả vào `Phụ lục I` (`Hình I.1`), cập nhật `TRACKING.md`, `evidence-checklist.md` (`11/11` minh chứng bắt buộc) và `BAO_CAO_NGHIEM_THU_CAM_KET.md`.
- [x] **Rà soát đối chiếu toàn diện báo cáo cuối cùng & bỏ mục TC6 không đăng ký (`22/12/2026`):**
  - Đối chiếu chéo báo cáo với mã nguồn `main`, dữ liệu khảo sát `N=36`, `AI_USAGE_LOG.md`, `TECH_DEBT.md`; xóa hẳn `Phụ lục J` (Kết quả nổi bật — TC6) và `Mục 9.2` theo hướng dẫn Khoa, đánh số lại `Phụ lục K → J` và `Mục 9.3–9.4 → 9.2–9.3`.
  - Khắc phục các lỗi kỹ thuật và hình thức (`Bảng 1.2`, `Bảng 8.3`, trích dẫn `[2]`, `TÓM TẮT` 285 từ, 7 ảnh bố cục, danh mục chữ viết tắt); xuất bản `D:\Nhom06_BaoCao_TLCN.pdf` (`158` trang, `39` hình, `51` bảng, `0` lỗi tham chiếu, `0` trang trắng).
- [x] **Cập nhật template email SMTP & vá bảo mật lockfile Backend (`23/12/2026`):**
  - Trên `apt-workspace/backend` nhánh `feat/improve-email-templates`: thiết kế lại giao diện HTML/plain-text email cấp mật khẩu tạm và OTP đồng bộ bảng màu hệ thống (`53261f2`), thêm cấu hình `FRONTEND_URL`, bổ sung 3 unit test (`8/8` pass) và vá advisory `es-toolkit` trong lockfile (`001c0c2`).
- [x] **Kiểm tra hiện trạng cổng FIT-HCMUTE & lập kế hoạch đóng gói 11 mục hồ sơ (`23/12/2026`):**
  - Kiểm tra trực tiếp 14 mục nộp + 15 báo cáo tuần trên cổng (`topic=314`), đối chiếu `Rubric_Do_An_Mon_Hoc_CNPM_V2-1.docx`.
  - Soạn `docs-repo/tracking/KE_HOACH_NOP_HO_SO_VA_BAO_VE.md` và `docs-repo/tracking/TRACKING_SOAN_VA_DANH_GIA_HO_SO.md`; phát hiện tệp `D:\Nhom06_BaoCao_TLCN.pdf` (`7,49 MB`) vượt giới hạn `5 MB` của cổng để xử lý nén trước hạn `09:54 31/12/2026`.

## Đối chiếu với khối lượng cam kết (Bước 3 / `tracking/COMMITMENT_BASELINE.md`)
- % hoàn thành tuần này so với kế hoạch: **100% khối lượng cam kết sản phẩm (`16/16` hạng mục `C1–C5`, `M1–M11` đạt `PASS`)**; công việc tuần 15 là giai đoạn hoàn thiện kiểm tra đạo văn, rà soát báo cáo cuối và đóng gói hồ sơ nộp cổng (chưa có chỉ tiêu % riêng cho tuần đóng gói).
- Lệch kế hoạch (nếu có) & lý do:
  - Báo cáo Tuần 15 bị trễ sang ngày `23/12/2026` (trạng thái `Quá hạn` trên cổng nhưng vẫn mở form) do nhóm tập trung xử lý rà soát báo cáo 158 trang và kiểm tra Turnitin ngày `22/12`; đã hoàn thiện nộp bổ sung ngay trong ngày `23/12` để giữ trọn `15/15` tuần (Gate `G2`).

## Vướng mắc / rủi ro phát sinh
- **Dung lượng tệp PDF báo cáo vượt giới hạn cổng (`7,49 MB > 5 MB`):** Mục 14 có hạn nộp **sớm nhất (`09:54 31/12/2026`)** và yêu cầu GVHD xác nhận; cần nén bản nộp xuống `≤ 4,8 MB` nhưng vẫn giữ sơ đồ rõ nét (`≥ 120–150 DPI`) và nộp sớm trước `29/12`.
- **Gate `G8` (Mở quyền Public 4 repo GitHub):** Cả 4 repo (`0.docs`, `backend`, `frontend`, `shared-types`) chưa chuyển sang Public; cần hoàn tất merge nhánh tài liệu `docs/sync-review-comments-prod-perf`, quét `gitleaks` lần cuối đạt `0` secret và kiểm chứng clone/build sạch trước khi nộp Mục 5.
- **Gate `G4` (Xác nhận thành viên trong 3–5 dòng cuối `AI_USAGE_LOG.md`):** Các dòng ngày `20–23/12` còn ghi chú `*(cần xác nhận thành viên)*`, cần hai thành viên xác nhận tên người thao tác thực tế trước khi xuất Mục 6.
- **Mục 13 (Minh chứng kết quả nổi bật — TC6):** Nhóm không đăng ký TC6 theo hướng dẫn Khoa; cần xác nhận với GVHD Mai Anh Thơ cách đóng mục (để trống hay nộp ghi chú không đăng ký).

## Thay đổi thiết kế (nếu có) & lý do
> Bắt buộc điền nếu có đổi kiến trúc/thuật toán/schema so với SRS — đây là điều kiện Mức 5 của TC2.1.
- Không có thay đổi kiến trúc, thuật toán hay schema CSDL so với SRS v3.0 trong tuần này.
- Thay đổi nhỏ ở tầng gửi mail (nhánh `feat/improve-email-templates`, chưa merge `main`): bổ sung biến môi trường tùy chọn `FRONTEND_URL` (fallback về `CORS_ORIGINS[0]`) để nhúng liên kết đăng nhập đúng môi trường vào mẫu email cấp mật khẩu tạm và OTP; không ảnh hưởng hợp đồng API hay CSDL.
- Tinh gọn phạm vi báo cáo (`22/12`): bỏ phần Kết quả nổi bật (`Phụ lục J` / `Mục 9.2`) vì nhóm không có bài báo/giải thưởng/xác nhận doanh nghiệp, đảm bảo trung thực theo Rubric V2-1.

## Cập nhật AI Usage Log tuần này?
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` cho các phiên ngày `20/12`, `22/12` (2 phiên) và `23/12` (3 phiên); cần hai thành viên xác nhận lại cột tên thành viên ở các dòng `20–23/12` trước khi đóng gói Mục 6.
- Tóm tắt phạm vi AI hỗ trợ tuần này:
  - Chuẩn hóa hình thức Word theo Mẫu 5, xử lý 27 bình luận nhận xét, chèn 7 link GitHub cho `Hình E.1–E.7` (`20/12`).
  - Kết xuất phiếu báo Turnitin (`9,0%`), cập nhật `Phụ lục I`, rà soát đối chiếu toàn diện báo cáo 158 trang, xóa phần TC6 và đồng bộ 4 file tracking (`22/12`).
  - Thiết kế lại HTML/plain-text email SMTP + 3 unit test trên nhánh `feat/improve-email-templates` (`23/12`).
  - Kiểm tra chỉ đọc cổng FIT-HCMUTE (`topic=314`), đối chiếu Rubric V2-1, soạn kế hoạch & bảng tracking đóng gói 11 mục hồ sơ, và soạn thảo báo cáo Tuần 15 (`23/12`).

## Kế hoạch tuần tiếp theo (24/12 – 31/12/2026 & chuẩn bị bảo vệ 18/01/2027)
- **24/12:** Quét `gitleaks` 4 repo, thống nhất nhánh merge, mở Public 4 repo GitHub (`0.docs`, `backend`, `frontend`, `shared-types`), kiểm chứng build sạch và nộp **Mục 5** (khóa Gate `G8`).
- **24–25/12:** Xác nhận tên thành viên các dòng `20–23/12` trong `AI_USAGE_LOG.md`; đóng gói và nộp **Mục 3** (Phân công công việc), **Mục 6** (AI Usage Log), **Mục 12** (24 TLTK + Turnitin `9,0%`).
- **25–26/12:** Đóng gói và nộp **Mục 7** (SRS/SDD & 6 sơ đồ), **Mục 8** (Phân tích tĩnh/secret/convention), **Mục 9** (Kiểm thử/coverage/defect), **Mục 10** (CI/CD/UptimeRobot/deploy), **Mục 11** (Thực nghiệm người dùng `TC2.7`).
- **27–28/12 (Ưu tiên cao):** Chốt trang bìa (GVPB Vũ Đình Bảo), nén PDF báo cáo `7,49 MB → ≤ 4,8 MB`, nộp sớm **Mục 14** trước hạn `09:54 31/12` và nhắn GVHD xác nhận; xử lý **Mục 13** theo hướng dẫn GVHD.
- **29–30/12:** Rà soát chéo toàn bộ cổng bằng trình duyệt ẩn danh (`15/15` báo cáo tuần, `14/14` mục, link Public & file đính kèm `≤ 5 MB`).
- **01/01 – 18/01/2027:** Làm slide thuyết trình (`TC3`), diễn tập demo trực tiếp trên Production/Staging, ôn vấn đáp chống đạo văn (`TC5` / Gate `G10`) cho buổi bảo vệ `18/01/2027`.

## Xác nhận
- Sinh viên: Phạm Trần Thiên Đăng (`23110203`), Huỳnh Hoài Phương (`23110289`) — Ngày: `23/12/2026`
- GVHD (chữ ký/email/xác nhận cổng): _____________ Ngày: _______
