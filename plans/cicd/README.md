# Thư mục CI/CD — mục lục

> Thư mục này **không chứa mã chạy thật**; nó chỉ trỏ tới nơi mọi thứ nằm và giúp bạn kiểm tra nhanh. Bản gốc của từng file ở các repo bên dưới.

> **Cập nhật hiện trạng (12/12/2026):** Cấu trúc triển khai thực tế tại `backend/.github/workflows/pipeline.yml`, `frontend/.github/workflows/pipeline.yml`, `backend/deploy/docker-compose.yml` và `backend/deploy/deploy.sh` sử dụng **Cloudflare Tunnel (`cloudflared`)** (không còn Nginx `:8443` hay `vector`, không publish port ra host). `deploy-staging` chạy thủ công qua `workflow_dispatch` trên `develop`; `deploy-production` chạy khi `push` lên `main`; smoke timeout là **60s** (`19` migrations trong `backend/prisma/migrations/`).

## 1. Mọi thứ nằm ở đâu

| Thứ | Vị trí |
|---|---|
| **Mô tả CI/CD và các điểm chặn** | `0.docs/plans/cicd/MO_TA_CI_CD_VA_DIEM_CHAN.md` |
| Pipeline CI/CD backend | `backend/.github/workflows/pipeline.yml`, `rollback.yml` |
| Pipeline CI/CD frontend | `frontend/.github/workflows/pipeline.yml`, `rollback.yml` |
| Dockerfile | `backend/Dockerfile`, `frontend/Dockerfile` |
| Cấu hình deploy (compose, tunnel, deploy) | `backend/deploy/` (`docker-compose.yml`, `deploy.sh`, `backup-postgres.sh`, `staging-ctl.sh`, `.env.example`) |
| Endpoint health | BE: `src/modules/health/` (`/api/v1/health`, `/api/v1/ready`); FE: `src/app/api/health/` |
| Đo trùng lặp | `.jscpd.json` + `npm run dup` (mỗi repo) |
| SonarCloud (tùy chọn) | `sonar-project.properties` (mỗi repo) |
| Quy ước mã, nợ kỹ thuật | `CODING_CONVENTION.md`, `TECH_DEBT.md` (mỗi repo) |
| Đo số liệu từ GitHub | `backend/scripts/ci-metrics.sh` |
| Hướng dẫn A–Z | `0.docs/plans/cicd/README.md` & `MO_TA_CI_CD_VA_DIEM_CHAN.md` |
| Quyết định | `0.docs/tracking/DECISIONS_LOG.md` (#65–#74 và #79–#81) |

## 2. Kiểm tra nhanh ở máy

```bash
bash /d/TLCN/CI-CD/verify-local.sh
```

Chạy lint, đo trùng lặp, build, test + coverage, kiểm lỗ hổng thư viện, `prisma validate`, kiểm compose, `actionlint` (nếu cài). In bảng tổng kết ĐẠT / KHÔNG ĐẠT / BỎ QUA. Mục BỎ QUA **không** được tính là đạt.

Quét secret (gitleaks) cần làm đúng phần **sẽ commit**: sau khi `git add`, chạy `gitleaks detect --source .`; hoặc quét bản sao đã loại `.env`, `node_modules`, `dist`.

## 3. Thứ tự đưa lên GitHub (khi sẵn sàng)

1. Quét gitleaks → `git init -b main` → cài devkit → commit khởi tạo tối thiểu → `git branch develop` → push `main`/`develop` (`DEVKIT_BOOTSTRAP=1`).
2. Đưa mã vào bằng Pull Request (`feat/...` → `develop`), người còn lại review.
3. Sau khi workflow `devkit-checks` đã chạy một lần, chạy `apply-rulesets.sh`.
4. Trên GitHub thêm Environment `staging` + Secrets (`STAGING_HOST`, `STAGING_USER`, `STAGING_SSH_KEY`, `STAGING_KNOWN_HOSTS`), Variable `STAGING_DOMAIN`, và Secret `SONAR_TOKEN` (cấp repo).
5. Deploy **backend trước** (nó chép compose/nginx/vector/deploy.sh lên server), rồi frontend.

## 4. Trạng thái (cập nhật 2026-10-10)

| Hạng mục | Tình trạng |
|---|---|
| Server (Docker, user `deploy`, tên miền, chứng chỉ HTTPS) | Xong, đã kiểm |
| `docker build` backend, frontend | **Đã chạy thật, thành công** (BE 847 MB, FE 296 MB) |
| Chạy stack (Postgres, Redis, backend, frontend) bằng Docker ở máy | Chạy, health `healthy`; kịch bản tắt/bật Redis và Postgres: `/ready` báo 503 rồi tự về 200 |
| Stack & Cloudflare Tunnel (`cloudflared`) | Dùng chung `backend/deploy/docker-compose.yml` cho Staging & Production; không Nginx `:8443`, không `vector` |
| Migration cơ sở dữ liệu | Đã có **`19` migrations** trong `backend/prisma/migrations/` |
| Deploy lên Staging / Production | Staging kích hoạt bằng `workflow_dispatch` (`develop`); Production tự động khi `push` `main` |

## 5. Minh chứng cần chụp (TC2.4, TC2.5, TC2.6, TC3)

- Đồ thị pipeline đủ chặng xanh; lịch sử run (tab Actions); mục Deployments.
- Dashboard SonarCloud (nếu dùng): issue, trùng lặp, coverage, Quality Gate.
- Báo cáo `jscpd` HTML (artifact), báo cáo coverage, báo cáo gitleaks.
- Cấu hình monitor Better Stack + **email cảnh báo thật** (tắt frontend có chủ đích) + trang Logs có dòng log của một request.
- Thử rollback một lần (ảnh log workflow `rollback`).
- Số đo từ `ci-metrics.sh` (tỉ lệ xanh, số deploy, thời gian). Chưa đo ⇒ ghi "N/A".
