# BÁO CÁO KẾT QUẢ KIỂM CHỨNG & ĐỐI CHIẾU CAM KẾT SẢN PHẨM (METRIC) — v1.2

- **Ngày cập nhật:** `2026-12-11` *(v1.2 — sửa `ISS-010`: `M4` lấy số coverage từ artifact CI chính thức; v1.1 ngày `2026-12-10`; đợt đo ban đầu `2026-11-30`)*
- **Tài liệu cam kết đối chiếu:** `04_CAM_KET_SAN_PHAM_VA_METRIC_THEO_DOI_KIEM_CHUNG.docx` & `0.docs/tracking/COMMITMENT_BASELINE.md` *(Gate G1: ⬜ chưa ký)*
- **Baseline nhánh `develop` hiện hành (`2026-12-10`):**
  - `AdaptivePlacementTestSystem/0.docs`: `develop@ac9b339` *(+ PR chờ merge `docs/sync-medium-threshold-and-weekly-logs@dcd7a31`)*
  - `AdaptivePlacementTestSystem/backend`: `develop@4df2bfe` *(+ PR chờ merge `fix/cat-session-hardening-and-coverage@e95127d`)*
  - `AdaptivePlacementTestSystem/frontend`: `develop@ff5f312`
- **Quyết định điều chỉnh đã chốt đồng thuận giữa 2 thành viên:** `DC-46` (`SE < 0.45` cho Rasch 1PL), `DG-01..DG-05` (bỏ `BullMQ` khỏi Tiểu luận, hoãn audit `UCADM09`, nối `ai-explainer` qua LLM Gateway), `C-1..C-5` (hủy `#37` đưa `tracking/` lên `0.docs`, giữ `outlierThetaMax = 1.5` kèm `ΔSE < 0.01`, fallback `priorSD = 1.0`, UAT 94 TC + 11 defect), và bộ quyết định **`Q-01..Q-06` (`2026-12-10`)** (xóa endpoint giải thích rời `GET /explanations/items/:itemId`, fail-closed `EduzApiKeyGuard`, luật K5 `ABANDONED` + `sessionStatus`, cắt `POST /auth/refresh` & `/logout` sang `[KL]`, khớp `ExportForEduZUseCase` với SRS VII + `PRE_A1 → 'Pre-A1'`, chốt phạm vi P1 thực dụng chọn lọc cho cả Student/Teacher và Admin).
- **Bảo mật hồ sơ:** Đã loại bỏ toàn bộ mật khẩu plaintext của tài khoản kiểm thử Staging khỏi báo cáo.

---

## 1. TỔNG HỢP TRẠNG THÁI 16 HẠNG MỤC (`5 CAM KẾT` & `11 METRIC`)

> **Lưu ý minh bạch số liệu:** Các chỉ số cần chạy trực tiếp trên Staging (`C2`, `C3`, `M1 /take`, `M2 API`, `M5 24–72h`, `M9`, `M10`, `M11 SQL`) chưa chạy lại sau đợt `30/11`, nên vẫn giữ nguyên trạng thái `BLOCKED` / `PARTIAL` cho đến khi có log đo thực tế mới. Không tự suy diễn `PASS`.

- **Đạt hoàn toàn (`PASS` — 5/16):** `C3` *(SQL R-03 trên Staging `11/12`: 601 câu, 601/601 có lời giải)*, `C4` *(kèm ngoại lệ `DG-03`)*, `M4` *(Lines, artifact CI `11/12`)*, `M6` *(mô phỏng $N=200$ theo `DC-46`)*, `M7` *(mô phỏng $N=200$ theo `DC-46` + đã bổ sung `ΔSE < 0.01` trên `develop`)*.
- **Đạt một phần / Chờ verify sau merge (`PARTIAL` — 7/16):** `C1`, `C5`, `M2`, `M3`, `M5`, `M8` *(PR `e95127d` đã bổ sung `test-session-redis-recovery.e2e-spec.ts` & vá `lastSkillPicked`, chờ merge CI)*, `M11`.
- **Không đạt (`FAIL` — 1/16):** `M1` *(LCP `/student/dashboard` đợt `30/11` bị nghẽn IPv6/Cloudflare; chưa đo lại và chưa đo được `/take`)*.
- **Bị chặn trên Staging (`BLOCKED` — 3/16):** `C2` *(E2E đầu–cuối trên Staging; 11/11 defect `Fixed`, chờ re-test `Verified`)*, `M9` *(chưa có log đo thời gian Pilot AI thật)*, `M10` *(chưa có biên bản duyệt chéo 2 vòng GV A/GV B `≥ 30` câu)*.

---

## 2. BẢNG ĐỐI CHIẾU 5 CAM KẾT SẢN PHẨM (`C1–C5`)

| Mã | Hạng mục | Tiêu chí nghiệm thu | Trạng thái (`10/12`) | Kết quả thực tế & Bằng chứng |
|---|---|---|---|---|
| **C1** | Môi trường vận hành | Staging HTTPS ổn định; GitHub Actions CI tự động build & test | `PARTIAL` | Staging HTTPS Cloudflare Tunnel (`cloudflared`) hoạt động ổn định; CI BE & FE hỗ trợ `workflow_dispatch` + `VPS_SSH_*`. **Còn lại:** đồng bộ dứt điểm mô tả `Cloudflare Tunnel` (thay `Nginx`) và bỏ `BullMQ` (`DG-05`) trên bản `.docx` của SRS & Cam kết + sơ đồ Deployment. |
| **C2** | Hoàn thiện chức năng | 100% 6 phân hệ / 3 vai trò; thông suốt E2E; 0 Blocker/Critical | `BLOCKED` | Bộ test case hiện có **`101` TC** (Admin 35, Auth 13, Student 28, Teacher 25; 7 TC hồi quy `AUTH_013`, `STU_026..028`, `TCH_023..025` còn `Not executed`); `0.docs/testing/DEFECT_LOG.md` có **11 defect**, **11 `Fixed` / 0 `Open`** (`DEF-028` `backend#26`/`frontend#22`, `DEF-029` `frontend#19`), **0 Blocker/Critical**. **Còn lại:** re-test 11 defect sang `Verified`, chạy 7 TC hồi quy và E2E đầu–cuối trên Staging. |
| **C3** | Ngân hàng câu hỏi | `≥ 250` câu `FINAL_APPROVED` (`PRE_A1`–`C1_PLUS`, `[-4, +4]`), đủ giải thích, không lộ đáp án khi thi | `PASS` (`11/12`) | SQL R-03 chạy trên DB Staging ngày `11/12` (chỉ đọc, `READ ONLY` + `ROLLBACK`): **601** câu `FINAL_APPROVED` (VOCABULARY 337, GRAMMAR 264), `irt_b` từ −4,00 đến +3,91, đủ 6 mức CEFR; **601/601 có lời giải** (0 thiếu, 0 rỗng). Kiểm ngẫu nhiên 6 câu: 6/6 lời giải khớp đáp án; regex trên toàn bộ 601 câu: 0 lời giải nêu sai chữ cái đáp án. `formatItemForStudent()` ẩn đáp án/`irtB`/lời giải khi thi. **Lưu ý:** CEFR mỏng ở hai đầu (`PRE_A1` 6, `C1_PLUS` 6, GRAMMAR `B2` 9 câu); lời giải cho 567 câu seed CLOTH được ghi thẳng vào DB ngày `11/12` (không qua `llm-gateway`/import), cần ghi quyết định. Chi tiết: `docs-repo/drafts/20261211_CAM_KET_SAN_PHAM_VA_METRIC.md`. |
| **C4** | An toàn dữ liệu & kiểm toán | RBAC/IDOR server-side, argon2, OTP băm Redis, rate-limit, audit log bất biến, 0 secret | `PASS` | Kiểm chứng Staging live `401`/`403`/IDOR/`429` rate-limit/`202` forgot-password đạt 100%; Gitleaks & CodeQL pass 0 secret. **Ngoại lệ đã chốt (`DG-03`):** audit log Tiểu luận áp dụng cho `item_review_events`; bảng audit riêng cho `UCADM09` hoãn sang Khóa luận. |
| **C5** | Hồ sơ đồng bộ & minh chứng | Đồng bộ code ↔ SRS ↔ sơ đồ ↔ OpenAPI ↔ test ↔ AI log ↔ báo cáo tuần trên `0.docs` | `PARTIAL` | Đã hủy `#37`, đưa toàn bộ `tracking/` (`DECISIONS_LOG`, `COMMITMENT_BASELINE`, `TRACKING`, `weekly-log`, `feature-plans`) lên `0.docs/develop` (`ac9b339`); PR `dcd7a31` bổ sung đủ `Tuan-09.md`, `Tuan-10.md` và đồng bộ `SRS_TLCN_v3.0.md`. **Còn lại:** merge PR `dcd7a31`, cập nhật `SRS_TLCN_v3.0.docx`, ký Gate G1 và chốt số liệu Staging. |

---

## 3. BẢNG ĐỐI CHIẾU 11 CHỈ SỐ ĐỊNH LƯỢNG (`M1–M11`)

| Mã | Chỉ số | Ngưỡng cam kết | Trạng thái (`10/12`) | Kết quả thực tế & Điểm cần hoàn thiện |
|---|---|---|---|---|
| **M1** | LCP 3 trang chính | `< 2,5s` (p75) | `FAIL` | Đợt `30/11`: `/login` đạt `592 ms`, `/student/dashboard` bị `19.040 ms` do nghẽn IPv6/Cloudflare (2 lần bình thường `1.208–2.056 ms`), `/take` chưa đo. **Cần:** mở kỳ thi `OPEN` và đo lại cả 3 trang trên kết nối ổn định. |
| **M2** | Độ trễ API CAT & EAP | API `< 300 ms` (p95); EAP `< 50 ms` | `PARTIAL` | EAP đạt **`0,129 ms`** (`PASS`). **Cần:** mở kỳ thi `OPEN` trên Staging để đo p95 `POST /responses` + `GET /next-item`. |
| **M3** | CI cuối 100% pass & lỗi | 100% pass CI; 0 Blocker/Critical | `PARTIAL` | Đo thực tế `develop` (`10/12`): BE **97/97 file, 529/529 unit tests PASS** (`pipeline.yml` dòng 57 đã tích hợp `npm run test:e2e` Postgres 16 + Redis 7); FE **50/50 file, 345/345 unit tests PASS**; `DEFECT_LOG.md` có **0 Blocker/Critical**. **Cần:** sửa `prettier` 3 file `scripts/*.cjs` ở FE, xác nhận CI xanh sau khi merge PR `e95127d` và ghi rõ trạng thái Playwright E2E của FE. |
| **M4** | Code Coverage 7 module lõi BE | `≥ 70%` (Statements / Lines) | `PASS` (Lines) | Artifact CI `coverage-backend` của run `pipeline` #48723722223 trên `backend@develop` `679d70f` (`11/12/2026`, sau merge Wave 2–4 + zero-lint): **tổng BE Lines 79,70% (3974/4986) / Branches 70,93%**; **7/7 module lõi vượt 70% Lines**: `user-admin` 98,16%, `test-session` **97,15%**, `auth` **92,82%**, `cat-engine` 90,48%, `user-import` 88,99%, `exam-round` 78,52%, `item-generation` 73,72% *(Branches `item-generation` 65,15% — thấp nhất)*. Artifact chỉ có `lcov.info` nên **chưa có số Statements**; số `T-W0-03` (`auth` 92,81% / `test-session` 96,71%) là đợt đo trước khi merge trọn bộ, thay bằng số CI này. |
| **M5** | Uptime Staging | `≥ 99%` giờ thi thử/bảo vệ | `PARTIAL` | Probe `30/11` đạt 100% (uptime 22,17h). **Cần:** xuất báo cáo UptimeRobot/BetterStack cửa sổ `24–72h`. |
| **M6** | Số câu TB đến khi dừng | `≤ 20 câu` (tối đa 25) | `PASS` | Theo `DC-46` (`SE < 0.45`, mô phỏng $N=200$, Randomized Top-5): đạt **`17,29–17,64` câu** (`≤ 20 câu`). *(Sẽ bổ sung số liệu phiên thi thực tế sau buổi thi thử).* |
| **M7** | Tỷ lệ dừng chuẩn `SE` & 3 ca SRS 4.3 | `≥ 85%` đạt `SE < 0,45` (`DC-46`); pass 3/3 ca SRS 4.3 + Outlier | `PASS` | Mô phỏng $N=200$ đạt **`91,5%–96,5%`** (`CEFR ±1 = 100%`); 3/3 ca SRS 4.3 pass; điều kiện `ΔSE < 0.01` trong 3 câu liên tiếp đã merge vào `backend@develop` (`b3465de`). |
| **M8** | Phục hồi phiên thi TTL `7200s` | `100%` khôi phục đúng trạng thái | `PARTIAL` | PR `backend@e95127d` đã vá `lastSkillPicked` & `thetaInit` trên cả `ResumeSessionUseCase` và `GetCurrentRoundSessionUseCase`, đồng thời bổ sung `test-session-redis-recovery.e2e-spec.ts`. **Cần:** merge PR và xác nhận test E2E pass trên CI/Docker. |
| **M9** | Latency sinh lô AI kèm giải thích | `≤ 30s / lô` (10–20 câu) | `BLOCKED` | Đã chuyển kiến trúc lai Gemini (`gemini-3.5-flash-lite`) + Groq (`openai/gpt-oss-20b`), chia chunk 10 câu, G5 batch 5 câu. **Cần:** chạy Pilot 2–3 lô thật trên Staging và ghi log thời gian `generation_duration_sec`. |
| **M10** | Độ chính xác AI (C1/C2/C3 + duyệt 2 vòng) | `≥ 80%` trên mẫu `≥ 30` câu | `BLOCKED` | **Cần:** sau khi chạy `M9`, 2 thành viên (Phương & Đăng) đóng vai GV A / GV B duyệt chéo 2 vòng trên Staging và xuất biên bản tỷ lệ đạt duyệt. |
| **M11** | Độ phủ giải thích & độ trễ Profile | 100% câu có giải thích (không fallback tĩnh); Profile `< 500 ms` p95 | `PARTIAL` | **Độ phủ đạt:** 601/601 câu `FINAL_APPROVED` có lời giải (SQL R-03 trên Staging `11/12`), không có nội dung `fallback`/`placeholder`. Profile p95 **`141,93 ms`** là số đo đợt `30/11`; repo chưa có script để đo lại. **Cần:** đo lại độ trễ Profile/kết quả trên Staging bằng R-02. |

---

## 4. VIỆC CÒN LẠI ĐỂ CHỐT BẢN NGHIỆM THU CUỐI (v2.0)

1. **Review & merge 2 PR mới của Đăng:** `0.docs` (`dcd7a31`) và `backend` (`e95127d`), sau đó chốt số liệu CI xanh (`M3`, `M4`, `M8`).
2. **Đóng 2 defect Open của Admin:** `DEF-028` (`ADM_035`) và `DEF-029` (`ADM_029`).
3. **Chạy đo thực tế trên Staging để gỡ toàn bộ `BLOCKED`/`FAIL`:** xác minh tài khoản Admin Staging, kiểm đếm SQL `≥ 250` câu + giải thích (`C3`, `M11`), mở kỳ thi `OPEN` đo `M1`/`M2`, chạy Pilot AI `M9` + duyệt chéo 2 vòng `M10`, xuất báo cáo Uptime 24–72h (`M5`).
4. **Hoàn tất Gate G1 & đồng bộ `.docx`:** cập nhật bản Word `04_CAM_KET_SAN_PHAM_VA_METRIC_THEO_DOI_KIEM_CHUNG.docx` + `SRS_TLCN_v3.0.docx`, ký xác nhận với GVHD và lưu bản v2.0 chính thức vào `0.docs/testing/BAO_CAO_NGHIEM_THU_CAM_KET.md`.
