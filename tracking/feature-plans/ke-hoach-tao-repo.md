# Kế hoạch triển khai: Tạo GitHub Organization và 3 repo đạt chuẩn rubric TC2.4 Mức 5

- Slug: `ke-hoach-tao-repo`
- F-ID hoặc mô tả vấn đề: hạ tầng quản lý mã nguồn (không thuộc F-ID nào trong SRS); phục vụ rubric TC2.4, TC2.6, G8
- Phạm vi: ☑ Tiểu luận (TL)  ☐ Đặc tả Khóa luận (KL)
- Ngày tạo kế hoạch: 2026-10-02
- Người phụ trách: (điền tên)
- Tuần thực hiện (link): `tracking/weekly-log/Tuan-03.md`

## 1. Tham chiếu bắt buộc

- Rubric TC2.4 Mức 5 (5 điều kiện, xem bảng Mục 2), TC2.6 Mức 5, G8 (repo phải cấp quyền cho hội đồng)
- Quyết định: #34 (tách 3 repo, Free + public), #35 (cây thư mục docs), #36 (devkit, mô hình nhánh)
- Công cụ: `devkit/README.md`; quy ước: `tracking/GIT_CONVENTIONS.md`

## 2. Đối chiếu TC2.4 Mức 5 với việc cần làm

| Điều kiện Mức 5 | Việc cần làm | Công cụ / bằng chứng | Trạng thái |
|---|---|---|---|
| Mã phân lớp, đặt tên nhất quán, theo coding convention đã công bố; 0 lỗi lint | Viết `CODING_CONVENTION.md` và công bố; ESLint + Prettier ở backend và frontend; CI fail nếu còn lỗi | ESLint, job `lint` trong CI | ⬜ (chưa có code) |
| Phân tích tĩnh: 0 Blocker/Critical; trùng lặp ≤ 3% | Bật CodeQL; SonarCloud (miễn phí cho repo public) hoặc `jscpd` đo trùng lặp | Báo cáo Sonar/CodeQL (minh chứng #7) | ⬜ |
| ≥90% tuần có commit; ≥90% thay đổi qua PR có review; commit message có nghĩa | Hook + CI + ruleset của devkit; review chéo 100% | Lịch sử Git, lịch sử PR | ⬜ Xem Mục 3 (rủi ro số tuần) |
| 0 secret lộ; cấu hình tách bằng biến môi trường | gitleaks ở hook và CI; `.env.example`; `ConfigService`; secret qua GitHub Secrets/Environments | Báo cáo gitleaks (minh chứng #7) | ⬜ |
| README, hướng dẫn cài đặt, sơ đồ triển khai; danh mục nợ kỹ thuật kèm kế hoạch xử lý | README mỗi repo; sơ đồ triển khai (Nginx, NestJS, Next.js, PostgreSQL, Redis, sidecar calibration); `TECH_DEBT.md` hoặc label `tech-debt` có kế hoạch | Tệp trong repo | ⬜ (hiện chưa có sơ đồ triển khai, chưa có `TECH_DEBT.md`) |

## 3. Rủi ro cần nói thẳng

1. **Số tuần có commit.** Repo chỉ có từ Tuần 3 (hiện chưa có git). Nếu mẫu số là cả 12 tuần, tối đa 10/12 = 83% (Mức 4). Mức 5 cần ≥11/12. Phải hỏi GVHD cách Khoa đếm (từ ngày tạo repo hay từ ngày bắt đầu đồ án). **Không được tạo commit lùi ngày** (`GIT_AUTHOR_DATE`): rubric xử lý như làm giả minh chứng (V4, điểm toàn đồ án = 0). Cách đúng: commit với ngày thật và giải trình.
2. **Tỉ lệ PR.** Lần push khởi tạo `main` và `develop` là ngoại lệ không qua PR. Giữ commit khởi tạo tối thiểu (README, `.gitignore`, devkit), còn nội dung docs đưa vào bằng PR để có review thật.
3. **Review chéo với 2 người.** Một người vắng thì PR kẹt. Cần quy ước xử lý, vì ruleset không cho admin bypass.
4. **Repo public.** Nội dung docs phải duyệt và che trước (Quyết định #36, việc 3). Nội dung CLOTH chưa rõ giấy phép không đưa vào (Quyết định #26).

## 4. Các bước thực hiện (theo thứ tự)

| # | Bước | Ai | Điều kiện |
|---|---|---|---|
| 1 | Hỏi GVHD: cách đếm tuần có commit; có cần LICENSE; có cho public docs không | Cả nhóm | Trước khi tạo repo |
| 2 | Chốt tên Organization và tên 3 repo (xem Mục 5) | Cả nhóm | |
| 3 | Duyệt và che thông tin trong docs (danh sách dòng nghi ngờ do AI xuất, người duyệt) | Người phụ trách | Trước khi public docs |
| 4 | Tạo Org: bật 2FA bắt buộc, base permission Read, mời bạn còn lại làm Owner, mời GVHD quyền Read | Owner | |
| 5 | Tạo 3 repo; `git init -b main`; chạy `devkit/install.sh`; commit khởi tạo tối thiểu | Owner | Cài gitleaks trước |
| 6 | `git branch develop`; `DEVKIT_BOOTSTRAP=1 git push -u origin main develop` | Owner | Trước khi áp ruleset |
| 7 | Đưa nội dung docs vào qua PR: `docs/nhap-tai-lieu-ban-dau` → `develop`; bạn còn lại review | Cả nhóm | Có workflow đã chạy |
| 8 | Xác nhận workflow `devkit-checks` đã chạy, rồi chạy `devkit/apply-rulesets.sh <owner>/<repo>` | Owner | Admin, `gh auth login` |
| 9 | Bật secret scanning, push protection, Dependabot, CodeQL; đặt `GITHUB_TOKEN` read-only | Owner | |
| 10 | Tạo labels `tech-debt`, `ai-generated`, `cat-engine`; thêm `TECH_DEBT.md` | Cả nhóm | |
| 11 | Khi có code: thêm `lint`, `test`, `build`, `codeql` vào required checks; viết `CODING_CONVENTION.md` | Cả nhóm | |
| 12 | Cập nhật `CLAUDE.md` và skill `rubric-tracker` sang đường dẫn mới; ghi `TRACKING.md` các số đo thật (không bịa) | Người phụ trách | Sau bước 7 |

## 5. Câu hỏi cần chốt

| # | Câu hỏi | Phương án | Quyết định | Lý do | Ngày chốt |
|---|---|---|---|---|---|
| 1 | Tên Organization và 3 repo | (chưa đề xuất; nhóm tự đặt) | ⏳ | | |
| 2 | Công cụ đo trùng lặp và phân tích tĩnh | (A) SonarCloud. (B) CodeQL + `jscpd`. (C) Cả hai | ⏳ | | |
| 3 | LICENSE cho repo public | (A) MIT. (B) Không license. (C) Hỏi GVHD | ⏳ | | |
| 4 | Quy ước khi một người vắng và PR chờ review | (A) Chờ. (B) Cho phép bypass có ghi nhận. (C) Mời giảng viên review | ⏳ | | |
| 5 | Cách đếm "tuần có commit" | Hỏi GVHD, không tự suy diễn | ⏳ | | |

## 6. Kế hoạch test

- `bash devkit/tests/test-hooks.sh` (22 ca, đã đạt trên repo tạm).
- Sau bước 7: tạo PR thử vi phạm (tên nhánh sai, commit `update`, checklist chưa tick, file `.env`) để kiểm tra CI thật sự chặn. Chưa làm.

## 7. Trạng thái

⬜ Chưa tạo Organization, chưa tạo repo, chưa `git init`. Devkit đã dựng và test cục bộ.
