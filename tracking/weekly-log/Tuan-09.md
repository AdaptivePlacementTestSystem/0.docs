# Tuần 9 (09/11 – 15/11/2026)

## Thành viên tham gia & vai trò tuần này
- **Đăng:** Hiện thực nhóm chức năng làm bài thi thích ứng (CAT) và xem kết quả/lịch sử cho vai trò Student (`UCSV02–UCSV07`) trên nhánh `feat/cat-exam-student` (`backend/` & `frontend/`); giải quyết lỗi kiến trúc lệch pha URL S04 và nguy cơ bảo mật Cross-Round Session Injection (`GET /api/v1/exam-rounds/:id/session/current`, bộ kiểm thử IDOR `session-idor.spec.ts`); chốt chuẩn mực tâm trắc học Rasch 1PL đơn chiều cho màn kết quả S05 (`Q-A..Q-D`, quyết định `#134`).
- **Phương:** Rà soát và củng cố bảo mật module Auth (`86591d7`, `c12c98c` trên `feat/auth-module`); xây dựng Dashboard Admin (`S36`/`S10`, `UCADM03`/`UCADM05`) và chức năng quản lý/import tài khoản người dùng (`S24`/`S11`, `S19` lưới tạm `exceljs`, `UCADM08`/`UCADM09`, quyết định `#136`); chuẩn hóa và đồng bộ 12 Sequence Diagrams (+ PNG), SRS v3.0, đặc tả UC và mô tả UI.

## Công việc đã hoàn thành
- [x] **Làm bài thi CAT & xem kết quả cho Student (`UCSV02–UCSV07`, Đăng):**
  - Backend (`feat/cat-exam-student`): Xây dựng các use case `GetCurrentRoundSession`, `ResumeSession` (áp dụng luật K5 Lazy Cleanup khi phiên quá hạn), `ComputeResult` (`skillProfiles` đếm câu thô, `errorPatterns` theo `topicTag`, `aiRecommendations`), `GetSessionResult` (`boundaryEffect`, KTC 95%), `GetStudentExamRounds`, `GetExamRoundDetail`, `GetStudentHistory`. Bộ kiểm thử tự động đạt **20 test suites / 102 tests PASS** (bao gồm 8 test cases chống IDOR trong `session-idor.spec.ts`), `lint` 0 lỗi, `typecheck` đạt.
  - Frontend (`feat/cat-exam-student`): Hoàn thiện 6 màn hình `S02–S07` (Trang chủ sinh viên, Giới thiệu kỳ thi, Phòng thi CAT thích ứng, Kết quả bài thi, Xem lại câu hỏi, Lịch sử làm bài) nối BFF API và MSW mock handlers; tách `data-testid` riêng cho Desktop/Mobile ở S02/S07 và bổ sung header `Referrer-Policy: same-origin` trong `next.config.ts`. Bộ kiểm thử RTL đạt **13 test suites / 53 tests PASS**, `build` đạt.
  - Ban hành quyết định thiết kế `0.docs/decisions/20261111_QUYET_DINH_ENDPOINT_CURRENT_SESSION_EXAM_ROUND.md` (11/11/2026): bổ sung endpoint `GET /api/v1/exam-rounds/:id/session/current`, bỏ hoàn toàn query param `?sessionId=` khỏi URL phòng thi S04 (`/student/exams/[roundId]/take`) và loại bỏ waterfall request.
- [x] **Củng cố bảo mật module Xác thực (`feat/auth-module`, Phương & Đăng):** Bổ sung guard ép đổi mật khẩu lần đầu (`mustChangePassword`), vô hiệu hóa token cũ và từ chối tài khoản khóa, kiểm tra OTP atomic (`INCR`) + `timingSafeEqual`, rate-limit Redis (chỉ đếm lần đăng nhập thất bại theo IP để không chặn nhầm phòng thi tập trung), chống password spraying, hỗ trợ `trust proxy` qua biến môi trường và viết test suite bảo mật (`86591d7`, `c12c98c` trên `backend/`).
- [x] **Dashboard Admin & Quản lý tài khoản người dùng (Phương):** Triển khai Dashboard tổng quan Admin (`S36`/`S10`, API `GET /reports/overview`, `UCADM03`/`UCADM05`) và chức năng quản lý, khóa/mở khóa, nâng/thu hồi quyền Admin, tạo lẻ và import hàng loạt tài khoản SV/GV theo lưới tạm `exceljs` (`S24`/`S11`, `S19`, `UCADM08`/`UCADM09` — các commit BE `75d4ac8`, `bdf20ce`, `802f26c`, `a8f2b9d`, `587e29a` và FE `45ce285`, `904e9f5`, `34d6a4a` ngày 14/11/2026).
- [x] **Đồng bộ bộ tài liệu thiết kế (Phương):** Cập nhật 12 Sequence Diagrams (`SD_01..SD_12`) và xuất bộ ảnh PNG (`307bc03`, `d797d97`, `2e2b0ab` trên `0.docs/`); đồng bộ `SRS_TLCN_v3.0.md/.docx`, `20261016_MoHinhHoaYeuCau.docx` (`UCSV02`, `UCSV04`), và mô tả UI (`S05`) theo quyết định `#134`, `#135` và thiết kế Stitch (`f92f074`, `f0d948c` ngày 11/11/2026).

## Đối chiếu với khối lượng cam kết (Bước 3 / `tracking/COMMITMENT_BASELINE.md`)
- % hoàn thành tuần này so với kế hoạch: N/A (chưa đo định lượng % tổng thể; `COMMITMENT_BASELINE.md` chưa ký chính thức).
- Lệch kế hoạch (nếu có) & lý do: Các nhánh `feat/cat-exam-student`, `feat/auth-module` và phân hệ Admin đã hoàn thành kiểm thử đơn vị/RTL ở nhánh tính năng, cần merge vào `develop` và chạy kiểm thử tích hợp E2E trên môi trường thực tế ở Tuần 10; hồ sơ khảo sát và `COMMITMENT_BASELINE.md` tiếp tục hoàn thiện trước mốc Gate G1 (cuối Tuần 11).

## Vướng mắc / rủi ro phát sinh
- **Chuẩn bị mốc Gate G1:** Cần hoàn thành tổng hợp kết quả khảo sát và bản cam kết `COMMITMENT_BASELINE.md` trước cuối Tuần 11.
- **Chưa kiểm thử tích hợp end-to-end với DB/Redis thật cho toàn bộ luồng mới:** Nhánh `feat/cat-exam-student` và `feat/auth-module` mới chạy unit/RTL test trên môi trường mock/cô lập, cần chạy tích hợp thực tế FE–BE–PostgreSQL–Redis trên localhost ở đầu Tuần 10.
- **Ảnh Sequence Diagram & đồng bộ phần Admin `#136`:** Bộ ảnh `SD_*.png` được dựng tự động từ XML (chưa mở kiểm tra trực tiếp trên Enterprise Architect); các quyết định mới ngày 14/11 (`#136`, `F-29`) cần được đồng bộ tiếp vào `SRS_TLCN_v3.0`, đặc tả UC và các Sequence Diagrams liên quan.

## Thay đổi thiết kế & lý do
- **10–11/11/2026 (`DECISIONS_LOG.md #134` — Chuẩn mực Rasch 1PL & UI Stitch S02–S07):** Giữ màn `S03` (Giới thiệu kỳ thi) nhưng chỉ tính `expiresAt` khi gọi `POST /sessions`; xử lý quá hạn K5 ở server; trên màn `S05` chỉ hiển thị số câu đúng/đã làm theo từng kỹ năng dạng đếm thô (vd. `9/13 câu`), tuyệt đối không gán nhãn CEFR hay thanh `%` riêng cho sub-skill (`Vocabulary`/`Grammar`) để bảo đảm tính đơn chiều của mô hình Rasch 1PL; hoãn layout đọc hiểu 60/40 sang Khóa luận `[KL]`.
- **11/11/2026 (`0.docs/decisions/20261111_QUYET_DINH_ENDPOINT_CURRENT_SESSION_EXAM_ROUND.md`):** Bổ sung endpoint `GET /api/v1/exam-rounds/:id/session/current` truy vấn gắn chặt `{ studentId, examRoundId }`, bỏ query param `?sessionId=` khỏi URL phòng thi `S04` để triệt tiêu nguy cơ Cross-Round Session Injection và loại bỏ waterfall request.
- **09–10/11/2026 (Bảo mật Auth `#134`/`#135` ghi nhận tại `AI_USAGE_LOG.md`):** Giới hạn đăng nhập theo IP chỉ đếm lần thất bại (`LoginFailureLimiter`, 100 lần/10 phút) để tránh khóa nhầm phòng thi tập trung dùng chung IP; áp dụng chính sách mật khẩu mới tối thiểu 8 ký tự gồm đủ 4 nhóm ký tự; `forgot-password` luôn trả HTTP `202` kể cả khi lỗi Redis/SMTP.
- **14/11/2026 (`DECISIONS_LOG.md #136` — Admin Dashboard & Quản lý tài khoản):** Gộp endpoint thao tác tài khoản (`/users/:id/lock|unlock|resend-temporary-password`, `PATCH /users/:id/role`); bổ sung `GET /reports/overview` (`F-29`); cấm Admin tự khóa/tự thu hồi hoặc khóa Admin khác; import tài khoản dùng `exceljs` + `IMailQueue` chạy trong tiến trình; hoãn bảng `audit_logs` DB (`BR-18`) và trạng thái email (`#120`).

## Nợ đồng bộ tài liệu
- Đồng bộ đầy đủ Quyết định `#136` (Admin Dashboard `F-29`, `S36`, `S24`, `S19`) vào `SRS_TLCN_v3.0`, đặc tả Use Case và các Sequence Diagrams (`SD_13..SD_15`).
- Hoàn tất tổng hợp khảo sát và trình ký `COMMITMENT_BASELINE.md` trước mốc Gate G1.

## Cập nhật AI Usage Log tuần này?
- [x] Đã cập nhật `0.docs/tracking/AI_USAGE_LOG.md` cho các phiên làm việc trong tuần (2026-11-09, 2026-11-10, 2026-11-11; phiên 16/11 cập nhật nối tiếp đầu Tuần 10).
- Tóm tắt phạm vi AI hỗ trợ tuần này: Hỗ trợ rà soát & vá bảo mật Auth, hiện thực BE/FE luồng thi CAT & kết quả Student (`UCSV02–UCSV07`), bổ sung endpoint `session/current` & test IDOR, và đồng bộ Sequence Diagrams/SRS/UC/UI.

## Kế hoạch tuần tiếp theo
- Kiểm thử tích hợp End-to-End luồng thi CAT Student trên localhost (PostgreSQL + Redis thật) và merge `feat/cat-exam-student` vào `develop`.
- Hoàn thiện nhóm chức năng quản lý kỳ thi của Admin (`UCADM15`, `UCADM16`, `UCADM17`) và nhóm Kết quả & Báo cáo cho Giảng viên (`UCGV07`, `UCGV08`, `UCGV09`, màn `S12–S14`).
- Soạn thảo `COMMITMENT_BASELINE.md` và tổng hợp số liệu khảo sát chuẩn bị mốc Gate G1.

## Xác nhận
- Sinh viên: _____________ Ngày: _______
- GVHD (chữ ký/email xác nhận): _____________ Ngày: _______
