# Tuần 16 (24/12/2026 – 30/12/2026)

## Thành viên tham gia & vai trò tuần này
- **Huỳnh Hoài Phương (`23110289`):** Rà soát role Admin, chuẩn hóa quy ước đặt tên file Excel/CSV/PDF toàn hệ thống, xây dựng gửi email tư vấn học thuật trực tiếp trong hệ thống và xuất phiếu PDF Hồ sơ năng lực chuẩn A4; kiểm tra CI/CD, khắc phục cảnh báo `CodeQL` (`js/polynomial-redos`), đồng bộ OpenAPI/tài liệu và mở 3 Pull Request (`backend#40`, `frontend#37`, `0.docs`).
- **Phạm Trần Thiên Đăng (`23110203`):** Review chéo các PR mở trong tuần (chờ xác nhận).

## Công việc đã hoàn thành
- [x] **Chuẩn hóa đặt tên file Excel / CSV / PDF toàn hệ thống (`25/12/2026`):**
  - Tạo helper `src/shared/utils/export-filename.util.ts` (đã sửa cảnh báo CodeQL `js/polynomial-redos` bằng vòng lặp `trimDashes` $O(n)$), áp dụng thống nhất cho 8 điểm tải/xuất (phân tách rõ `mau-import-*.xlsx` và `ket-qua-*` / `bao-cao-*` / `phieu-ho-so-*` kèm ngữ cảnh kỳ thi/bộ lọc/MSSV + timestamp UTC+7 `YYYYMMDD-HHmm`, hỗ trợ `filename*=UTF-8''...`).
  - Nâng cấp `apiDownload` ở Frontend để giải mã đúng `filename*` và fallback đuôi file theo `Content-Type`.
- [x] **Gửi email tư vấn học thuật trực tiếp trong hệ thống (`25/12/2026`):**
  - Mở rộng `IMailPort` / `SmtpMailAdapter` hỗ trợ `replyTo` và phương thức `sendAcademicAdvice()`.
  - Thêm endpoint `POST /api/v1/placement-profiles/:studentCode/advice` (`ADMIN` & `TEACHER`, `@Throttle(10/phút)`, không đổi schema DB) và modal `AcademicAdviceDialog` điền sẵn gợi ý theo trình độ CEFR, $\theta$, chủ đề hay sai.
- [x] **Xuất phiếu PDF Hồ sơ năng lực chuẩn A4 (`25/12/2026`):**
  - Cài `pdfkit` và nhúng font tiếng Việt mã nguồn mở `Be Vietnam Pro` (SIL OFL) tại `src/assets/fonts/` (copy vào `dist/assets/fonts/` qua `nest-cli.json` để `Dockerfile` đóng gói sẵn).
  - Thêm cổng `IProfilePdfGenerator` / `PdfKitProfileGenerator` và endpoint `GET /api/v1/placement-profiles/:studentCode/pdf`, thay thế `window.print()` bằng nút **"Xuất phiếu PDF"** trên `StudentProfileView`.
- [x] **Kiểm tra CI/CD, đồng bộ OpenAPI/tài liệu & tạo Pull Request (`25/12/2026`):**
  - Cập nhật hợp đồng OpenAPI (`95` → `97` thao tác, không breaking change), sinh lại `src/lib/api/schema.d.ts`, cập nhật unit/E2E tests và đồng bộ `SRS_TLCN_v3.0.md`, `CAU_TRUC_BACKEND_FRONTEND.md`, 2 tài liệu UI.
  - Mở PR: `backend#40` (`feat/admin-export-advice-pdf` → `develop`), `frontend#37` (`feat/admin-export-advice-pdf` → `develop`), và PR đồng bộ tài liệu ở `0.docs` (`docs/admin-export-advice-pdf` → `develop`).
- [x] **Kiểm thử toàn diện Đợt 2 trên Staging & đồng bộ Defect Log (`26/12/2026`):**
  - Hoàn tất chạy kiểm thử thao tác người dùng Đợt 2 (`testing/cases-round2/*.yaml`) trên Staging (`https://staging.adaptiveplacementtest.id.vn/`) đạt **`114/114` PASS** (`16/16` Auth, `41/41` Admin, `30/30` Student, `27/27` Teacher), lưu đầy đủ minh chứng tại `testing/evidence/20261226-round2/` và xuất `testing/output/TLCN_TestCases_Round2.xlsx` (`0` lỗi).
  - Mở, sửa và re-test Pass Issue `#78` (`TCH-026` PDF A4); xác minh và đóng toàn bộ 17 Issue đã Pass (`#59–#63`, `#65–#75`, `#78`) với nhãn `status:verified`; xuất lại `testing/DEFECT_LOG.md` (còn duy nhất `#64` `status:fixed` chờ merge/deploy `frontend#43` lên Staging để re-test đóng nốt).

## Đối chiếu với khối lượng cam kết (Bước 3 / `tracking/COMMITMENT_BASELINE.md`)
- % hoàn thành tuần này so với kế hoạch: Hoàn tất 100% 3 hạng mục cải tiến role Admin theo yêu cầu ngày `25/12/2026` (ngoài phạm vi cam kết gốc đã đạt `16/16` `PASS` ở Tuần 15).
- Lệch kế hoạch (nếu có) & lý do: Không có.

## Vướng mắc / rủi ro phát sinh
- Trên máy cục bộ, Playwright không chạy được `flows.spec.ts` do thiếu `chromium_headless_shell-1248` (cache có `chromium-1243`); job `e2e` trên GitHub Actions cài đúng phiên bản trình duyệt để kiểm chứng.
- Next.js `16.4.3` có cảnh báo bảo mật khuyến nghị nâng cấp khi chạy `next build`/`next dev`; cần cân nhắc mở PR nâng cấp riêng.
- `frontend` PR `#36` (`fix/security-es-toolkit-and-docs`) vẫn đang mở trên `develop`; nếu job `security` báo advisory `es-toolkit@1.53.0`, cần merge PR `#36` trước rồi cập nhật nhánh PR `#37`.

## Thay đổi thiết kế (nếu có) & lý do
> Bắt buộc điền nếu có đổi kiến trúc/thuật toán/schema so với SRS — đây là điều kiện Mức 5 của TC2.1.
- **2026-12-25 (`DECISIONS_LOG.md`, `tracking/feature-plans/admin-export-advice-pdf.md`):**
  - Chốt quy ước đặt tên file mẫu/xuất tiếng Việt không dấu phân biệt rõ ngữ cảnh + timestamp UTC+7 `YYYYMMDD-HHmm`.
  - Chốt gửi tư vấn học thuật trực tiếp qua SMTP (`IMailPort`) kèm `Reply-To` cho cả `ADMIN` và `TEACHER`, không thêm bảng DB mới.
  - Chốt xuất phiếu hồ sơ năng lực PDF chuẩn A4 phía Backend (`pdfkit` + font `Be Vietnam Pro` SIL OFL) thay cho `window.print()`.

## Nợ đồng bộ tài liệu
- `requirements/SRS_TLCN_v3.0.docx`: chưa xuất lại bản Word đồng bộ với `SRS_TLCN_v3.0.md` (cập nhật 2 endpoint `GET /placement-profiles/:studentCode/pdf`, `POST /placement-profiles/:studentCode/advice` và quy ước đặt tên file mẫu/xuất); sẽ đồng bộ sau khi các PR code được duyệt.

## Cập nhật AI Usage Log tuần này?
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` cho mọi phần có AI hỗ trợ tuần này
- Tóm tắt phạm vi AI hỗ trợ tuần này: Triển khai 3 hạng mục cải tiến role Admin (BE/FE), đồng bộ OpenAPI, sửa cảnh báo CodeQL `js/polynomial-redos`, cập nhật unit/E2E tests và đồng bộ tài liệu trong `docs-repo`.

## Kế hoạch tuần tiếp theo
- Review chéo và merge theo thứ tự: `backend#40` → (`frontend#36` nếu cần) → `frontend#37` → PR `0.docs`.
- Kiểm thử thủ công file PDF xuất ra và gửi thử 1 email tư vấn học thuật qua SMTP thật trên Staging/Production.
- Đồng bộ `SRS_TLCN_v3.0.docx` và hoàn tất các đầu việc đóng gói hồ sơ nộp cổng FIT-HCMUTE trước hạn `31/12/2026`.

## Xác nhận
- Sinh viên: _____________ Ngày: _______
- GVHD (chữ ký/email xác nhận): _____________ Ngày: _______
