# Tuần 14 (14/12 – 20/12/2026)

## Thành viên tham gia & vai trò tuần này
- **Phương:** Tiếp tục hoàn thiện hồ sơ đánh giá Rubric v2, xử lý lỗi nút import danh sách thi (`fix/roster-import-button`), phát hiện lỗi hiển thị/công bố kỳ thi nháp đã quá `opensAt` và chốt nới lỏng BR-08 + nâng cấp thêm nhiều thí sinh ngăn cách dấu `,`.

## Công việc đã hoàn thành
- [x] **Sửa lỗi công bố kỳ thi nháp & nâng cấp thêm nhiều thí sinh bằng dấu `,` (`2026-12-16`):**
  - Chẩn đoán nguyên nhân lỗi `"Thao tác không thực hiện được ở trạng thái hiện tại."` khi công bố kỳ thi nháp có `opensAt <= now` và thông báo chung `CONFLICT` phía FE che mất nguyên nhân thực tế.
  - **Backend (`apt-workspace/backend`, nhánh `fix/exam-round-publish-and-bulk-participants`, `8686f98` / `backend#34`):** nới lỏng `AdminExamRoundsUseCase.publish()` cho phép công bố kỳ `DRAFT` khi `now < closesAt` (`opensAt <= now` → chuyển thẳng `OPEN`, `opensAt > now` → `SCHEDULED`), giữ nguyên endpoint cũ và bổ sung `POST /api/v1/exam-rounds/:id/participants/bulk` xử lý thêm nhiều MSSV trong 1 transaction theo cơ chế partial success (`added`, `alreadyInRound`, `notFound`), cập nhật unit test và `openapi.json`.
  - **Frontend (`apt-workspace/frontend/frontend`, nhánh `fix/exam-round-publish-and-bulk-participants`, `a2f7991` / `frontend#32`):** sửa `errorMessage()` ưu tiên thông điệp cụ thể cho `VALIDATION_FAILED`/`CONFLICT`/`NOT_FOUND`; đồng bộ `openapi.json` + `schema.d.ts`; bổ sung `parseStudentCodes.ts`, `proxy-policy` và giao diện nhập nhiều MSSV ngăn cách dấu `,` kèm báo cáo kết quả chi tiết.
  - **Đồng bộ tài liệu (`docs-repo`):** cập nhật đồng bộ `DECISIONS_LOG.md`, `feature-plans/f19-giao-dien-ky-thi.md`, `requirements/SRS_TLCN_v3.0.md`, `requirements/SRS_TLCN_v3.0.docx`, `requirements/20261016_MoHinhHoaYeuCau.docx` (`UCADM15`, `UCADM16`), `design/sequence/SD_07_ImportDanhSachThi.xml/.png`, 2 tài liệu `design/ui/*`, `tracking/weekly-log/Tuan-14.md` và `tracking/AI_USAGE_LOG.md`.

- [x] **Đồng bộ số liệu thực nghiệm người dùng `TC2.7` trên Google Docs báo cáo & `docs-repo` (`2026-12-17`):**
  - Đối chiếu 2 tệp Excel phản hồi Google Forms (`[TC2.7 - Vòng 1] ... .xlsx`, `[TC2.7 - Vòng 2] ... .xlsx`) và bản truy vấn chỉ đọc Production ngày 17/12/2026 (`tc27_prod_query_20261217.md`), cập nhật toàn bộ phần TC2.7 liên quan trên Google Docs (tô chữ đỏ `#FF0000` ở Mục 2.3, 6.4.1, 8.1–8.3, Bảng 8.2, 9.1, 9.3, Phụ lục H) và bổ sung Bảng H.2 tổng hợp 20 phiên thi Production & phân bố CEFR.
  - Đồng bộ lại tên 2 tệp `.xlsx` gốc và ngày Đợt 1 (`14–15/12`) tại `BAO_CAO_THUC_NGHIEM_TC27.md`, `TRACKING.md`, `evidence-checklist.md`, `BAO_CAO_NGHIEM_THU_CAM_KET.md` và ghi `AI_USAGE_LOG.md`.
  - Chuẩn hóa hồ sơ `TC2.7` nộp hội đồng: chuyển cột ngày giờ 2 tệp `.xlsx` sang chuẩn `dd/mm/yyyy hh:mm:ss` (`UTC+7`, bỏ `'CH'` và mili-giây, sắp tăng dần Vòng 1), bổ sung sheet `Thong_Tin_va_Tong_Hop` kèm công thức Excel tự tính + metadata, chuẩn hóa `tc27_prod_query_20261217.md` (`UTC+7` kèm `UTC gốc`, dấu thập phân `,`, bỏ nhãn nội bộ) và bổ sung `tracking/user-testing/README.md`.
  - **Kiểm tra UptimeRobot Production (`805044300` — `https://adaptiveplacementtest.id.vn/api/v1/ready`):** ghi nhận tại `23:02` ngày `17/12/2026` đã hoạt động liên tục `1d 22h 34m` (`46,57h`, `100% Up`, `0` sự cố, phản hồi 24h TB `971 ms`); **hoãn cập nhật vào báo cáo/minh chứng theo quyết định của thành viên** để chờ đủ mốc `≥ 72h` (~`19/12/2026`), giữ nguyên bằng chứng Staging `805000908` (tại `17/12 23:01` đạt `5d 9h 14m` = `129,23h`, `100% Up`).

- [x] **Hoàn thiện toàn diện Phụ lục A–K trên Google Docs báo cáo Tiểu luận (`2026-12-18`):**
  - Sửa 6 lỗi kỹ thuật và dữ liệu cũ: gỡ kiểu `HEADING_1` gán nhầm ở Phụ lục A, C, D khỏi Mục lục; bỏ thuộc tính in nghiêng kế thừa trên `Bảng H.2`; sửa tham chiếu sai `Bảng 1.7 → Bảng 1.6` và cập nhật `Tuan-01..14.md` ở Phụ lục C; cập nhật đủ workflow hai kho `backend`/`frontend` (gồm `rollback.yml`, `api-compatibility.yml`, `openapi-drift.yml`) ở Phụ lục G; cập nhật số liệu đối chiếu `tracking/AI_USAGE_LOG.md` lên `402` dòng chính + `32` lỗi AI tại Phụ lục B (giữ nguyên mốc `398` dòng ngày `16/12/2026` ở Chương 5 và Chương 9 theo chốt của thành viên); và đối chiếu `backend@44bd3d3` khớp nguyên trạng `backend@main (1138825)` ở E.2 và K.4.
  - Bổ sung đầy đủ các bảng và nội dung còn thiếu (tô chữ đỏ `#FF0000` đồng nhất): `Bảng A.1` (16 hạng mục cam kết `C1–C5`, `M1–M11` v2.1), dòng trích mẫu thứ ba & 4 quy tắc kiểm soát đầu ra AI ở `Bảng B.2`/Phụ lục B, `Bảng C.1` (sổ tiến độ 14 tuần & xác nhận GVHD Gate G2), `Bảng D.1` (cấu trúc phân nhánh & nhật ký làm sạch `38 → 36`), đoạn tổng hợp 5 tệp phân tích tĩnh ở E.1 & `Bảng E.2` (mục lục 15 sơ đồ tuần tự `SD_01..SD_15`, bảo toàn nguyên 7 ảnh `Hình E.1..E.7`), `Bảng F.2` (kiểm thử tự động, 11/11 defect & bản đồ thư mục minh chứng), `Bảng G.1` (CI/CD & mốc phát hành 4 kho, giữ nguyên UptimeRobot Staging `82,75h`), `Bảng H.3` (kịch bản `T1–T5` & 10 câu SUS tiếng Việt) kèm ghi chú chuẩn 2 sheet Excel/`README.md`, `Bảng J.1` (5 kết quả nổi bật đối chiếu bằng chứng), ghi chú ngưỡng `≤ 20%` (TC4) dưới khung giữ nguyên của Phụ lục I, cùng hướng dẫn Frontend, `Bảng K.2`, triển khai Production/Rollback và mục `K.5` (`Bảng K.3`) Hướng dẫn sử dụng 3 vai trò ở Phụ lục K. Ghi nhật ký phiên vào `tracking/AI_USAGE_LOG.md` (dòng `#402`).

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
- Tóm tắt phạm vi AI hỗ trợ tuần này: Chẩn đoán lỗi công bố kỳ nháp + hiển thị thông báo lỗi `CONFLICT`/`NOT_FOUND`; triển khai nới lỏng BR-08 và endpoint/UI thêm nhiều thí sinh ngăn cách bởi dấu `,`; đồng bộ toàn bộ tài liệu (`.md`, `.docx`, `SD_07`, `design/ui/*`), chuẩn hóa bộ minh chứng `TC2.7`, cập nhật số liệu `TC2.7` và hoàn thiện toàn diện Phụ lục A–K (sửa 6 lỗi kỹ thuật + bổ sung `Bảng A.1`, `C.1`, `D.1`, `E.2`, `F.2`, `G.1`, `H.2`, `H.3`, `J.1`, `K.2`, `K.3`, `K.5`) trên Google Docs, kiểm thử đơn vị và mở 3 PR vào `develop`.

## Kế hoạch tuần tiếp theo
- Review, chạy CI và merge 3 PR (`backend`, `frontend`, `0.docs`) vào `develop` → đồng bộ `main` và kiểm thử lại trên Staging/Production; cập nhật UptimeRobot Production (`805044300`) vào báo cáo sau khi đủ `≥ 72h` (~`19/12/2026`) và bổ sung minh chứng kiểm tra đạo văn (`Phụ lục I`).

## Xác nhận
- Sinh viên: _____________ Ngày: _______
- GVHD (chữ ký/email xác nhận): _____________ Ngày: _______
