# Tuần 14 (14/12/2026 – 20/12/2026)

## Thành viên tham gia & vai trò tuần này
- **Phạm Trần Thiên Đăng:** Ghi nhận phiên làm việc ngày `16/12/2026` — chuẩn hóa thuật ngữ hiển thị/tài liệu sang "Báo cáo thống kê" (tài liệu `0.docs` và giao diện Teacher trong `frontend`), loại bỏ thành phần ngoài hệ thống `farmnongviet` khỏi sơ đồ triển khai, đồng bộ 2 ảnh PNG Use Case và tách nhật ký Tuần 14 khỏi `Tuan-13.md`. *(Để mở cho thành viên còn lại bổ sung nếu có.)*

## Công việc đã hoàn thành
- [x] **Chuẩn hóa thuật ngữ tiếng Việt "Báo cáo thống kê" trong tài liệu `0.docs` (phiên `16/12/2026`, nhánh `docs/rename-class-report-and-remove-farmnongviet`):**
  - Đổi cách gọi "báo cáo lớp"/"Báo cáo năng lực lớp học" → **"Báo cáo thống kê"**; tiêu đề màn S12 thống nhất là **"Báo cáo thống kê kết quả thi"**.
  - Đồng bộ `requirements/SRS_TLCN_v3.0.md` và `requirements/SRS_TLCN_v3.0.docx` (5 vị trí trong `.docx`, 1 dòng trong `.md`); `requirements/20261016_MoHinhHoaYeuCau.docx` (10 đoạn/11 vị trí).
  - Đồng bộ `design/usecase/AdaptivePlacementTest.xml` (đổi tên `UCGV07` thành `View statistical report (UCGV07)` tại 3 dòng) và cập nhật đồng bộ 2 ảnh PNG `design/usecase/UC_Teacher.png`, `design/usecase/AdaptivePlacementTest.png` — chỉ chỉnh dòng chữ trong hình elip `UCGV07`, giữ nguyên toàn bộ pixel còn lại (kiểm chứng pixel-diff bên dưới).
  - Đồng bộ `design/sequence/SD_05_XemBaoCaoLopHoc.xml` + `.png` (tên hiển thị `sd 05 Xem bao cao thong ke`, message 18 `Tai xuong file bao_cao_thong_ke.csv()`; giữ nguyên tên file, lifeline `ClassReport` và định danh kỹ thuật).
  - Đồng bộ `design/component-deployment/TLCN_Component_Deployment.drawio` (nhãn `báo cáo thống kê · CSV`, xóa khối `dep-41` `farmnongviet`, thu gọn khung `vps`) và xuất lại `TLCN_ComponentDiagram.png`, `TLCN_DeploymentDiagram.png`; đồng bộ `design/component-deployment/MO_TA_COMPONENT_VA_DEPLOYMENT_DIAGRAM.md`, nhóm tài liệu `design/structure/`, `design/ui/`, `plans/`, `decisions/`, `tracking/20261212_CAM_KET_SAN_PHAM_VA_METRIC.md` và các feature plan liên quan.
  - Đồng bộ tài liệu kiểm thử: `testing/KE_HOACH_KIEM_THU_TLCN.md`, `testing/cases/teacher.yaml` (2 dòng `description`) và tái sinh `testing/output/TLCN_TestCases.xlsx`.
  - Ghi nhận quyết định ngày `2026-12-16` vào `tracking/DECISIONS_LOG.md`; cập nhật `tracking/AI_USAGE_LOG.md` dòng ngày `2026-12-16` (Phạm Trần Thiên Đăng); khôi phục `tracking/weekly-log/Tuan-13.md` về nguyên trạng `develop` và tách toàn bộ nội dung phiên 16/12 sang `tracking/weekly-log/Tuan-14.md` (file này).
  - Kiểm chứng 2 ảnh Use Case PNG bằng script so sánh pixel với bản gốc (Pillow, font Arial 22 khớp font/cỡ/màu nhãn elip hiện có; khác nhẹ cách khử răng cưa khi phóng đại):
    - `design/usecase/UC_Teacher.png`: giữ nguyên kích thước `1527×1327`, mode `RGB`; vùng thay đổi `(x 485..798, y 842..867)`, `5.248` pixel thay đổi; **`0` pixel thay đổi ngoài vùng này** (viền elip, mũi tên, actor, tiêu đề và các elip khác giữ nguyên bit-for-bit).
    - `design/usecase/AdaptivePlacementTest.png`: giữ nguyên kích thước `2564×3190`, mode `RGB`; vùng thay đổi `(x 1213..1526, y 729..754)`, `5.244` pixel thay đổi; **`0` pixel thay đổi ngoài vùng này**.
  - Loại bỏ tham chiếu khối ngoài hệ thống `farmnongviet` khỏi Deployment Diagram (`dep-41`) và các tài liệu kế hoạch hiện hành (`design/component-deployment/MO_TA_COMPONENT_VA_DEPLOYMENT_DIAGRAM.md`, `plans/cicd/*`, `plans/KE_HOACH_NGHIEP_VU_IMPORT_VA_BO_SUNG_THIET_KE.md`), thay bằng mô tả tổng quát "dịch vụ khác đang chạy trên host".
  - Đồng bộ thêm thực tế hệ thống đang chạy lên Component & Deployment Diagram: thêm nhóm định tuyến `(exam)` vào `UI Pages (App Router)`; đổi giám sát `Better Stack` → `UptimeRobot` (ping `GET /api/v1/ready` mỗi 5 phút qua Cloudflare HTTPS ở node `dep-44`, artifact `dep-45`, nhãn mũi tên `dep-58` và chú giải `dep-63`); bổ sung ghi chú `Staging: không sao lưu (#70)` và `Prod: sao lưu pre-migrate (backup-postgres.sh)` cho `postgres : PostgreSQL 16`; cập nhật `MO_TA_COMPONENT_VA_DEPLOYMENT_DIAGRAM.md` và xuất lại 2 ảnh PNG `TLCN_ComponentDiagram.png`, `TLCN_DeploymentDiagram.png` bằng `draw.io.exe`.
- [x] **Khắc phục Audit vòng 1 — MINOR-3..MINOR-6 (Component/Deployment & tài liệu mô tả, phiên `17/12/2026`):**
  - `TLCN_Component_Deployment.drawio` trang 1: khối `Cloudflare Tunnel (cloudflared)` đổi thành `Staging & Production ingress · TLS 1.2+ · Nginx: tham chiếu [KL]`; trang 2: khung `vps : Linux Server (Staging & Production)` đổi `apt-staging / apt-prod` → `apt-staging / apt-production`; xuất lại `TLCN_ComponentDiagram.png` và `TLCN_DeploymentDiagram.png` bằng `draw.io.exe` (`-s 2`).
  - `design/component-deployment/MO_TA_COMPONENT_VA_DEPLOYMENT_DIAGRAM.md`: thống nhất **5 container** (`cloudflared`, `frontend`, `backend`, `postgres`, `redis`), bỏ artifact `nginx.conf` khỏi cấu hình hiện hành; đồng bộ tên node `vps : Linux Server (Staging & Production)`; ghi rõ cả Staging và Production hiện đều dùng Cloudflare Tunnel (`cloudflared`), `Nginx` chỉ là tham chiếu mở rộng `[KL]`; UptimeRobot chỉ theo dõi uptime (không dùng để đo API latency < 300 ms); 0 `farmnongviet` và 0 `Better Stack` trong file.
- [x] **Gộp `origin/develop` giải quyết BLOCKER-1 cho PR #48 (phiên `17/12/2026`):**
  - Đối chiếu SHA-256 3 file tracked của `tracking/user-testing/` local với `origin/develop`: trùng khớp 100% (và `round1_responses.csv` được checkout từ `origin/develop`), sau đó gộp `origin/develop` vào nhánh `docs/rename-class-report-and-remove-farmnongviet`.
  - Giải quyết xung đột `tracking/AI_USAGE_LOG.md`: giữ nguyên cả dòng `2026-12-15` (từ `origin/develop`) và dòng `2026-12-16` của nhánh; tái sinh `testing/output/TLCN_TestCases.xlsx` từ YAML đã gộp (101 test cases); `testing/cases/teacher.yaml` tự gộp sạch, giữ cập nhật `origin/develop` và 2 dòng `description` đã đổi (`TCH_001`, `TCH_023`); `tracking/weekly-log/Tuan-13.md` giữ nguyên trạng `origin/develop`.
- [x] **Đồng bộ giao diện Teacher trong `frontend` (nhánh `refactor/rename-teacher-report-terminology`, commit `eb65334`):**
  - `src/features/reports/reports-view.tsx`: đổi tiêu đề H1 màn S12 sang chuỗi `"Báo cáo thống kê kết quả thi"`.
  - `src/components/layout/teacher-sidebar.tsx`: đồng bộ nhãn sidebar sang `vi.nav.reports`.
  - `tests/unit/admin-lib.test.ts`: cập nhật mô tả test tương ứng.
  - Kiểm chứng local: `lint`, `typecheck` và **`380/380` unit tests pass** (không thay đổi API/schema/logic nghiệp vụ).
- [x] **Bảng đồng bộ báo cáo Google Docs (6 vị trí chữ bắt buộc Nhóm A + 9 vị trí khuyến nghị Nhóm B + câu Mục 9.3 dòng 2197 + thay ảnh Hình 3.5, 4.2, 4.6 + chụp lại Hình 5.5, kiểm tra Hình 5.3 + rà soát/tạo lại Danh mục hình — thực hiện thủ công ở bước tiếp theo):**

| # | Vị trí trong báo cáo Google Docs | Nội dung cũ cần rà | Nội dung cập nhật đề xuất | Trạng thái |
|---|---|---|---|---|
| 1 | DANH MỤC HÌNH (Hình 5.5) | `Hình 5.5. Báo cáo năng lực lớp học của giảng viên` | `Hình 5.5. Báo cáo thống kê kết quả thi của giảng viên` | Chờ đồng bộ thủ công |
| 2 | Chương 1 > Mục 1.3 (sau Bảng 1.2) | `...giảng viên (dùng báo cáo lớp và tham gia duyệt câu hỏi)...` | `...giảng viên (dùng báo cáo thống kê và tham gia duyệt câu hỏi)...` | Chờ đồng bộ thủ công |
| 3 | Chương 5 > Mục 5.1 > Bảng 5.1 (hàng Kết quả, hồ sơ, báo cáo) | `...hồ sơ năng lực, báo cáo lớp, xuất CSV...` | `...hồ sơ năng lực, báo cáo thống kê, xuất CSV...` | Chờ đồng bộ thủ công |
| 4 | Chương 5 > Mục 5.2 (câu ngay trước Hình 5.5) | `Giảng viên xem báo cáo năng lực lớp học theo kỳ thi (Hình 5.5).` | `Giảng viên xem báo cáo thống kê kết quả thi theo kỳ thi (Hình 5.5).` | Chờ đồng bộ thủ công |
| 5 | Chương 5 > Mục 5.2 (chú thích Hình 5.5) | `Hình 5.5. Báo cáo năng lực lớp học của giảng viên` | `Hình 5.5. Báo cáo thống kê kết quả thi của giảng viên` | Chờ đồng bộ thủ công |
| 6 | Chương 8 > Mục 8.1 (câu hỏi thực nghiệm số 3) | `...đọc được báo cáo lớp không.` | `...đọc được báo cáo thống kê không.` | Chờ đồng bộ thủ công |
| 7 (Nhóm B — 9 vị trí khuyến nghị) | 9 vị trí khuyến nghị Nhóm B trong thân báo cáo Google Docs (bao gồm dòng Nhiệm vụ Mục 8.1: `...xem báo cáo kỳ thi và xuất CSV.`) | Các cụm "báo cáo lớp"/"báo cáo năng lực lớp học" còn lại theo khuyến nghị Audit vòng 1 | Đồng bộ sang "báo cáo thống kê" (giữ nguyên định danh kỹ thuật tiếng Anh); đối chiếu đủ 9 vị trí theo Audit vòng 1 | Chờ đồng bộ thủ công |
| 8 (câu bổ sung) | Chương 9 > Mục 9.3 (dòng 2197) | Thiếu ghi chú minh bạch hạn chế của thực nghiệm người dùng | Bổ sung câu: Vòng 2 thực hiện theo PA-1 trên cùng nhóm Vòng 1 trong khung 3 ngày nên kết quả có thể chịu ảnh hưởng một phần bởi hiệu ứng quen giao diện (*learning effect*), đồng thời thực nghiệm chưa bao phủ vai trò Giảng viên | Chờ đồng bộ thủ công |
| 9 (ảnh) | **Hình 3.5, Hình 4.2, Hình 4.6** | Ảnh cũ chưa đồng bộ thuật ngữ/sơ đồ hiện hành | Thay ảnh Hình 3.5, 4.2, 4.6 bằng bản cập nhật mới | Chờ thay ảnh thủ công |
| 10 (ảnh) | **Hình 5.5** | Ảnh cũ còn tiêu đề cũ trên S12 | **Chụp lại Hình 5.5** từ giao diện S12 sau commit `frontend@eb65334`; đồng thời kiểm tra Hình 5.3 | Chờ chụp lại |
| 11 | **Danh mục hình** (Mục lục hình) | Tên Hình 4.6 cũ và lỗi lệch số thứ tự hình | Rà soát/tạo lại Danh mục hình; sửa tên Hình 4.6 và lỗi lệch số | Chờ đồng bộ thủ công |

- Ghi chú kiểm chứng Google Docs: đã rà soát toàn văn báo cáo Google Docs, có **0** vị trí chứa `farmnongviet`.

## Đối chiếu với khối lượng cam kết (Bước 3 / `tracking/COMMITMENT_BASELINE.md`)
- % hoàn thành tuần này so với kế hoạch: **chưa đo / không đặt chỉ tiêu % riêng** — đây là tuần bổ sung, rà soát đồng bộ tài liệu và giao diện sau nghiệm thu Staging ngày `12/12/2026`; không làm thay đổi phạm vi 5 phân hệ, 5 cam kết `C1–C5` và 11 metric `M1–M11` của cam kết v2.1. Không bịa số liệu % khi chưa có baseline kế hoạch tuần 14.
- Lệch kế hoạch (nếu có) & lý do: Không phát sinh ngoài phạm vi đã thống nhất. Theo báo cáo và `tracking/user-testing/` trên `origin/develop`, `M5` (UptimeRobot theo dõi `82,75` giờ, `100% Up`) và `G7` (2 vòng thực nghiệm người dùng thật trên Production) **đã có dữ liệu**; các mục còn cần hoàn tất là xác nhận/ký của GVHD cho `G1`/`G2` và bổ sung ảnh minh chứng `M5` vào `0.docs/testing/evidence/` nếu chưa lưu.

## Vướng mắc / rủi ro phát sinh
- **Cảnh báo `SecurityFatalError` của Next.js 16.4.3 khi chạy `npm run build`:** đây là advisory bảo mật có sẵn của phiên bản framework, **không do thay đổi của phiên `16/12/2026`**; đã nằm trong rủi ro `M2`/`ISS-009` và phương án đóng băng `next@16.4.3`, hoãn nâng `16.5.1` sang hậu tiểu luận.
- **Định danh kỹ thuật tiếng Anh được giữ nguyên có chủ đích:** `ClassReportEntity`, `GenerateClassReportUseCase`, `GetClassErrorPatternsUseCase`, `/reports/class-distribution`, `ClassDistribution`, `ClassErrorPattern`, lifeline `ClassReport` và tên file `SD_05_XemBaoCaoLopHoc.xml`/`.png` không đổi để tránh breaking change API/OpenAPI/BFF proxy/771 unit + 59 E2E tests đã nghiệm thu 12/12 và giữ khớp 100% giữa sơ đồ kỹ thuật với mã nguồn; vì vậy tài liệu vẫn có khác biệt tên tiếng Việt ("Báo cáo thống kê") với định danh kỹ thuật tiếng Anh legacy.
- **Đồng bộ thủ công còn lại:** báo cáo Google Docs chưa được cập nhật trong phiên này, gồm: 6 vị trí chữ bắt buộc Nhóm A + 9 vị trí khuyến nghị Nhóm B + câu bổ sung Mục 9.3 (dòng 2197) + thay ảnh Hình 3.5, 4.2, 4.6 + chụp lại Hình 5.5 (kiểm tra Hình 5.3) + rà soát/tạo lại Danh mục hình (sửa tên Hình 4.6 và lỗi lệch số); PR #48 chờ Audit vòng 2 đạt rồi Coordinator push/merge.
- **Gate còn mở:** theo báo cáo và `tracking/user-testing/` trên `origin/develop`, `M5` (UptimeRobot `82,75` giờ, `100% Up`) và `G7` (2 vòng thực nghiệm người dùng thật trên Production) **đã có dữ liệu**; các mục còn cần hoàn tất gồm xác nhận/ký GVHD cho `G1`/`G2` và bổ sung ảnh minh chứng `M5` vào `0.docs/testing/evidence/` nếu chưa lưu.

### Nợ đồng bộ định danh kỹ thuật cho đợt big-update (hậu tiểu luận / [KL])

Các vị trí dưới đây **cố ý chưa đổi tên** trong phiên `16/12/2026` để tránh breaking change OpenAPI/BFF proxy/771 unit + 59 E2E tests đã nghiệm thu 12/12 và giữ khớp 100% giữa sơ đồ kỹ thuật với mã nguồn (ghi nhận thành nợ kỹ thuật cho đợt big-update hậu tiểu luận `[KL]`):

1. **`0.docs`:** tên file `design/sequence/SD_05_XemBaoCaoLopHoc.xml`/`.png`; lifeline `ClassReport`; script `design/sequence/_tools/build_sd_20261211.py`; tham chiếu tên class `ClassReport` trong `CLAUDE.md` và `design/catengine/Luong_Hoat_Dong_CATEngine.md`.
2. **`backend`:** `ClassReportEntity` (`class-report.entity.ts` + comment dòng 6), `GenerateClassReportUseCase`, `GetClassErrorPatternsUseCase`, `ClassErrorPatternDto`, endpoint chính `/reports/class-distribution` (đã có alias `/reports/distribution`).
3. **`frontend`:** `ClassDistribution`, `ClassErrorPattern`, `getClassDistribution`, `getClassErrorPatterns`, whitelist `class-distribution` trong `proxy-policy.ts` và mock `handlers.ts`.

**Kế hoạch big-update (`[KL]` / hậu tiểu luận):** thực hiện đổi đồng bộ một lần trên cả 3 repo (`backend` + `openapi.json` → `frontend` → `0.docs` sơ đồ/tên file `SD_05`), bỏ `/reports/class-distribution` (giữ `/reports/distribution`), chạy lại toàn bộ unit/E2E tests và UAT Staging.

## Thay đổi thiết kế (nếu có) & lý do
- **Đổi cách gọi "báo cáo lớp" → "báo cáo thống kê" (`2026-12-16`):** hệ thống **không có thực thể `Class`**; màn S12 thực chất tổng hợp thống kê kết quả thi theo `ExamRound` hoặc toàn hệ thống (phân phối CEFR, chủ đề sai, xuất CSV). Đổi thuật ngữ hiển thị/tài liệu giúp đúng bản chất nghiệp vụ, tránh hiểu nhầm là báo cáo quản lý lớp; **không thay đổi schema, API, logic hay thuật toán** (giữ nguyên định danh kỹ thuật tiếng Anh để không breaking change).
- **Loại bỏ `farmnongviet` khỏi sơ đồ triển khai (`2026-12-16`):** đây là dự án ngoài hệ thống chạy cùng VPS, **không tham gia luồng xử lý của Adaptive Placement Test**; sơ đồ triển khai chỉ phản ánh các thành phần thuộc hệ thống nên đã xóa khối `dep-41` và gỡ tham chiếu trong tài liệu kế hoạch hiện hành.
- **Cập nhật đồng bộ ảnh PNG Use Case:** 2 ảnh `UC_Teacher.png`, `AdaptivePlacementTest.png` được chỉnh cục bộ đúng dòng chữ trong elip `UCGV07` để khớp `AdaptivePlacementTest.xml` (không thay đổi bố cục/hình vẽ); kiểm chứng `0` pixel sai khác ngoài vùng chữ.
- **Đồng bộ sơ đồ Component/Deployment khớp thực tế vận hành (`2026-12-16`):** thêm route group `(exam)` của frontend vào khối `UI Pages (App Router)` (đủ 5 route groups); thay giám sát `Better Stack` (`/api/v1/health`) bằng **`UptimeRobot` ping `GET /api/v1/ready` mỗi 5 phút qua Cloudflare HTTPS**; ghi rõ PostgreSQL Production có sao lưu pre-migrate `backup-postgres.sh`, Staging giữ `#70` không sao lưu tự động; xuất lại 2 ảnh PNG bằng `draw.io.exe`.

## Cập nhật AI Usage Log tuần này?
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` dòng ngày `2026-12-16` (Phạm Trần Thiên Đăng) cho mọi phần có AI hỗ trợ trong tuần này
- Tóm tắt phạm vi AI hỗ trợ tuần này: AI hỗ trợ rà soát/chuẩn hóa thuật ngữ trong tài liệu `0.docs` (`SRS .md/.docx`, `20261016_MoHinhHoaYeuCau.docx`, XML/PNG Use Case & Sequence Diagram, Component/Deployment, tài liệu thiết kế/kế hoạch/kiểm thử), chỉnh sửa nhãn 2 ảnh PNG Use Case bằng Pillow, loại bỏ khối `farmnongviet`, đồng bộ thuật ngữ giao diện Teacher trong `frontend` (`eb65334`), cập nhật `DECISIONS_LOG.md`/`AI_USAGE_LOG.md`, tách `Tuan-14.md`, khắc phục Audit vòng 1 (MINOR-1..MINOR-6) và gộp `origin/develop` giải quyết xung đột PR #48; thành viên tự kiểm chứng diff, review nội dung và chịu trách nhiệm chốt.

## Kế hoạch tuần tiếp theo
- Rà soát diff và mở PR vào `develop` → `main` khi thành viên xác nhận.
- Cập nhật báo cáo Google Docs theo bảng gợi ý: 6 vị trí chữ bắt buộc Nhóm A + 9 vị trí khuyến nghị Nhóm B + câu Mục 9.3 (dòng 2197) + thay ảnh Hình 3.5, 4.2, 4.6 + chụp lại Hình 5.5 (kiểm tra Hình 5.3) + rà soát/tạo lại Danh mục hình (sửa tên Hình 4.6 và lỗi lệch số).
- Ghi nhận nợ đồng bộ định danh kỹ thuật (`ClassReport` / `SD_05_XemBaoCaoLopHoc.*` / `/reports/class-distribution` trên `0.docs`, `backend`, `frontend`) vào kế hoạch big-update hậu tiểu luận `[KL]` — đổi đồng bộ một lần trên cả 3 repo và chạy lại toàn bộ unit/E2E tests + UAT Staging.
- Tiếp tục hoàn thiện các hạng mục gate còn lại: xác nhận/ký của GVHD cho `G1`/`G2`; bổ sung ảnh minh chứng `M5` (UptimeRobot `82,75` giờ, `100% Up`) vào `0.docs/testing/evidence/` nếu chưa lưu; đóng gói minh chứng `G7` (2 vòng thực nghiệm người dùng thật trên Production).

## Xác nhận
- Sinh viên: _____________ Ngày: _______
- GVHD (chữ ký/email xác nhận): _____________ Ngày: _______
