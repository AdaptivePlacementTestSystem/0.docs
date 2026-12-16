# Tuần 14 (14/12 – 20/12/2026)

## Thành viên tham gia & vai trò tuần này
- **Phương:** Tiếp tục hoàn thiện hồ sơ đánh giá Rubric v2, xử lý lỗi nút import danh sách thi (`fix/roster-import-button`), phát hiện lỗi hiển thị/công bố kỳ thi nháp đã quá `opensAt` và chốt nới lỏng BR-08 + nâng cấp thêm nhiều thí sinh ngăn cách dấu `,`.

## Công việc đã hoàn thành
- [x] **Sửa lỗi công bố kỳ thi nháp & nâng cấp thêm nhiều thí sinh bằng dấu `,` (`2026-12-16`):**
  - Chẩn đoán nguyên nhân lỗi `"Thao tác không thực hiện được ở trạng thái hiện tại."` khi công bố kỳ thi nháp có `opensAt <= now` và thông báo chung `CONFLICT` phía FE che mất nguyên nhân thực tế.
  - **Backend (`apt-workspace/backend`, nhánh `fix/exam-round-publish-and-bulk-participants`, `8686f98` / `backend#34`):** nới lỏng `AdminExamRoundsUseCase.publish()` cho phép công bố kỳ `DRAFT` khi `now < closesAt` (`opensAt <= now` → chuyển thẳng `OPEN`, `opensAt > now` → `SCHEDULED`), giữ nguyên endpoint cũ và bổ sung `POST /api/v1/exam-rounds/:id/participants/bulk` xử lý thêm nhiều MSSV trong 1 transaction theo cơ chế partial success (`added`, `alreadyInRound`, `notFound`), cập nhật unit test và `openapi.json`.
  - **Frontend (`apt-workspace/frontend/frontend`, nhánh `fix/exam-round-publish-and-bulk-participants`, `a2f7991` / `frontend#32`):** sửa `errorMessage()` ưu tiên thông điệp cụ thể cho `VALIDATION_FAILED`/`CONFLICT`/`NOT_FOUND`; đồng bộ `openapi.json` + `schema.d.ts`; bổ sung `parseStudentCodes.ts`, `proxy-policy` và giao diện nhập nhiều MSSV ngăn cách dấu `,` kèm báo cáo kết quả chi tiết.
  - **Đồng bộ tài liệu (`docs-repo`):** cập nhật đồng bộ `DECISIONS_LOG.md`, `feature-plans/f19-giao-dien-ky-thi.md`, `requirements/SRS_TLCN_v3.0.md`, `requirements/SRS_TLCN_v3.0.docx`, `requirements/20261016_MoHinhHoaYeuCau.docx` (`UCADM15`, `UCADM16`), `design/sequence/SD_07_ImportDanhSachThi.xml/.png`, 2 tài liệu `design/ui/*`, `tracking/weekly-log/Tuan-14.md` và `tracking/AI_USAGE_LOG.md`.

## Đối chiếu với khối lượng cam kết (Bước 3 / `tracking/COMMITMENT_BASELINE.md`)
- % hoàn thành tuần này so với kế hoạch: Chưa đo (bảo trì & xử lý lỗi phát sinh sau khi rà soát nghiệm thu).
- Lệch kế hoạch (nếu có) & lý do: Bổ sung bản sửa nóng UX/nghiệp vụ cho màn hình Quản lý kỳ thi theo phản hồi kiểm thử thực tế ngày 16/12/2026.

## Vướng mắc / rủi ro phát sinh
- Đã tách nhánh `fix/exam-round-publish-and-bulk-participants` ở Backend & Frontend và `docs/exam-round-publish-and-bulk-participants` ở `0.docs` để mở PR vào `develop` theo `GIT_CONVENTIONS.md`; cần kiểm chứng trực quan lại bố cục 2 file `.docx` trên Microsoft Word và luồng thực tế trên trình duyệt sau khi deploy.

## Thay đổi thiết kế (nếu có) & lý do
> Bắt buộc điền nếu có đổi kiến trúc/thuật toán/schema so với SRS — đây là điều kiện Mức 5 của TC2.1.
- **`2026-12-16` — Nới lỏng `BR-08` khi công bố kỳ thi nháp (`A1`):** Cho phép công bố kỳ `DRAFT` ngay cả khi `opensAt <= now` miễn là `now < closesAt` (chuyển thẳng sang `OPEN`), vẫn giữ điều kiện `opensAt > now` khi sửa kỳ `SCHEDULED`. *Lý do:* Admin thường tạo kỳ nháp sát giờ rồi thêm thí sinh mới bấm Công bố; chặn khi `opensAt` trôi qua vài phút khiến thao tác công bố thất bại không cần thiết.
- **`2026-12-16` — Bổ sung `POST /api/v1/exam-rounds/:id/participants/bulk` (`A2`):** Hỗ trợ gửi mảng tối đa 200 MSSV trong 1 transaction theo kiểu partial success (`added`, `alreadyInRound`, `notFound`) thay vì sửa phá hợp đồng endpoint đơn lẻ cũ hoặc gọi tuần tự nhiều request từ FE. *Lý do:* Giữ tương thích ngược OpenAPI, tránh rate-limit và không làm hỏng cả lượt khi có một mã nhập nhầm.

## Nợ đồng bộ tài liệu
- Không còn nợ đồng bộ cho thay đổi `2026-12-16` (đã cập nhật đầy đủ SRS `.md`/`.docx`, `UCADM15`/`UCADM16`, `SD_07_ImportDanhSachThi.xml/.png`, 2 tài liệu `design/ui/*`, `DECISIONS_LOG.md`, `feature-plans/f19-giao-dien-ky-thi.md`, `AI_USAGE_LOG.md`); chỉ còn mở kiểm tra hiển thị trực quan 2 file `.docx` bằng Word.

## Cập nhật AI Usage Log tuần này?
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` cho mọi phần có AI hỗ trợ tuần này
- Tóm tắt phạm vi AI hỗ trợ tuần này: Chẩn đoán lỗi công bố kỳ nháp + hiển thị thông báo lỗi `CONFLICT`/`NOT_FOUND`; triển khai nới lỏng BR-08 và endpoint/UI thêm nhiều thí sinh ngăn cách bởi dấu `,`; đồng bộ toàn bộ tài liệu (`.md`, `.docx`, `SD_07`, `design/ui/*`), kiểm thử đơn vị và mở 3 PR vào `develop`.

## Kế hoạch tuần tiếp theo
- Review, chạy CI và merge 3 PR (`backend`, `frontend`, `0.docs`) vào `develop` → đồng bộ `main` và kiểm thử lại trên Staging/Production.

## Xác nhận
- Sinh viên: _____________ Ngày: _______
- GVHD (chữ ký/email xác nhận): _____________ Ngày: _______
