# CHƯƠNG 7. TRIỂN KHAI CI/CD VÀ VẬN HÀNH
Chương này trình bày pipeline tích hợp và triển khai liên tục, số liệu vận hành pipeline lấy từ lịch sử GitHub Actions, cách quản lý secret, phiên bản và quay lui, cùng hiện trạng giám sát sau triển khai. Phương án CI/CD được phân tích và chốt trong `plans/cicd/MO_TA_CI_CD_VA_DIEM_CHAN.md` và `process/PHUONG_AN_GIT_VA_CICD.md`.

## 7.1. PIPELINE CI/CD
Mỗi repo mã nguồn có ba workflow GitHub Actions: `pipeline.yml` (kiểm tra, đóng gói, triển khai), `codeql.yml` (phân tích bảo mật mã nguồn) và `devkit-checks.yml` (quy ước nhánh, commit, checklist, quét secret). Repo máy chủ có thêm `rollback.yml` để quay lui thủ công. Các chặng của pipeline được minh họa trong Hình 7.1 và mô tả trong Bảng 7.1.

FIG: thesis-report/assets/fig/h7_1_pipeline.png | Hình 7.1. Các chặng của pipeline CI/CD | 16

TABLE: Bảng 7.1. Các chặng của pipeline {w=2.8/3.2/6.6/3.4, font=10.5}
| Chặng | Kích hoạt | Nội dung chính | Điểm chặn |
| `devkit-checks` | Mọi PR | Tên nhánh và hướng hợp nhất; tiêu đề PR, commit theo Conventional Commits ≤ 72 ký tự; checklist PR; gitleaks | PR không được hợp nhất |
| `build-test` | PR, push `develop`/`main` | `npm ci`, migrate trên PostgreSQL thật; lint; jscpd ≤ 3%; `tsc`; Prettier; unit + coverage; E2E (BE) hoặc Playwright (FE); build; so khớp OpenAPI; phát hiện thay đổi phá vỡ API | Một bước lỗi là dừng |
| `security` | PR, push | gitleaks toàn lịch sử; `npm audit --omit=dev --audit-level=high`; review phụ thuộc trên PR | Lỗ hổng mức cao trở lên |
| `codeql` | PR, push, định kỳ | Phân tích luồng dữ liệu tìm lỗ hổng TypeScript | Cảnh báo bảo mật |
| `package` | Push hoặc chạy tay trên `develop`/`main`, sau khi `build-test` và `security` đạt | Build image Docker nhiều tầng, gắn thẻ `sha-<commit>`, đẩy lên GHCR | Build lỗi |
| `deploy-staging` | Chạy tay (`workflow_dispatch`) trên `develop` | SSH vào VPS, đồng bộ cấu hình, kéo image, chạy `deploy.sh` | Container không `healthy` thì tự quay về image cũ |
| `deploy-production` | Push vào `main` | Như Staging, có sao lưu CSDL trước migrate | Chưa dùng ở Tiểu luận |
NOTE: Nguồn: `.github/workflows/*.yml` tại `backend@44bd3d3`, `frontend@855b4e8`.

Việc triển khai Staging được kích hoạt tay thay vì tự động sau mỗi lần hợp nhất. Lý do là máy chủ 2 GB RAM dùng chung với một dự án khác, nên nhóm muốn chủ động thời điểm triển khai và tránh triển khai chồng nhau khi hai thành viên hợp nhất liên tiếp. Đánh đổi của lựa chọn này là thời gian từ commit đến Staging phụ thuộc vào thao tác của người, không đo tự động được.

## 7.2. SỐ LIỆU VẬN HÀNH PIPELINE
Số liệu trong Bảng 7.2 được lấy từ lịch sử chạy `pipeline.yml` bằng lệnh `gh run list` ngày 12/12/2026, tính từ lần chạy đầu tiên (29–30/10/2026). Thời lượng là trung vị các lần chạy thành công, đo từ lúc tạo đến lúc kết thúc run.

TABLE: Bảng 7.2. Số liệu vận hành pipeline {w=5.6/5.2/5.2, font=11}
| Chỉ số | backend | frontend |
| Tổng số lần chạy `pipeline` | 100 | 68 |
| Thành công / thất bại / hủy | 75 / 24 / 1 | 57 / 11 / 0 |
| Chạy trên PR: thành công / tổng | 39 / 60 | 28 / 36 |
| Chạy khi push `develop`: thành công / tổng | 28 / 30 | 22 / 23 |
| Lần triển khai Staging (chạy tay): thành công / tổng | 8 / 10 | 7 / 9 |
| Thời lượng trung vị khi chạy trên PR | 1,4 phút | 2,2 phút |
| Thời lượng trung vị khi push `develop` (kiểm tra + đóng gói) | 3,0 phút | 4,2 phút |
| Thời lượng trung vị một lần triển khai Staging | 3,7 phút | 3,9 phút |
| Run nghiệm thu (pipeline / codeql / deploy) | `48930929521` / `48930929553` / `48935275284` | `48931041064` / `48931041096` / `48935278751` |
NOTE: Nguồn: `gh run list --workflow pipeline.yml --json conclusion,event,createdAt,updatedAt`. Lần chạy thất bại trên PR phần lớn là lỗi kiểm thử hoặc lint được phát hiện trước khi hợp nhất, tức pipeline làm đúng vai trò chặn.

Tỉ lệ thất bại khi chạy trên PR khá cao (35% ở máy chủ, 22% ở giao diện), cho thấy pipeline thực sự chặn được lỗi trước khi hợp nhất. Ngược lại, tỉ lệ thành công trên nhánh `develop` đạt 93% và 96%. Thời gian một lần triển khai Staging khoảng 4 phút, gồm build image, đẩy GHCR, kéo về máy chủ, chạy migrate và chờ container `healthy`.

## 7.3. QUẢN LÝ SECRET, PHIÊN BẢN VÀ ROLLBACK
**Secret.** Không có secret nào trong mã nguồn; điều này được kiểm bằng gitleaks ở cả git hook cục bộ, `devkit-checks` và chặng `security`. Secret dùng cho triển khai (khóa SSH, địa chỉ máy chủ, cổng) được lưu trong GitHub Environments `staging`/`production`. Secret ứng dụng (chuỗi kết nối CSDL, khóa ký JWT, khóa Gemini, Groq, SMTP, khóa API EduZ, token Cloudflare Tunnel) nằm trong tệp `.env` trên máy chủ với quyền `600`. Repo chỉ có `deploy/.env.example` liệt kê tên biến, không có giá trị thật. Sau đợt kiểm toán `Q-02`, mã nguồn không còn giá trị mặc định cho khóa EduZ: thiếu cấu hình thì endpoint trả 503, sai khóa trả 401.

**Phiên bản.** Mỗi image được gắn thẻ theo mã commit (`backend:sha-44bd3d3`, `frontend:sha-855b4e8`), nên luôn biết chính xác mã nào đang chạy. Tệp `.env.images` trên máy chủ ghi image hiện hành của từng dịch vụ. Gói dùng chung `@apt/shared-types` được ghim theo thẻ Git `v3.1.0` thay vì nhánh, để hai repo không bị thay đổi ngầm.

**Quay lui (Rollback).** Có hai cơ chế. Thứ nhất, `deploy.sh` ghi lại image trước đó, đổi sang image mới và chờ container chuyển trạng thái `healthy`; nếu quá thời gian hoặc container `unhealthy`, script tự quay về image cũ. Thứ hai, workflow `rollback.yml` cho phép chọn môi trường và nhập đầy đủ tên image cần quay về. Đến ngày 12/12/2026, workflow `rollback.yml` chưa từng phải chạy trên Staging, nên cơ chế quay lui thủ công mới được kiểm ở mức đọc mã, chưa có minh chứng chạy thật.

PLACEHOLDER: CẦN BỔ SUNG MINH CHỨNG THẬT – một lần chạy thử rollback.yml trên Staging (mã run, ảnh log) để chứng minh quay lui hoạt động

## 7.4. GIÁM SÁT SAU TRIỂN KHAI
Máy chủ cung cấp hai endpoint kiểm tra: `/api/v1/health` (tiến trình còn sống) và `/api/v1/ready` (kết nối được PostgreSQL và Redis). Docker Compose dùng các endpoint này làm `healthcheck`; `deploy.sh` dựa vào đó để quyết định giữ image mới hay quay lui. Tại lần nghiệm thu, `/api/v1/health` trả 200 trong 0,43 s và `/api/v1/ready` trả 200 trong 0,25 s, báo `db up`, `redis up`. Lỗi ứng dụng được ghi qua `Logger` của NestJS, không ghi mật khẩu, OTP hay token; lỗi gọi AI được ghi riêng để đối chiếu chi phí.

Chỉ số M5 (uptime ≥ 99% trong cửa sổ 72 giờ) **chưa đạt yêu cầu đo**. Đợt đo ngày 30/11/2026 dùng probe 5 phút chỉ kéo dài 22,17 giờ, ít hơn cửa sổ 72 giờ đã cam kết. Đến ngày viết báo cáo, nhóm chưa bật giám sát liên tục 72 giờ. Kế hoạch là bật UptimeRobot hoặc Better Stack, probe 5 phút vào `/api/v1/ready`, trong cửa sổ bao trùm buổi thi thử hoặc buổi bảo vệ, rồi xuất báo cáo. M5 vì vậy được báo cáo là đạt một phần.

PLACEHOLDER: CẦN BỔ SUNG MINH CHỨNG THẬT – báo cáo uptime 72 giờ liên tục của Staging (M5)
