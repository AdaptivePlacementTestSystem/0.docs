# Tuần 10 (16/11 – 22/11/2026)

## Thành viên tham gia & vai trò tuần này
- **Đăng:** Kiểm thử thực tế trên localhost, khắc phục triệt để lỗi tích hợp và nghiệm thu/merge luồng thi CAT Student (`PR #5` trên BE/FE, `PR #8` trên `0.docs`); chuẩn hóa tài liệu hướng dẫn quản lý bug bằng Jira Cloud (`HUONG_DAN_QUAN_LY_BUG_JIRA.md`); hiện thực toàn diện nhóm tính năng "Kết quả & Báo cáo" cho Giảng viên (`UCGV07`, `UCGV08`, `UCGV09` trên nhánh `feat/teacher-results-reports`, BE `ecdb3b7`, FE `cbf3cf5`); xử lý sự cố hạ tầng `ioredis` fail-open; ban hành đánh giá phản biện kỹ thuật `BE-X2` OpenAPI vs Monorepo (`19/11`) và rà soát đối chiếu Class Diagram v3.0 với Đặc tả Use Case (`21/11`, `1abc896`).
- **Phương:** Hoàn thiện tích hợp phân hệ Auth & Admin (`550c5f9`, `5854620` trên BE; `1a3e3a1`, `d917d57` trên FE); xây dựng chức năng tạo và quản lý kỳ thi của Admin (`UCADM15`, `UCADM16`, `UCADM17` — BE `5bac705`, FE `db688d3`); đồng bộ tài liệu thiết kế Admin (`SD_01`, `SD_06`, `SD_13–SD_15`, SRS/UC/UI: `574f6d5`, `d19c304`, `e320114`).

## Công việc đã hoàn thành
- [x] **Kiểm thử, nghiệm thu & đóng băng luồng thi CAT Student (`UCSV02–UCSV07`, Đăng):**
  - Chạy kiểm thử tích hợp thực tế trên localhost với tài khoản sinh viên thật, khắc phục dứt điểm các lỗi phát hiện (`7792dd1`, `1f613cc`, `d679e78` trên BE; `7951aa8`, `83a1c09` trên FE): sửa nghịch lý thông báo sai khi nhập mật khẩu yếu ở màn đổi mật khẩu lần đầu (phân biệt `INVALID_CREDENTIALS` vs `VALIDATION_FAILED`), bác bỏ hàm `normalize` vá tạm ở FE để chuẩn hóa lại trực tiếp từ seed database & DTO backend khớp `0.docs`, khắc phục lỗi `NaN`/`undefined` trên `ResultCard`, hoàn thiện stopping reason và cơ chế K5 lazy cleanup.
  - Format code chuẩn LF/Prettier và merge vào `develop` (`9b41f7b` trên `backend/`, `5234146` trên `frontend/`, `eac358e` / PR `#8` trên `0.docs/`).
- [x] **Phát triển cụm tính năng "Kết quả & Báo cáo" cho Giảng viên (`UCGV07`, `UCGV08`, `UCGV09`, Đăng):**
  - Backend (`feat/teacher-results-reports`, `ecdb3b7`): Xây dựng các use case `GenerateClassReport`, `GetClassErrorPatterns` (ma trận lỗi theo lớp), `ExportCsv` (UTF-8 BOM, vô hiệu hóa ký tự công thức chống CSV Injection), `GetTeacherStudentProfile`; kiểm chứng RBAC ngăn chặn học viên xem chéo kết quả.
  - Frontend (`feat/teacher-results-reports`, `cbf3cf5`): Hoàn thiện 3 màn hình `S12` (Báo cáo lớp & phân phối CEFR), `S13` (Tra cứu học viên), `S14` (Hồ sơ năng lực, radar chart, lịch sử thi và modal xem lại bài làm); áp dụng defensive programming cho `ResultCard`; sửa lỗi điều hướng nhầm URL và độ tương phản CSS trên Stitch UI.
  - Bộ kiểm thử tự động trong báo cáo tình trạng dự án Tuần 10 đạt **BE 281 tests PASS**, **FE 243 tests PASS**.
- [x] **Xử lý sự cố kỹ thuật hạ tầng Redis Fail-open (Đăng):** Cấu hình `ioredis` (`enableOfflineQueue: false`, `retryStrategy: () => null`) để ngăn tình trạng treo/sập Node.js Event Loop khi Redis offline, bảo đảm phiên thi và API phục hồi an toàn từ PostgreSQL.
- [x] **Quản lý kỳ thi Admin (`UCADM15`, `UCADM16`, `UCADM17`, Phương) & đồng bộ tài liệu Admin:** Xây dựng chức năng tạo kỳ thi mới, cấu hình đợt thi, import danh sách thí sinh dự thi vào lưới tạm và theo dõi tiến độ thi của thí sinh theo SRS v3.0 (`5bac705` trên BE, `db688d3` trên FE ngày 22/11); cập nhật `SD_01`, `SD_06`, bổ sung `SD_13–SD_15` và đồng bộ SRS/UC/UI cho thiết kế Admin (`574f6d5`, `d19c304`, `e320114` ngày 18/11).
- [x] **Chuẩn hóa quy trình Bug Jira, phản biện `BE-X2` & rà soát Use Case vs Class Diagram (Đăng):**
  - Xây dựng tài liệu `HUONG_DAN_QUAN_LY_BUG_JIRA.md` bám sát Rubric Đồ án CNPM (cấu hình Jira Cloud Team-managed, workflow vòng đời lỗi, mẫu mô tả bug, ma trận phân loại và liên kết truy vết GitHub).
  - Ban hành đánh giá phản biện kỹ thuật `BE-X2` OpenAPI/Swagger sync vs Monorepo (`19/11`, `DECISIONS_LOG.md #138`).
  - Rà soát Class Diagram v3.0 (bỏ `ItemPackage` theo họp 03/11) đối chiếu với Đặc tả Use Case (`21/11`), phát hiện các điểm còn giữ `ItemPackage` cũ và đề xuất cơ chế lưu vết diff phục vụ GV B đối chiếu bản gốc; cập nhật `MoHinhHoaYeuCau` v3.1 (`1abc896`).

## Đối chiếu với khối lượng cam kết (Bước 3 / `tracking/COMMITMENT_BASELINE.md`)
- % hoàn thành tuần này so với kế hoạch: N/A (chưa đo định lượng % tổng thể; `COMMITMENT_BASELINE.md` đang hoàn thiện để ký trước mốc Gate G1).
- Lệch kế hoạch (nếu có) & lý do: Phần duyệt câu hỏi GV A/B và sinh đề AI mới khởi đầu triển khai kỹ thuật vào cuối tuần (`3a7241e`, `85c4947` ngày 22/11), tiếp tục hoàn thiện cùng đồng bộ quy tắc `Q1–Q8` và hạ tầng CI/CD ở Tuần 11.

## Vướng mắc / rủi ro phát sinh
- **Chuẩn bị mốc Gate G1 (cuối Tuần 11):** Cần hoàn tất số liệu khảo sát thực nghiệm, thống nhất phạm vi sản phẩm và bộ KPI định lượng trước khi đóng băng hồ sơ `COMMITMENT_BASELINE.md`.
- **Lệch pha giữa Đặc tả Use Case (16/10) và Class Diagram v3.0:** Một số bảng Use Case cũ còn tham chiếu `ItemPackage` và chưa đặc tả đầy đủ cơ chế lưu vết diff cho chặng GV B (`originalSnapshot` / audit log), cần hoàn tất cập nhật đồng bộ trong `0.docs`.
- **Sự cố `ioredis` khi Redis offline (đã xử lý):** Cấu hình mặc định của `ioredis` gây treo hàng đợi lệnh và sập Event Loop khi Redis mất kết nối; đã xử lý bằng cấu hình fail-open (`enableOfflineQueue: false`, `retryStrategy: () => null`).

## Thay đổi thiết kế & lý do
- **17/11/2026 (`DECISIONS_LOG.md #137`):** Duyệt PR backend `#4` và ghi nhận 10 nhận xét review tự động (khóa job kẹt, thread pool argon2, giới hạn giải nén xlsx, truy vấn overview, v.v.) vào nợ kỹ thuật để xử lý ở PR tiếp theo, tránh làm chậm tiến độ tích hợp tuần.
- **18/11/2026 (Chuẩn hóa dữ liệu gốc & Redis Fail-open):** Bác bỏ giải pháp viết hàm `normalize` tạm thời ở Frontend; sửa triệt để từ seed database và DTO Backend theo đúng đặc tả `0.docs`; đồng thời cấu hình `ioredis` fail-open để hệ thống tiếp tục phục vụ khi Redis tạm gián đoạn.
- **19/11/2026 (`DECISIONS_LOG.md #138` — BE-X2 OpenAPI/Swagger sync):** Chốt giữ kiến trúc đa repo riêng (không gom về monorepo Turborepo/Nx), chuẩn hóa phân trang và commit `openapi.json` trong `backend/` để FE tải và kiểm kiểu tự động, chấm dứt lỗi lệch định dạng response giữa BE và FE.
- **21/11/2026 (Đối chiếu Class Diagram v3.0 vs Đặc tả Use Case):** Thống nhất loại bỏ hoàn toàn `ItemPackage` khỏi văn bản đặc tả Use Case để khớp mô hình duyệt theo từng `Item`, đồng thời chốt hướng lưu vết diff phục vụ đối chiếu ở chặng GV B.

## Nợ đồng bộ tài liệu
- Đồng bộ đầy đủ bộ quyết định vòng đời lô & quy trình duyệt `Q1–Q8` vào `SRS_TLCN_v3.0`, đặc tả Use Case, Class/Sequence Diagrams và mã nguồn ở Tuần 11.
- Hoàn tất số liệu khảo sát và ký `COMMITMENT_BASELINE.md` phục vụ nghiệm thu Gate G1.

## Cập nhật AI Usage Log tuần này?
- [x] Đã cập nhật `0.docs/tracking/AI_USAGE_LOG.md` (phiên `2026-11-16`; các phiên `19/11` và `22/11` được ghi trong lịch sử nhánh `feat/teacher-results-reports` và `docs/`).
- Tóm tắt phạm vi AI hỗ trợ tuần này: Hỗ trợ kiểm thử tích hợp & sửa lỗi luồng thi CAT Student, triển khai cụm Kết quả & Báo cáo Teacher (`S12–S14`), xử lý Redis fail-open, phân tích phản biện `BE-X2` OpenAPI và rà soát độ lệch Use Case vs Class Diagram.

## Kế hoạch tuần tiếp theo
- Tạo bộ câu hỏi mẫu hệ thống và xây dựng chức năng AI sinh câu hỏi thích ứng (`UCGV01`, `UCGV02` / `UCADM11`, `UCADM12`).
- Hoàn thiện nhóm chức năng quản lý ngân hàng câu hỏi, quy trình thẩm định/phê duyệt 2 chặng (`UCGV14`, `UCGV15`) và cơ chế đối chiếu bản diff theo bộ quy tắc `Q1–Q8`.
- Hoàn thiện triển khai OpenAPI/Swagger sync (`BE-X2`), Docker/CI-CD, môi trường Staging và hoàn tất hồ sơ ký `COMMITMENT_BASELINE.md` cho mốc Gate G1.

## Xác nhận
- Sinh viên: _____________ Ngày: _______
- GVHD (chữ ký/email xác nhận): _____________ Ngày: _______
