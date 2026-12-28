# Hướng dẫn Codex & AI Agents — Adaptive Placement Test (`2026-12-28`)

Áp dụng trong workspace tổ chức **`AdaptivePlacementTestSystem/`** gồm 4 repo Git: `0.docs`, `backend`, `frontend` và `shared-types` (`v3.1.0`). Đây là bản chỉ dẫn và bản đồ tra cứu nhanh; không thay thế SRS, quyết định đã chốt, mã hiện hành hay chỉ dẫn ưu tiên cao hơn. Trước mỗi nhiệm vụ, đọc thêm `AGENTS.md`/`CLAUDE.md` trong repo con có liên quan và tôn trọng thay đổi hiện có của người dùng.

## Nguồn sự thật và cách kiểm chứng

1. Đọc `0.docs/CLAUDE.md`, `0.docs/process/HUONG_DAN_RUBRIC_VA_TRACKING.md`, và `0.docs/tracking/DECISIONS_LOG.md`. Hệ thống tracking vận hành chính thức ngay tại `0.docs/tracking/` (đã bỏ Quyết định #37 từ 09/12/2026).
2. Tra yêu cầu và thiết kế chuẩn trong `0.docs/requirements/SRS_TLCN_v3.0.md` (và `.docx`), `0.docs/requirements/20261016_MoHinhHoaYeuCau.docx`, `0.docs/design/`, `0.docs/plans/` và `0.docs/decisions/`. Tài liệu trong `0.docs/drafts/` là bản nháp chưa chốt; các thư mục `_ARCHIVE_20261211/`, `_ARCHIVE_20261212/` là bản lưu lịch sử, không chỉnh sửa.
3. Đọc mã nguồn, migration, test, cấu hình và trạng thái Git thực tế trước khi khẳng định chức năng hoạt động. Khi các nguồn lệch nhau, nêu rõ nguồn và thời điểm xác minh; không tự quyết định thay đổi thiết kế để xóa mâu thuẫn.

## Rubric và kỷ luật dự án

- Mọi đề xuất và đánh giá phải liên hệ tiêu chí, gate và minh chứng trong `0.docs/process/` và `0.docs/tracking/`. Số liệu chưa đo ghi `N/A` / `chưa đo`, tuyệt đối không bịa KPI, kết quả test hay xác nhận.
- **Gate G1 (`0.docs/tracking/COMMITMENT_BASELINE.md` & `20261212_CAM_KET_SAN_PHAM_VA_METRIC.md`):** bản cam kết **v2.1** (5 phân hệ, 5 cam kết `C1–C5`, 11 metric `M1–M11`; hai thành viên đồng thuận ngày `12/12/2026`) đã được GVHD `TS. Mai Anh Thơ` xác nhận & khóa trực tuyến ngày `17/12/2026` trên cổng `projects-fit.hcmute.edu.vn` (Đề tài 314 — `"Đủ điều kiện chấm"`); kết quả nghiệm thu cuối cập nhật tại bản **v2.4** (`28/12/2026`, `16/16 PASS`); Gate `G2` `15/15` tuần đã duyệt (Tuần 15 `27/12/2026`); `G7` hoàn tất 2 vòng (`N=10`); `M5` UptimeRobot Production `73,60h` `100% Up` (Staging `82,75h` `100% Up`).
- **Ghi `0.docs/tracking/AI_USAGE_LOG.md`** sau mỗi lần AI sinh/sửa code hoặc tài liệu có ý nghĩa (TC2.3), trừ khi người dùng chỉ thị giữ nguyên trong một phiên cụ thể.
- **Trước tính năng/refactor/bugfix không tầm thường:** tạo/cập nhật feature plan trong `0.docs/tracking/feature-plans/` theo `PROMPT_TEMPLATE_FEATURE.md`. Khi quyết định chưa rõ có tác động kiến trúc, schema, khả năng mở rộng/bảo trì mà SRS/Class Diagram chưa quy định rõ: dừng lại, nêu ≥ 2 phương án kèm trade-off để người dùng chốt.
- **Đồng bộ tài liệu & quy ước ngôn ngữ:** Diagram giữ **tiếng Anh**; đặc tả SRS/UC/tracking giữ **tiếng Việt**. Khi chốt thay đổi phạm vi/API/schema/thuật toán/UI, đồng bộ đầy đủ SRS, UC, sơ đồ, UI, kế hoạch, `DECISIONS_LOG.md` và weekly-log.

## Bản đồ hệ thống (`AdaptivePlacementTestSystem/`, cập nhật 28/12/2026)

- Hệ thống kiểm tra xếp lớp tiếng Anh thích ứng **CAT–Rasch (1PL)**, ánh xạ năng lực sang CEFR (`Pre-A1` → `C1+`) và xuất `LanguageProfile` JSON v1 cho EduZ. Phạm vi Tiểu luận (5 phân hệ, đơn trường `DC-19`, 3 vai trò tài khoản `STUDENT`/`TEACHER`/`ADMIN`, 2 kỹ năng `VOCABULARY`/`GRAMMAR`); `Writing`, EduZ SSO, multi-tenant, calibration offline, `BullMQ`, Nginx Production, `/auth/refresh` & `/auth/logout` phía server và các mục `[KL]` không tự triển khai.
- **`AdaptivePlacementTestSystem/shared-types/` (`@apt/shared-types`, tag `v3.1.0`):** enum và `ErrorCode`/`ApiError` dùng chung giữa BE và FE qua Git tag `git+https://github.com/AdaptivePlacementTestSystem/shared-types.git#v3.1.0` (`main@9d8c316`, tag `02962bd`).
- **`AdaptivePlacementTestSystem/backend/`:** NestJS + Clean Architecture + Prisma/PostgreSQL (**19 migrations**) + Redis (`ioredis`). Gồm **14 thư mục module** (`auth`, `user-import`, `user-admin`, `exam-round`, `mail`, `item-bank`, `item-generation`, `llm-gateway`, `cat-engine`, `test-session`, `language-profile`, `ai-explainer` [module giữ chỗ, lời giải sinh trong `item-generation`], `reporting`, `health`). Kiểm thử trên `main` (`251ef59`, `26/12/2026`): **129 file / 840 unit tests** + **59/59 E2E (`0 skipped`, 20 tệp)**, coverage `83,89%` (13 module) / `82,07%` (245 tệp), `0` oxlint error/warning.
- **`AdaptivePlacementTestSystem/frontend/`:** Next.js 16 (App Router) + React 19 + TypeScript + `schema.d.ts` sinh từ `openapi.json`. Gồm **43 `page.tsx`** (chia 5 route groups `(auth)`, `(student)`, `(exam)`, `(teacher)`, `(admin)` kèm `error.tsx`, `not-found.tsx`) và **9 route dưới `src/app/api/`** (7 BFF kể cả `/api/auth/session-expired` + 2 health `/api/health`, `/api/health/live`). Kiểm thử trên `main` (`c7d9d25`, `26/12/2026`): **54 file / 425 unit tests** + **6/6 Playwright `flows.spec.ts`**, coverage `73,87%` Lines.
- **`AdaptivePlacementTestSystem/run-local.ps1`:** script khởi động local tại thư mục cha `AdaptivePlacementTestSystem/` (hỗ trợ Docker Postgres 16 + Redis 7, migrate, seed admin, BE cổng `3001`, FE cổng `3000`, `-Stop`, `-Mock`); đọc kỹ trước khi chạy.

## Bất biến nghiệp vụ & kỹ thuật đã chốt

- **CAT–Rasch (1PL, nguồn chuẩn SRS Mục IV & `DECISIONS_LOG.md`):**
  - `pickNextSkill()`: round-robin `VOCABULARY`/`GRAMMAR`; nếu kỹ năng đến lượt hết câu `FINAL_APPROVED` thì chuyển kỹ năng còn lại, cả hai hết mới dừng `ITEM_BANK_BOUNDARY` (`Q4`).
  - `selectNextItem()`: Randomized Top-5 b-matching theo `|b_i − θ̂|`, chỉ chọn câu `FINAL_APPROVED` (`irt_b ∈ [-4, +4]`) ở tầng Repository.
  - `computeEAP()`: **lưới đều 41 điểm θ ∈ [−4, +4], bước 0,2** (tổng Riemann đều, mọi điểm cùng trọng số; không nhân ½ hai đầu), prior `N(0,1)`, θ₀ = `−0,5`, sàn `SE ≥ 0,1`, **không dùng MLE fallback** (`Q3`).
  - `checkStoppingCriterion()` — thứ tự ưu tiên: (1) `SE < 0,45` (`DC-46`), (2) Outlier Early Stop (`≥ 8` câu, `θ > 1,5` hoặc `θ < −2,5`, `ΔSE < 0,01` trong 3 câu liên tiếp), (3) đủ `25` câu, (4) hết hạn `TIMEOUT` (`≥ 8` câu → `COMPLETED` + `TIMEOUT`; `< 8` câu → `ABANDONED`, không tạo `LanguageProfile`).
  - `CEFRConfidence`: `HIGH` (`SE < 0,45`), `MEDIUM` (`0,45 ≤ SE < 0,60`), `LOW` (`SE ≥ 0,60`). Mất key Redis khôi phục đồng bộ từ PostgreSQL (`C-4`); `next-item` khóa nguyên tử theo phiên (`P1`).
- **AI & Hạ tầng:** Gemini (`gemini-3.5-flash-lite` + `gemini-embedding-001@768`) + **Groq (`openai/gpt-oss-20b`) fail-closed cho kiểm định độc lập G5** (`D-03`, thiếu/lỗi Groq trả `503`, không fallback Gemini). **Không dùng `BullMQ`** (`DG-05`, dùng `InProcessMailQueue` + `item_batch_jobs` PG có lease + `review_notice_outbox`); **không dùng Nginx trên Staging** (dùng **Cloudflare Tunnel `cloudflared`**).
- **An toàn vận hành Production (`OBS-03`):** chỉ chạy `npm run db:seed:admin`, tuyệt đối không nạp lô seed dev/test `"Dữ liệu giả để dev/test"` (34 câu lộ đáp án) lên Production.

## Git, devkit và quyền

- Mô hình nhánh (theo ruleset `branch-policy` và `0.docs/tracking/GIT_CONVENTIONS.md`): `feat|fix|docs|chore|test|refactor/<ten-chuc-nang>` → PR (squash) → `develop` → PR (merge commit) → `main`; `hotfix/<ten>` → `main` rồi merge ngược `develop`. Không commit/push thẳng vào `main`/`develop`; không bypass `.githooks/` hay ruleset.
- **Linter/Formatter:** Backend dùng `oxlint` + `Prettier`; Frontend dùng `eslint` + `Prettier`. Các workflow CI (`devkit-checks`, `pipeline`, `codeql`, Playwright E2E, BE E2E) đều đã hoạt động và kiểm chứng trên GitHub Actions.
- Không đưa `.env`, token, cookie, mật khẩu hoặc dữ liệu nhạy cảm vào log, commit hay prompt.
