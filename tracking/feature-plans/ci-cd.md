# Kế hoạch triển khai: CI/CD và triển khai staging

- Slug: `ci-cd`
- F-ID / mô tả: hạ tầng kỹ thuật (không thuộc F-ID SRS); phục vụ rubric TC2.4 (phần CI), TC2.5 (phần CI), TC2.6, G6, G8
- Phạm vi: ☑ Tiểu luận (TL)  ☐ Đặc tả Khóa luận (KL)
- Ngày tạo kế hoạch: 2026-10-09
- Người phụ trách: _(chưa điền)_
- Tuần thực hiện (link): `tracking/weekly-log/Tuan-04.md` _(chưa tồn tại)_
- Tài liệu chi tiết: `Tuan4/KE_HOACH_CI_CD_VA_TRIEN_KHAI.md` (72 task) và `Tuan4/TRACKING_CI_CD_VA_TRIEN_KHAI.md`. File này là bản tóm tắt theo mẫu dự án.

## 1. Tham chiếu bắt buộc

- Rubric: TC2.4 (Mức 5: 0 lỗi lint, 0 Blocker/Critical, trùng lặp ≤ 3%, ≥ 90% tuần có commit, ≥ 90% PR có review, 0 secret, README + sơ đồ triển khai + nợ kỹ thuật), TC2.5 (100% test pass ở run CI cuối, coverage ≥ 70%, ≥ 4 tầng), TC2.6 (≥ 6 chặng, xanh ≥ 90%, ≥ 10 deploy tự động trải đều, commit→staging ≤ 15 phút, secret qua nền tảng, phiên bản + rollback, health + log tập trung + cảnh báo), G6, G8, TC3 (demo trên môi trường đã triển khai).
- SRS: Mục III (Docker + Nginx), XI, XV.3 (TLS), XV.2 (độ tin cậy).
- Quyết định liên quan: #34, #36, #37, #39, #50, #65–#70.
- Kế hoạch liên quan: `ke-hoach-tao-repo.md` (repo + devkit), kế hoạch BE (P1, P2, P7, P8), kế hoạch FE (FE9.3).

## 2. Thiết kế dự kiến

- Mỗi repo (`backend`, `frontend`) một pipeline GitHub Actions: build → lint/typecheck → test → bảo mật (gitleaks, npm audit, dependency-review, CodeQL, SonarCloud) → đóng gói Docker (GHCR) → deploy staging qua SSH → smoke test. `docs` chỉ có check devkit.
- Một môi trường staging trên server của nhóm (Docker Compose + Nginx + HTTPS sslip.io), tự động từ `develop`; `main` gắn tag + Release.
- Điểm mở rộng/bảo trì: tên miền qua biến `STAGING_DOMAIN`; job deploy có điều kiện `DEPLOY_ENABLED`; image gắn tag theo commit; migration chỉ thêm.
- Rủi ro đã lường: tỉ lệ tuần có commit thấp vì git bắt đầu muộn; build xanh bị kéo xuống bởi run đỏ ban đầu; server 2 GB thiếu RAM; cookie `Secure` cần HTTPS; lộ secret vì backend chưa có `.gitignore`; quên đóng băng `main` trước bảo vệ.

## 3. Câu hỏi cần chốt & Quyết định

| # | Câu hỏi | Phương án & đánh đổi | Quyết định | Lý do chọn | Ngày chốt | Đã nhắc ở báo cáo tuần nào |
|---|---|---|---|---|---|---|
| 1 | Nơi chạy, cách deploy, số môi trường, vị trí DB | Xem `DECISIONS_LOG` #65 | Server hiện có; Actions→GHCR→SSH; một staging; Postgres container | Giữ stack SRS | 2026-10-09 | _(chưa)_ |
| 2 | HTTPS | #66 | sslip.io, đổi tên miền sau | Không cần mua tên miền | 2026-10-09 | _(chưa)_ |
| 3 | Phân tích tĩnh | #67 | SonarCloud + CodeQL | Dashboard trực quan (khác ★) | 2026-10-09 | _(chưa)_ |
| 4 | Required checks, rollback, migration | #68 | Lint/typecheck/test/build/bảo mật; deploy lại tag cũ; migration chỉ thêm | Giữ tỉ lệ xanh | 2026-10-09 | _(chưa)_ |
| 5 | Log + cảnh báo | #69 | Monitor ngoài + log hosted | Nhẹ RAM | 2026-10-09 | _(chưa)_ |
| 6 | Sao lưu DB | #70 | Không sao lưu | Giảm việc (khác ★) | 2026-10-09 | _(chưa)_ |

Chưa hỏi, đang dùng mặc định ★: Q-CD8 (registry GHCR), Q-CD2b (compose đặt ở `backend/deploy/`).

## 4. Kế hoạch test

- Kiểm workflow: `actionlint` cục bộ, thử trên nhánh `chore/ci-*`.
- Diễn tập vi phạm: PR có secret giả, sai tên nhánh, làm hỏng test ⇒ phải bị chặn (CD8.5).
- Diễn tập rollback và smoke test hỏng (CD6.4–CD6.6).
- Đo thật: tỉ lệ run xanh, số deploy, thời gian commit→staging (CD8.1, CD8.3) — không ghi số bịa.

## 5. Trạng thái

- [x] Đang lên kế hoạch (Mục 1–3 đã điền; còn chờ xác minh server CD0.3 và hỏi GVHD CD0.2)
- [ ] Đang code
- [ ] Test pass
- [ ] Đã merge — commit/PR:
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` _(cần dòng bổ sung cho phiên thực thi CD0)_
- [ ] Đã nhắc trong `tracking/weekly-log/Tuan-XX.md` tương ứng (bắt buộc: Mục 3 có quyết định, đặc biệt #67 và #70 khác khuyến nghị)
