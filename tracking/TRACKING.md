# Dashboard tracking — cập nhật hàng tuần

> Ngưỡng lấy từ Mục 5 (Bộ metric đo lường) của rubric. Cập nhật cột "Hiện tại" mỗi tuần khi có số liệu mới (thủ công hoặc nhờ Claude Code cập nhật khi được hỏi "cập nhật tracking").

Lần cập nhật gần nhất: 2026-12-11 (Tuần 13) — `T-W4-04`/Gate `G8`. Chỉ ghi số liệu đã có nguồn trong repo; mục chưa đo để `N/A`/"chưa đo" (quy tắc 6 `CLAUDE.md`).

## TC1 — Tính thực tiễn

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| Số bên liên quan đã khảo sát/phỏng vấn | ≥1 | ≥2 | ≥3 (hoặc ≥30 phiếu) | Chưa có minh chứng khảo sát lưu trong `0.docs` (cần bổ sung dữ liệu phiếu và kết quả) |
| Số giải pháp hiện có đã so sánh | ≥1 | ≥2 | ≥3 | 4 (`requirements/SO_SANH_GIAI_PHAP_HIEN_CO.md`, PR `0.docs#34`) |
| Số KPI định lượng đã chốt (Bước 3) | 1 | ≥3 | ≥5 | 11 KPI `M1–M11` đã soạn trong `COMMITMENT_BASELINE.md` §4; **chưa ký GVHD** (Gate `G1`) |

## TC2.1 — Phân tích & thiết kế

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| Tỉ lệ user story có acceptance criteria | ≥50% | ≥80% | 100% | chưa lập bảng US |
| Số loại sơ đồ thiết kế | ≥2 | ≥3 | ≥4 | 4 (class + module breakdown + Use Case + Sequence [5 luồng], hoàn chỉnh 2026-09-25); thiếu Deployment. Cập nhật 16/10: Class Diagram (draw.io bản gọn ~41 lớp, puml/mmd 47 lớp) và đặc tả UC (30 bảng) theo v3.0; Cập nhật 11/12: 5 loại — Use Case, Class, 15 Sequence (`SD_01–SD_15`, đồng bộ Q-01..Q-06/DC-46/DG-05/DEF-028), Component và Deployment (`design/component-deployment/`) |
| Số NFR định lượng | ≥1 | ≥3 | ≥5 | 5+ (đã đủ, xem SRS Mục XV) |
| Tỉ lệ sơ đồ khớp mã nguồn (đối chiếu ngẫu nhiên) | ≥60% | ≥80% | 100% | N/A (có mã khởi tạo nhưng còn theo mô hình cũ, chưa đối chiếu) |

## TC2.2 — Hoàn thiện sản phẩm

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| Tỉ lệ chức năng cốt lõi hoạt động | ≥70% | ≥85% | 100% | N/A — chưa nghiệm thu trên Staging (`T-W3-06`) |
| Số lỗi chặn khi demo | ≤2 | ≤1 | 0 | N/A |
| Môi trường đang chạy | Local | Staging công khai | Production có người dùng thật | Local; Staging (Cloudflare Tunnel) chờ deploy `develop` mới nhất và nghiệm thu (`T-W3-06`) |
| Tỉ lệ khối lượng vs cam kết Bước 3 | ≥70% | ≥90% | ≥100% | N/A (chưa chốt cam kết) |

## TC2.3 — Làm chủ AI

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| AI Usage Log | Có, sơ lược | Đủ các mục | Đủ + đối chiếu commit | Đủ các mục; 379 dòng nhật ký (09/09 → 11/12), đã hợp nhất log máy Phương (`ISS-006`); nhiều dòng còn thiếu tên thành viên và Commit SHA (Gate `G4`) |
| Tỉ lệ vị trí AI-code giải thích đúng (vấn đáp thử) | ≥60% | ≥80% | 100% | chưa đo |
| Số lỗi AI đã phát hiện & sửa | ≥1 | ≥3 | ≥5 kèm phân tích | 29 dòng trong bảng "Lỗi/ảo giác" của `AI_USAGE_LOG.md` (một số nguyên nhân là suy luận cần thành viên xác nhận) |

## TC2.4 — Chất lượng mã nguồn

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| Lỗi lint / 1000 dòng | ≤20 | ≤5 | 0 | BE: 0 oxlint error / 0 warning (`backend#27` `9b22cfe`; nhánh hậu kiểm 11/12 `oxlint` exit 0); FE: `eslint` 0 error / 2 warning `no-page-custom-font` (đo 11/12 trên nhánh hậu kiểm, chưa merge) |
| Issue Blocker/Critical | ≤5 | ≤2 | 0 | N/A |
| Trùng lặp mã | ≤10% | ≤5% | ≤3% | N/A |
| Tỉ lệ tuần có commit | ≥50% | ≥75% | ≥90% | Chưa tính tỉ lệ. `backend`, `frontend`, `0.docs`, `shared-types` đều là repo Git trên GitHub `AdaptivePlacementTestSystem` (nhánh `develop`) — bản ghi cũ "chưa `git init`" đã lỗi thời |
| Tỉ lệ PR có review | ≥30% | ≥60% | ≥90% | N/A |
| Secret lộ | ≤2 | ≤1 | 0 | N/A |

## TC2.5 — Kiểm thử

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| Coverage module core | ≥30% | ≥50% | ≥70% | Đợt `T-W0-03`: `auth` 92,81% lines / 87,95% branches; `test-session` 96,71% lines / 80,27% branches (đo trước khi merge trọn bộ; lấy số artifact CI mới nhất khi sửa `ISS-010`) |
| Tỉ lệ test tự động hóa | ≥20% | ≥50% | ≥70% | N/A |
| Tỉ lệ test pass (CI cuối) | ≥80% | ≥95% | 100% | Unit: BE 738/738 (`backend#27`), FE 378/378 (`frontend#21`); đo local 11/12 trên nhánh hậu kiểm (chưa merge, không phải CI): BE 757/757, FE 380/380; e2e chưa chạy (Docker tắt); bộ 101 TC thủ công: 7 TC hồi quy còn `Not executed` |
| Defect Critical/Blocker còn tồn | ≤3 | ≤1 | 0 | 0 (`testing/DEFECT_LOG.md`: 11 defect, 11 `Fixed`, 0 `Verified` — chờ re-test Staging) |
| Số tầng kiểm thử | ≥1 | ≥2 | ≥4 | 0 |

## TC2.6 — CI/CD

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| Số chặng pipeline | ≥2 | ≥4 | ≥6 | 0 |
| Build xanh | ≥60% | ≥80% | ≥90% | N/A |
| Số lần deploy tự động | ≥1 | ≥5 | ≥10 | 0 |
| Thời gian commit→staging | ≤60' | ≤30' | ≤15' | N/A |

## Quy trình thực hiện (điều kiện dự bảo vệ — không phải TC nhưng là gate)

> Chi tiết cách viết/xác nhận báo cáo tuần: xem `tracking/HUONG_DAN_BAO_CAO_TUAN.md`.

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| Tần suất báo cáo tiến độ (số lần báo cáo có xác nhận GVHD ÷ số tuần) | ≥0,5 lần/tuần | ≥0,8 lần/tuần | ≥1,0 lần/tuần | Có `weekly-log/Tuan-01` → `Tuan-13`; chưa có xác nhận GVHD lưu trong repo → chưa tính được tần suất hợp lệ (Gate `G2`) |
| Chốt sản phẩm cuối + metric trước mốc 50% thời gian | — | — | Điều kiện bắt buộc (gate G1) | ⬜ chưa ký |

## TC2.7 — Thực nghiệm người dùng

| Metric | Mức 3 | Mức 4 | Mức 5 | Hiện tại |
|---|---|---|---|---|
| Số người dùng thật | ≥3 | ≥5 | ≥10 | 0 |
| Task success rate | ≥60% | ≥80% | ≥90% | N/A |
| SUS score | ≥55 | ≥68 | ≥80 | N/A |
| Vòng cải tiến có đo lại trước-sau | 0 | ≥1 (chưa đo lại) | ≥1 có so sánh | 0 |


### Kết quả kiểm thử local 28/11/2026

BE nhánh `feat/admin-ai-review` `9c9f59d`: 411/411 unit, E2E tuần tự 58/58; Lines/Branch theo module: cat-engine 86,02/61,67%; test-session 56,88/34,56%; exam-round 41,15/36,87%; item-generation 59,87/54,61%; auth 52,40/37,24%; user-admin 98,16/91,89%; user-import 89,54/75,76%; reporting 62,18/41,67%. FE `3b8f667`: 292/292 unit; Lines 65,25%, Branch 59,06%. Đây là số đo local, không thay cho CI; FE kiểm tra kiểu API chưa đạt.

### Kết quả kiểm thử local 02/12/2026 (sau W1 & W3 Admin)

BE nhánh `fix/admin-gemini-model` (chưa commit sau `@976038a`): **94/94 file, 497/497 unit tests PASS**; tổng Lines **69,13%** / Statements **67,92%** / Branches **56,31%** (`lint` 0 lỗi, `typecheck` 0 lỗi). Lines theo module: `user-admin` **98,2%**, `reporting` **91,9%**, `mail` **91,2%**, `user-import` **89,0%**, `cat-engine` **86,0%**, `llm-gateway` **83,0%**, `exam-round` **77,7%** (tăng từ 40,2%), `item-generation` **73,0%** (tăng từ 63,9%), `item-bank` 66,9%, `test-session` 59,4%, `auth` 50,3%. Số đo local, chờ chạy CI sau khi commit/PR.

### Bộ test case và defect (cập nhật 11/12/2026)

`testing/cases/*.yaml`: **101 TC** (Admin 35, Auth 13, Student 28, Teacher 25) → `testing/output/TLCN_TestCases.xlsx` (thay cho số 93/94 cũ). `testing/DEFECT_LOG.md`: 11 defect `DEF-001..003`, `DEF-021..026`, `DEF-028`, `DEF-029` đều `Fixed`, chờ re-test trên Staging để chuyển `Verified`.
