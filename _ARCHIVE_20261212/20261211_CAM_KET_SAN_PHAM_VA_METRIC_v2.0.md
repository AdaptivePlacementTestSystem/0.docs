# CAM KẾT SẢN PHẨM CUỐI KỲ & BỘ METRIC ĐO LƯỜNG KIỂM CHỨNG — bản đề xuất v2.0 (DRAFT)

> **Trạng thái tài liệu:** 📝 **BẢN NHÁP, CHƯA CHỐT.** Lưu trong `drafts/` theo quy tắc 7 của `CLAUDE.md`. Văn bản này **không thay** `tracking/COMMITMENT_BASELINE.md`. Khi hai thành viên và GVHD xác nhận, nội dung mới được đưa vào `COMMITMENT_BASELINE.md` và bản cũ được chuyển vào `_ARCHIVE_<ngày>/`.
>
> **Gate G1:** ⬜ **CHƯA KÝ.** Tài liệu này không suy ra rằng G1 đã được ký.
>
> **Nguyên tắc số liệu:** mỗi số trong tài liệu đều ghi nguồn (run CI, lệnh đã chạy, tài liệu quyết định). Mục chưa có số đo ghi `chưa đo`. Số liệu lịch sử không chạy lại được từ repo được ghi `PARTIAL — chờ tái lập`.

- **Ngày lập:** `2026-12-11`
- **Người lập:** AI (Claude Code, Opus 5.5) soạn theo yêu cầu của một thành viên. **Chưa có thành viên nào review nội dung.**
- **Nguồn đối chiếu:** `BAO_CAO_NGHIEM_THU_CAM_KET.md` v1.2 (lấy cấu trúc trình bày), `tracking/COMMITMENT_BASELINE.md`, `tracking/DECISIONS_LOG.md` (đến mục "Hậu kiểm Q1–Q6", 11/12), `requirements/SRS_TLCN_v3.0.md` (Mục IV, X, XV), `tracking/TRACKING.md`, `testing/DEFECT_LOG.md`, `testing/KE_HOACH_KIEM_THU_TLCN.md`, mã nguồn và CI của `apt-workspace/backend` và `apt-workspace/frontend/frontend`.
- **Điều kiện đo chốt ngày 11/12/2026** (một thành viên trả lời qua `AskUserQuestion` trong phiên Claude Code; đồng đội còn lại cần rà qua PR):
  1. Vị trí file: `drafts/`. Chưa sửa `COMMITMENT_BASELINE.md`.
  2. Hạ tầng: khóa điều kiện đo cho `M1` (Lighthouse, p75 của 5 lần đo sau 1 lần làm nóng) và `M5` (cửa sổ 72h, probe 5 phút trên `/api/v1/ready`). `M4` tính theo **Lines** của từng module lõi, lấy từ `lcov.info` của artifact CI.
  3. AI: `M9` đo trên lô chuẩn 10 câu bằng SQL `item_batch_jobs`, cam kết trung vị ≤ 30 s trên ≥ 3 lô. `M10` dùng mẫu ≥ 30 câu lấy từ ≥ 3 lô.
  4. Ba số liệu lịch sử (mô phỏng N=200 của `M6`/`M7`, EAP 0,129 ms của `M2`, Profile 141,93 ms của `M11`) ghi `PARTIAL — chờ tái lập`, vì repo không có script để chạy lại.
  5. (Đợt xác nhận thứ hai, 11/12) Phạm vi cam kết còn **5 phân hệ**. Tích hợp EduZ M2M chưa làm, chỉ là điểm mở rộng. F-10 có làm và tính vào nghiệm thu.
  6. Model Groq lấy theo mã: `openai/gpt-oss-20b`.
  7. Đồng ý phân công đo ở Mục 7. MSSV, GVHD và ngày bắt đầu nhóm tự điền.

---

## 1. Thông tin đề tài, baseline & Gate G1

- **Tên đề tài:** Kiến trúc hệ thống chẩn đoán năng lực ngôn ngữ toàn diện (Placement Test) tích hợp AI tự thích ứng — hệ thống **CAT–Rasch (1PL)**.
- **Loại đồ án:** Tiểu luận chuyên ngành (TL), 2 thành viên, 12 tuần.
- **Sinh viên:** Huỳnh Hoài Phương — MSSV *(điền)*; Phạm Trần Thiên Đăng — MSSV *(điền)*.
- **GVHD:** *(điền)*. **Ngày bắt đầu:** *(điền)*. **Ngày ký:** *(chưa ký)*.

### 1.1. Baseline Git (`develop`, kiểm tra ngày `2026-12-11` bằng `git rev-parse --short HEAD` và `git status -sb`)

| Repo | Remote | SHA `develop` | Working tree | CI `pipeline` trên SHA này |
|---|---|---|---|---|
| Tài liệu | `AdaptivePlacementTestSystem/0.docs` | `db8b202` | sạch, khớp `origin/develop` | — |
| Backend | `AdaptivePlacementTestSystem/backend` | `50eebc2` | sạch, khớp `origin/develop` | ✅ `success` — run `48762485771` (+ `codeql` `48762485798` ✅) |
| Frontend | `AdaptivePlacementTestSystem/frontend` | `b836cd8` | sạch, khớp `origin/develop` | ✅ `success` — run `48758141955` (+ `codeql` `48758141930` ✅) |

> Khi nghiệm thu cuối, cập nhật lại bảng này bằng SHA được deploy lên Staging. Mọi số liệu cuối kỳ phải ghi kèm SHA đó.

**Staging thực tế (kiểm ngày 11/12/2026 qua SSH, chỉ đọc: `docker ps` và `psql` trong giao dịch `READ ONLY`, kết thúc bằng `ROLLBACK`):**

| Container | Image / trạng thái |
|---|---|
| `apt-staging-backend-1` | `backend:sha-50eebc2`, Up (healthy) — **khớp `develop@50eebc2`** (người dùng deploy lại ngày 11/12; kiểm lại bằng `docker ps`) |
| `apt-staging-frontend-1` | `frontend:sha-b836cd8`, Up (healthy) — **khớp `develop@b836cd8`** |
| `apt-staging-postgres-1` / `apt-staging-redis-1` | `postgres:16-alpine` / `redis:7-alpine`, Up 12 ngày (healthy) |
| `apt-staging-cloudflared-1` | `cloudflare/cloudflared:latest`, Up 12 ngày |
| Schema | 19/19 migration đã áp, khớp số migration trong repo |

### 1.2. Gate G1

| Hạng mục | Trạng thái |
|---|---|
| Nội dung kỹ thuật của cam kết (`C1–C5`, `M1–M11`) | Đã soạn trong `COMMITMENT_BASELINE.md`; bản này đề xuất thêm điều kiện đo cụ thể |
| Thông tin hành chính (MSSV, GVHD, ngày bắt đầu) | ⬜ chưa điền |
| Xác nhận của 2 sinh viên | ⬜ chưa có |
| Xác nhận của GVHD (chữ ký, email trả lời hoặc comment trên tài liệu) | ⬜ chưa có |

---

## 2. Tính thực tiễn, khối lượng & ranh giới phạm vi

### 2.1. Bài toán thực tế và giá trị

- **Bài toán:** bài kiểm tra xếp lớp tiếng Anh dạng tuyến tính thường có 40–50 câu cố định. Mọi thí sinh làm cùng một đề, nên thí sinh giỏi và thí sinh yếu đều phải làm nhiều câu không mang thêm thông tin về năng lực của họ. Kết quả chỉ là một điểm số, không chẩn đoán được điểm mạnh, điểm yếu.
- **Giải pháp:** thi thích ứng CAT theo mô hình Rasch 1PL. Mỗi câu kế tiếp được chọn theo năng lực $\hat\theta$ hiện tại (Randomized Top-5 b-matching). Năng lực được ước lượng bằng EAP trên lưới 41 điểm. Bài thi dừng khi `SE(θ) < 0.45` (`DC-46`), khi gặp Outlier Early Stop, khi đủ 25 câu hoặc khi hết giờ. Kết quả ánh xạ sang CEFR (`Pre-A1` → `C1+`) và xuất **Language Profile JSON v1** cho EduZ (SRS VII, `Q-05`).
- **Giá trị cam kết:**
  - Rút bài thi xuống **trung bình ≤ 20 câu** (tối đa 25), thay cho 40–50 câu.
  - Có chẩn đoán theo kỹ năng và mẫu lỗi.
  - Mỗi câu có lời giải dùng chung, được sinh cùng lúc với câu hỏi. Sinh viên không phải chờ AI trong lúc xem kết quả.
  - Ngân hàng câu hỏi được làm giàu bằng AI có kiểm soát: AI kiểm 3 điểm C1/C2/C3, sau đó GV A duyệt, GV B xác nhận và Admin import.
- **So sánh giải pháp hiện có:** 4 giải pháp, xem `requirements/SO_SANH_GIAI_PHAP_HIEN_CO.md`.

### 2.2. Trong phạm vi cam kết 100% của Tiểu luận

Năm phân hệ dưới đây được nhóm theo F-ID trong SRS Mục 8. Một thành viên đã xác nhận ngày 11/12 qua `AskUserQuestion`; đồng đội còn lại rà qua PR.

| # | Phân hệ | F-ID | Vai trò dùng | Module BE / nhóm route FE |
|---|---|---|---|---|
| 1 | Xác thực & tài khoản | F-01, F-18, F-21, F-22 | cả 3 role | `auth`, `user-admin`, `user-import`, `mail` / `(auth)`, `(admin)` |
| 2 | Kỳ thi & danh sách thi | F-19, F-20 | `ADMIN` (`STUDENT` thi theo kỳ) | `exam-round`, `user-import` / `(admin)` |
| 3 | Ngân hàng câu hỏi & quy trình sinh/duyệt AI | F-02, F-05, F-10, F-23…F-28 | `ADMIN`, `TEACHER` (GV A/GV B) | `item-bank`, `item-generation`, `llm-gateway`, `ai-explainer` / `(admin)`, `(teacher)` |
| 4 | CAT Engine & phiên thi | F-03, F-04 | `STUDENT` | `cat-engine`, `test-session` / `(exam)` |
| 5 | Kết quả, hồ sơ năng lực & báo cáo | F-06…F-09, F-29 | `STUDENT`, `TEACHER`, `ADMIN` | `language-profile`, `reporting` / `(student)`, `(teacher)`, `(admin)` |

- **Ràng buộc chung:** 2 kỹ năng `VOCABULARY`/`GRAMMAR`; hệ thống đơn trường (`DC-19`); 3 role tài khoản. EduZ chỉ là actor API Key (`D-04`).
- **F-10 (AI gán `topic_tag`):** có làm và tính vào nghiệm thu `C2`. Khi Admin để trống chủ đề, prompt sinh lô yêu cầu AI gán `topicTag` dạng snake_case cho từng câu (`process-ai-batch.use-case.ts`, `resolveItemTopicTag`).
- **Điểm mở rộng EduZ (không tính vào cam kết 100%):** đã có endpoint xuất Language Profile JSON v1 (`exportForEduZ`, F-07), `EduzApiKeyGuard` fail-closed (`Q-02`) và Schema v1 (`Q-05`). Hệ thống **chưa tích hợp với EduZ thật**; phần này chỉ để mở rộng trong tương lai. Nghiệm thu chỉ kiểm guard chặn đúng (R-11), không kiểm luồng tích hợp.
- **Lệch với `COMMITMENT_BASELINE.md`:** `C2` của baseline ghi "sáu phân hệ". Bản này còn năm phân hệ cam kết cộng một điểm mở rộng. Khi chuyển bản này thành baseline, phải sửa chữ "sáu" (và bản `.docx`).

### 2.3. Ngoài phạm vi Tiểu luận (`[KL]`), kèm mã quyết định

| Hạng mục | Mã quyết định / nguồn |
|---|---|
| Kỹ năng `Writing`, AI Writing Assessor (F-15) | #22, SRS Mục 8 |
| EduZ SSO, multi-tenant `Institution`, bảng `EduZServiceAccount` | DC-19, #97 |
| IRT 2PL và ngưỡng `SE < 0.35`; calibration py-irt (F-12); Sympson–Hetter / Exposure Control (F-17) | `DC-46`, SRS Mục XIV |
| MLE fallback | `Q3` (11/12) |
| Hàng đợi `BullMQ`. TL dùng `InProcessMailQueue`, `item_batch_jobs` có lease, outbox và polling nhắc hạn | `DG-05` / `C-2` |
| Bảng audit riêng cho `UCADM09`. Audit TL dùng `item_review_events` | `DG-03` |
| `POST /auth/refresh`, `POST /auth/logout` phía server | `Q-04` |
| Sinh dư 25%, vòng bù `G6`, trạng thái `PARTIAL`; import bỏ trống lời giải để AI viết bù; checkbox xuất Excel `P18-1`; màn lịch sử `ItemReviewEvent` mở rộng | `Q-06` B2/B4/B5/B7, `Q1` (11/12) |
| Endpoint giải thích rời `GET /explanations/items/:itemId`, `POST /items/generate-explanation` | `Q-01`, `Q5` (11/12) |
| Tách `GetNextItemUseCase`, `findForCAT` bằng SQL | `P4`/`P5` (11/12), `backend/TECH_DEBT.md` mục 7–8 |
| Chuông thông báo thời gian thực, webhook EduZ (F-14), Anti-cheating (F-16) | #117, SRS Mục 8 |
| Nginx (Production). Staging dùng Cloudflare Tunnel | `CLAUDE.md` tech stack |

### 2.4. Khối lượng đã thực hiện (số đếm được ngày 11/12)

| Chỉ tiêu | Số liệu | Nguồn |
|---|---|---|
| Module backend | 14 (`ai-explainer`, `auth`, `cat-engine`, `exam-round`, `health`, `item-bank`, `item-generation`, `language-profile`, `llm-gateway`, `mail`, `reporting`, `test-session`, `user-admin`, `user-import`) | coverage `backend@50eebc2` |
| Trang Next.js (`page.tsx`) | 43, chia thành `(admin)`, `(auth)`, `(exam)`, `(student)`, `(teacher)` | `find src/app -name page.tsx` |
| Unit test BE | 120 file / **757** test | `vitest run`, local và CI run `48762485771` |
| Integration/E2E BE (Postgres 16 + Redis 7 trên CI) | 20 file / 59 test: **36 pass, 23 skipped** | CI run `48762485771`, bước `test:e2e` |
| Unit test FE | 52 file / **380** test | `vitest run` local, `frontend@b836cd8` |
| Test case thủ công / UAT | 101 TC (Admin 35, Auth 13, Student 28, Teacher 25) | `testing/cases/*.yaml`, `TRACKING.md` |
| Defect | 11 defect, cả 11 ở trạng thái `Fixed`, 0 `Verified`, 0 Blocker/Critical | `testing/DEFECT_LOG.md` |
| Sơ đồ thiết kế | 5 loại: Use Case, Class, 15 Sequence, Component, Deployment | `TRACKING.md` TC2.1 |

---

## 3. Năm cam kết trạng thái sản phẩm cuối kỳ (`C1–C5`)

| Mã | Trạng thái bàn giao cam kết | Tiêu chí nghiệm thu tối thiểu | Hiện trạng & bằng chứng (11/12) | Việc còn phải chạy trên Staging | Trạng thái |
|---|---|---|---|---|---|
| **C1** | Staging công khai: Docker Compose, Cloudflare Tunnel HTTPS, PostgreSQL 16, Redis 7 | Truy cập HTTPS ổn định; GitHub Actions tự build, test, đóng gói và deploy | CI `pipeline` BE/FE xanh trên HEAD `develop`. Staging chạy 5 container healthy với đúng HEAD `develop` (BE `50eebc2`, FE `b836cd8`), 19/19 migration. **Đo qua tên miền HTTPS công khai (`https://staging.adaptiveplacementtest.id.vn`, 11/12):** `/api/v1/health` → `200` (`661 ms`), `/api/v1/ready` → `200` (`395 ms`, `database: up`, `redis: up`) | Chạy lại khi chốt SHA cuối | **`PASS`** |
| **C2** | 100% năm phân hệ (Mục 2.2) cho 3 vai trò; EduZ chỉ là điểm mở rộng | Luồng đầu–cuối: tạo lô AI/import → C1/C2 → giao việc → GV A → GV B → C3 → import → mở kỳ → thi CAT → kết quả/báo cáo; 0 Blocker/Critical | 101 TC; 11/11 defect `Fixed`, 0 Blocker/Critical; unit BE 757/757, FE 380/380 | Re-test 11 defect sang `Verified`; chạy 7 TC hồi quy còn `Not executed`; chạy 1 luồng đầu–cuối trên Staging và lưu ảnh/log vào `testing/evidence/` | `BLOCKED` (chờ Staging) |
| **C3** | ≥ 250 câu `FINAL_APPROVED` (`VOCABULARY`+`GRAMMAR`, `irt_b ∈ [-4,+4]`, phủ `PRE_A1`…`C1_PLUS`), mỗi câu có lời giải | CAT chỉ chọn `FINAL_APPROVED` (guard ở tầng Repository); payload lúc thi không lộ `correctAnswer`, `irtB` hay lời giải | **Chạy lại R-03 trên Staging (11/12, sau đợt bổ sung lời giải cho dữ liệu seed):** **601** câu `FINAL_APPROVED` (VOCABULARY 337, GRAMMAR 264), `irt_b` từ −4,00 đến +3,91, đủ 6 mức CEFR. **601/601 có lời giải**, 0 rỗng, 601 nội dung khác nhau. Kiểm ngẫu nhiên 6 câu CLOTH (`setseed(0.42)`): 6/6 lời giải nêu đúng chữ cái đáp án và giải thích hợp lý. Đối chiếu bằng regex trên cả 601 câu: 0 lời giải nêu sai chữ cái đáp án. **Lưu ý:** phủ CEFR mỏng ở hai đầu (`PRE_A1` 6, `C1_PLUS` 6, GRAMMAR `B2` 9 câu); 34 câu thuộc lô "Dữ liệu giả để dev/test" vẫn nằm trong ngân hàng | Nhóm ghi quyết định cho đợt bổ sung lời giải seed (xem M11); cân nhắc tăng câu ở các mức CEFR mỏng và gỡ 34 câu dữ liệu giả | **`PASS`** |
| **C4** | RBAC và kiểm tra quyền sở hữu ở server, argon2, OTP băm trong Redis, rate-limit, M2M fail-closed, audit bất biến `item_review_events` | 0 secret (gitleaks, CodeQL); các ca `401`/`403`/IDOR/`429` bị chặn và có test | gitleaks và CodeQL chạy trong CI, xanh trên HEAD. Đợt Staging 30/11 kiểm `401`/`403`/IDOR/`429`/`202` đạt (theo `BAO_CAO_NGHIEM_THU_CAM_KET.md` v1.2). Ngoại lệ `DG-03`, `Q-04` | Chạy lại R-11 (Phụ lục A) trên SHA cuối | `PASS` (kèm ngoại lệ đã chốt) |
| **C5** | Đồng bộ code ↔ SRS `.md`/`.docx` ↔ sơ đồ ↔ OpenAPI ↔ test ↔ `AI_USAGE_LOG` ↔ báo cáo tuần trên `0.docs` | Số liệu nghiệm thu trích từ log chạy thật, ghi kèm SHA | SRS `.md`/`.docx` và đặc tả UC đồng bộ đến hậu kiểm Q1–Q6 (`db8b202`). Weekly-log `Tuan-01`…`Tuan-13`. `AI_USAGE_LOG` còn nhiều dòng thiếu tên thành viên/SHA (Gate G4) | Ký G1; chưa có xác nhận GVHD cho báo cáo tuần (G2); cập nhật bản Word `04_CAM_KET_...docx` theo bản này sau khi chốt | `PARTIAL` |

---

## 4. Bộ Metric định lượng (`M1–M11`)

**Trạng thái dùng trong bảng:**
- `PASS`: có số đo thật, đạt ngưỡng, có nguồn chạy lại được.
- `PARTIAL`: một phần đạt, hoặc số liệu lịch sử chưa tái lập được.
- `BLOCKED`: cần Staging hoặc người thật mới đo được.
- `chưa đo`: chưa có số.

### 4.1. Nhóm A — Website & Hạ tầng

| Mã & tên | Ngưỡng cam kết thực tiễn | Công cụ & cách đo thật | Số đo hiện có & trạng thái |
|---|---|---|---|
| **M1** — Thời gian tải trang chính (LCP) | **LCP p75 < 2,5 s** trên 3 trang: `/login`, `/student/dashboard`, trang làm bài thuộc nhóm `(exam)` | Lighthouse (CLI hoặc DevTools), preset **desktop**, trên Staging HTTPS. Mỗi trang: 1 lần làm nóng, sau đó **5 lần đo**, lấy **p75** (giá trị thứ 4 khi xếp tăng dần). Lần đo nào có **TTFB > 1 s** do mạng hoặc Tunnel thì ghi chú và đo lại, tối đa 2 lần. Lưu file JSON của Lighthouse vào `testing/evidence/m1/`. Lệnh: R-01 | **Đo thực tế 11/12/2026 trên `https://staging.adaptiveplacementtest.id.vn` (`BE@50eebc2`/`FE@b836cd8`), đúng điều kiện 1 warm-up + 5 lần đo (18 file JSON tại `testing/evidence/m1/`):** `/login` **p75 = 400 ms** (Score 100, TTFB 172–283 ms); `/student/dashboard` **p75 = 1159 ms** (Score 98, TTFB 249–466 ms); `/student/exams/[roundId]/take` **p75 = 734 ms** (Score 99–100, TTFB 127–157 ms). **3/3 trang < 2,5 s** → **`PASS`** |
| **M2** — Độ trễ API lõi | `POST /sessions/:id/responses` và `GET /sessions/:id/next-item`: **p95 < 300 ms** phía server. `ComputeEapUseCase`: **< 50 ms**/lần | API: script đo trên Staging với phiên thi `IN_PROGRESS` (R-02). EAP: benchmark `ComputeEapUseCase` 1.000 lượt × 25 câu (R-02b) | **API CAT đo thật trên Staging (11/12, phiên thi 17 câu `SE_THRESHOLD`):** `GET /next-item` avg 123,61 ms, **p95 = 176,32 ms**; `POST /responses` avg 141,83 ms, **p95 = 241,24 ms** (`< 300 ms`). **EAP đo thật trên `backend@50eebc2` (1.000 lượt × 25 câu):** avg **0,0783 ms**, p50 0,0615 ms, **p95 = 0,1347 ms** (`< 50 ms`) → **`PASS`** |
| **M3** — Test đạt (Unit / Integration-E2E / UAT) & lỗi tồn đọng | **100% pass CI cuối**; **0 Blocker/Critical**; UAT: 101 TC đã thực thi, defect `Verified` | `gh run list --branch develop`; log bước `test:cov` và `test:e2e`; `testing/DEFECT_LOG.md`; `testing/output/TLCN_TestCases.xlsx` (R-04) | **Unit:** BE 757/757 (CI `48762485771`), FE 380/380 (local `b836cd8`; CI `48758141955` xanh). **Integration/E2E BE trên CI:** 36 pass, **23 skipped** (11 file bị bỏ qua vì CI không đặt `Q1Q8_TEST_DATABASE_URL`). **Playwright FE:** có 3 spec trong `tests/e2e/` nhưng **không chạy trong CI**. **UAT:** 7 TC `Not executed`, 0/11 defect `Verified`. → **`PARTIAL`** |
| **M4** — Code coverage | **Lines ≥ 70% cho từng module** trong 7 module lõi BE: `cat-engine`, `test-session`, `exam-round`, `item-generation`, `auth`, `user-admin`, `user-import`. Số liệu lấy từ `lcov.info` của artifact CI `coverage-backend`. Branches chỉ báo cáo tham khảo | `npm run test:cov` (`@vitest/coverage-v8`) trong CI. Tải artifact về rồi cộng `LH/LF` theo thư mục module (R-05) | Artifact CI run `48762485771` (`50eebc2`), tổng Lines **80,11%** (4024/5023), Branches 71,22%. Theo module: `user-admin` 98,16; `test-session` 97,55; `auth` 92,98; `cat-engine` 92,38; `user-import` 88,99; `exam-round` 78,52; `item-generation` 74,11 (Branches 65,60, thấp nhất). **7/7 module ≥ 70% Lines** → **`PASS`**. *(Chạy local cùng SHA cho số Lines trùng khớp; Statements local 78,78% chỉ để tham khảo)* |
| **M5** — Uptime Staging | **≥ 99%** trong một **cửa sổ 72h liên tục** bao trùm buổi thi thử và ngày bảo vệ. Không cam kết SLA 24/7 cả học kỳ | UptimeRobot hoặc BetterStack (gói miễn phí), probe **5 phút**/lần vào `https://<staging>/api/v1/ready`. `ready` kiểm cả PostgreSQL (`SELECT 1`) và Redis, trả `503` khi một trong hai lỗi. 72h tương ứng 864 lần probe; 99% cho phép tối đa 8 lần lỗi. Xuất báo cáo PDF/CSV (R-06) | Probe 30/11 đạt 100%, nhưng chỉ 22,17h (không đủ cửa sổ 72h) → **`PARTIAL`** |

### 4.2. Nhóm B — Tích hợp AI (pipeline sinh lô + C1/C2/C3 + lời giải dùng chung qua `llm-gateway`; không có chatbot trong lúc thi)

| Mã & tên | Ngưỡng cam kết thực tiễn | Công cụ & cách đo thật | Số đo hiện có & trạng thái |
|---|---|---|---|
| **M9** — Thời gian phản hồi tác vụ AI (sinh lô kèm lời giải) | Lô chuẩn **10 câu** (1 chunk). **Trung vị ≤ 30 s** trên **≥ 3 lô** liên tiếp. Thời gian bước kiểm (job `CHECK`) ghi riêng, không gộp vào ngưỡng | SQL R-07 trên `item_batch_jobs` (`kind='GENERATE'`, `status='DONE'`), lấy `updated_at − created_at`. Số này gồm cả thời gian job chờ trong hàng đợi, nên là cận trên. Repo **không có** cột `generation_duration_sec`. Cấu hình gateway lai: Gemini `gemini-3.5-flash-lite` + Groq `openai/gpt-oss-20b`. | **Pilot đo thật trên Staging (11/12, 4 lô × 10 câu):** 3 lô `DONE` (`Batch 2` Grammar A2: **7,88 s**, `attempts=1`; `Batch 3` Vocab B2: **50,08 s**, `attempts=2`; `Batch 4` Grammar B1: **79,90 s**, `attempts=3`) và 1 lô `FAILED` (`Batch 1` Vocab B1: `78,47 s`, `attempts=3`, `PROCESSING_FAILED`). **Trung vị `GENERATE` trên 3 lô `DONE` = `50,08 s`** (`> 30 s` do retry khi free-tier Gemini trả 503; khi không retry chỉ mất `7,88 s`). Bước `CHECK` (3/3 `attempts=1`): `15,11 s`, `18,18 s`, `14,78 s` (trung vị `15,11 s`). Đã sinh sẵn 30 câu (`29 DRAFT`, `1 AI_REJECTED`) chờ duyệt chéo `M10` → **`FAIL`** *(vượt ngưỡng 30 s do retry free-tier; nhóm cân nhắc đo lại ngoài giờ cao điểm hoặc ghi nhận thực tế retry)* |
| **M10** — Độ chính xác AI trên mẫu | **≥ 80%** câu đạt trên mẫu **≥ 30 câu** lấy từ **≥ 3 lô** AI. Câu "đạt" là câu không bị `AI_REJECTED` và không bị GV A (`REJECT`) hay GV B (`REMOVE`) loại. Câu đang `DRAFT`/`FIRST_APPROVED` chưa được tính | SQL R-08 trên `items` ⋈ `item_batches` (`source='AI_GENERATED'`). Thêm phân bố `item_check_results.level` theo C1/C3. Hai thành viên đóng vai GV A/GV B duyệt chéo. Mỗi lô đều phải có tài khoản `TEACHER` riêng (Admin không làm A/B, M7) | **Staging (11/12):** các lô AI có 28 câu đều còn `DRAFT` (chưa qua duyệt), 0 đạt, 0 bị loại. Có 36 kết quả C1: 25 `PASS`, 11 `SOFT`; chưa có C3. Các lô và câu này sau đó đã bị xóa khỏi Staging (kiểm lại 11/12). Chưa có biên bản duyệt chéo → **`BLOCKED`** |
| **M11** — Độ phủ lời giải & độ trễ trả hồ sơ sau thi | **100%** câu `FINAL_APPROVED` có dòng trong `explanations` với nội dung khác rỗng, không dùng chuỗi dự phòng tĩnh (theo `COMMITMENT_BASELINE.md`). **Profile/kết quả p95 < 500 ms** | Độ phủ: SQL R-03 (phần lời giải). Độ trễ: đo `GET /api/v1/placement-profiles/me` và `GET /api/v1/sessions/:id/result` bằng R-02 (≥ 50 lượt) | **Độ phủ: 601/601 = 100% → `PASS`** (chạy lại R-03 ngày 11/12; 0 lời giải rỗng/fallback). **Độ trễ đo thật trên Staging (11/12, 50/50 lượt `200 OK`):** `GET /api/v1/placement-profiles/me` avg 149,53 ms, **p95 = 251,46 ms**; `GET /api/v1/sessions/:id/result` avg 96,33 ms, **p95 = 116,99 ms** (`< 500 ms` → `PASS`). Tổng: **`PASS`** |

### 4.3. Nhóm C — Đặc thù học thuật CAT–Rasch (1PL)

| Mã & tên | Ngưỡng cam kết thực tiễn | Công cụ & cách đo thật | Số đo hiện có & trạng thái |
|---|---|---|---|
| **M6** — Số câu trung bình đến khi dừng | **≤ 20 câu** trung bình; tối đa 25 | (a) Mô phỏng N = 200 thí sinh ảo dùng `ComputeEapUseCase` thật (`seed=20261211`, 250 câu `[-4, +4]`, Randomized Top-5, `SE < 0.45`). (b) Phiên thật: SQL R-10 đếm `session_responses` của mỗi phiên `COMPLETED` | **Mô phỏng đo thật trên `backend@50eebc2` (11/12, N=200, `seed=20261211`):** trung bình **17,79 câu** (`≤ 20`, 0% chạm trần 25 câu, `RMSE = 0,4572`). Phiên thật trên Staging: 2 phiên `COMPLETED` đạt 14 câu và 17 câu (đều `SE_THRESHOLD`) → **`PASS`** |
| **M7** — Hội tụ `SE(θ) < 0.45` & 3 ca SRS 4.3 + Outlier Early Stop | **≥ 85%** phiên dừng vì `SE_THRESHOLD`. **Pass 3/3 ca SRS 4.3** (toàn đúng, toàn sai, xen kẽ) và các ca Outlier (θ > 1,5 hoặc θ < −2,5, đã làm ≥ 8 câu, `ΔSE < 0.01` trong 3 câu liên tiếp) | Unit test `cat-engine.service.spec.ts` (3 ca SRS 4.3, 7 ca Outlier/biên) và `compute-eap.use-case.spec.ts` chạy trong CI. Tỉ lệ dừng: mô phỏng N = 200 trên `ComputeEapUseCase` thật và SQL R-10 | **Phần test:** pass trong CI run `48762485771` (`PASS`). **Phần tỉ lệ (11/12, N=200, `seed=20261211`):** **98,5%** dừng vì `SE_THRESHOLD` (`≥ 85%`), 1,5% dừng `OUTLIER_EARLY_STOP`; Staging có 2/2 phiên thật dừng `SE_THRESHOLD` → **`PASS`** |
| **M8** — Phục hồi phiên Redis ↔ PostgreSQL & khóa nguyên tử chống trùng câu | **100%** khôi phục đúng `theta`, `se`, `lastSkillPicked`, `itemsAdministered` sau khi mất key Redis (TTL `REDIS_TTL_SECONDS` mặc định 7200 s). `next-item` gọi đồng thời **không cấp 2 câu khác nhau** cho cùng một phiên | E2E `test/test-session-redis-recovery.e2e-spec.ts` trên Redis/Postgres thật trong CI. Unit `redis-recovery.spec.ts`. Khóa `SET session:{id}:next-item-lock <token> PX 5000 NX` (`P1`, `backend#30` `50eebc2`) có unit test ở `redis-session-cache.service.spec.ts` và `test-session.controller.spec.ts`. Thử trên Staging: R-12 | Recovery E2E **pass trên CI** (run `48762485771`). **Khóa nguyên tử đo thật trên Staging (11/12, R-12 bước 2):** gửi 2 request `GET /sessions/:id/next-item` đồng thời (`Promise.all`), cả 2 trả `200 OK` (`248 ms` & `276 ms`) với **cùng 1 `itemId`** (`1a9f89e6-2c3d-5e5b-9328-eb098fda6ccb`) → **`PASS`** |

### 4.4. Tổng hợp (11/12/2026)

| Trạng thái | Hạng mục |
|---|---|
| `PASS` (10) | `C1`, `C3`, `C4`, `M1`, `M2`, `M4`, `M6`, `M7`, `M8`, `M11` |
| `PARTIAL` (3) | `C5`, `M3`, `M5` (chờ bật monitor 72h) |
| `BLOCKED` (2) | `C2`, `M10` (đã có sẵn 30 câu từ Pilot M9, chờ GV A/GV B duyệt chéo) |
| `FAIL` (1) | `M9` (trung vị `50,08 s > 30 s` do retry free-tier Gemini; lô không retry đạt `7,88 s`) |
| `chưa đo` (0) | — |

> **Thay đổi so với `BAO_CAO_NGHIEM_THU_CAM_KET.md` v1.2:**
> - `M6`, `M7` hạ từ `PASS` xuống `PARTIAL`, vì số mô phỏng không chạy lại được từ repo (quyết định 4).
> - `M1` đổi từ `FAIL` sang `chưa đo`, vì số đo 30/11 không theo điều kiện đo mới (quyết định 2).
> - `M4` cập nhật theo artifact CI mới (`50eebc2`).
> - `M8` có CI chứng minh phần recovery, nhưng thêm yêu cầu mới về khóa nguyên tử.
> - `C3`, `M11`: lần chạy R-03 đầu tiên ngày 11/12 cho 11/601 câu có lời giải (`FAIL`). Sau khi bổ sung lời giải cho dữ liệu seed, chạy lại cùng ngày được 601/601: `C3` thành `PASS`; `M11` thành `PARTIAL` vì phần độ trễ chưa tái lập.

---

## 5. Phụ lục A — Runbook nghiệm thu (chạy trong 1 buổi)

> **An toàn:** các lệnh dưới đây chỉ đọc, ngoại trừ R-07/R-08 (tạo lô AI trên Staging, tốn quota) và R-12 (tạo phiên thi). **Không** chạy `run-local.ps1`, migration hay seed trên DB Staging khi chưa đọc kỹ. Không ghi mật khẩu, API key hay IP máy chủ vào file bằng chứng.

**R-00 — Ghi baseline**
```bash
for r in docs-repo apt-workspace/backend apt-workspace/frontend/frontend; do git -C $r rev-parse --short HEAD; git -C $r status -sb | head -1; done
```

**R-01 — M1 LCP** (`npm i -g lighthouse`; trang cần đăng nhập thì đo qua DevTools > Lighthouse bằng phiên đã đăng nhập)
```bash
URL=https://<staging>/login
lighthouse "$URL" --preset=desktop --only-categories=performance --output=json --output-path=./warmup.json --quiet
for i in 1 2 3 4 5; do lighthouse "$URL" --preset=desktop --only-categories=performance --output=json --output-path=./lcp-$i.json --quiet; done
node -e 'const v=[1,2,3,4,5].map(i=>require(`./lcp-${i}.json`).audits["largest-contentful-paint"].numericValue).sort((a,b)=>a-b);console.log(v,"p75=",v[3])'
```

**R-02 — M2/M11 độ trễ API** (token lấy từ cookie phiên của tài khoản thử; không lưu token vào repo)
```bash
npx autocannon -c 1 -a 50 -H "Cookie: <cookie>" https://<staging>/api/v1/placement-profiles/me
# next-item/responses: gọi theo chuỗi trong một phiên IN_PROGRESS (mỗi câu: GET next-item → POST responses), ghi thời gian từng request rồi tính p95
```
**R-02b — EAP:** cần commit một spec đo `ComputeEapUseCase` (ví dụ 1.000 lần với 25 câu trả lời, dùng `performance.now()`, assert trung bình < 50 ms) để `npm test` chạy lại được. *Việc của nhóm, chưa có trong repo.*

**R-03 — C3/M11 kiểm đếm ngân hàng câu và lời giải** (DB Staging, chạy trong `BEGIN TRANSACTION READ ONLY; … ROLLBACK;`)
```bash
ssh <user>@<staging> "docker exec -i apt-staging-postgres-1 psql -U postgres -d placement_test_db -X" < r03.sql
```
```sql
SELECT skill, cefr_target, COUNT(*) AS n, MIN(irt_b) AS b_min, MAX(irt_b) AS b_max
FROM items WHERE status = 'FINAL_APPROVED' GROUP BY ROLLUP (skill, cefr_target) ORDER BY 1, 2;

SELECT COUNT(*) FILTER (WHERE e.item_id IS NULL) AS missing_explanation,
       COUNT(*) FILTER (WHERE e.item_id IS NOT NULL AND COALESCE(trim(e.content), '') = '') AS empty_explanation,
       COUNT(*) FILTER (WHERE e.content ~ '^\s*\{') AS json_format,
       COUNT(*) AS final_approved
FROM items i LEFT JOIN explanations e ON e.item_id = i.id WHERE i.status = 'FINAL_APPROVED';

SELECT b.name, b.source, COUNT(i.*) AS final_items, COUNT(e.*) AS with_explanation
FROM item_batches b JOIN items i ON i.batch_id = b.id AND i.status = 'FINAL_APPROVED'
LEFT JOIN explanations e ON e.item_id = i.id GROUP BY 1, 2 ORDER BY 3 DESC;
-- Đạt: final_approved ≥ 250, b_min ≥ -4, b_max ≤ 4, đủ 6 mức CEFR, missing_explanation = 0, empty_explanation = 0
-- Staging 11/12 (READ ONLY): lần 1 final_approved 601, missing_explanation 590; lần 2 (sau bổ sung lời giải seed) missing_explanation 0, empty_explanation 0
```

**R-04 — M3 kết quả CI & UAT**
```bash
gh run list -R AdaptivePlacementTestSystem/backend  --branch develop --limit 3
gh run list -R AdaptivePlacementTestSystem/frontend --branch develop --limit 3
gh run view <run-id> -R AdaptivePlacementTestSystem/backend --log | grep -E "Test Files|Tests "
python docs-repo/testing/scripts/export_defect_log.py   # đọc script trước khi chạy
```

**R-05 — M4 coverage theo module từ artifact CI**
```bash
gh run download <run-id> -R AdaptivePlacementTestSystem/backend -n coverage-backend -D ./cov
node -e 'const t=require("fs").readFileSync("./cov/lcov.info","utf8");const m={};let k;for(const l of t.split(/\r?\n/)){if(l.startsWith("SF:"))k=(l.replace(/\\/g,"/").match(/src\/modules\/([^/]+)/)||[])[1];if(!k)continue;m[k]=m[k]||{lf:0,lh:0};if(l.startsWith("LF:"))m[k].lf+=+l.slice(3);if(l.startsWith("LH:"))m[k].lh+=+l.slice(3);}for(const[x,v]of Object.entries(m))console.log(x,(100*v.lh/v.lf).toFixed(2))'
```

**R-06 — M5 uptime:** tạo monitor HTTP(s) vào `https://<staging>/api/v1/ready`, chu kỳ 5 phút, bắt đầu trước buổi thi thử ≥ 72h hoặc phủ đủ 72h liên tục quanh buổi thi thử và ngày bảo vệ. Xuất báo cáo kèm số lần probe và số lần lỗi. Kiểm tay: `curl -s -o /dev/null -w "%{http_code} %{time_total}\n" https://<staging>/api/v1/ready`.

**R-07 — M9 thời gian sinh lô** (sau khi Admin tạo ≥ 3 lô AI, mỗi lô 10 câu)
```sql
SELECT b.id, b.requested_count, j.kind, j.status, j.attempts,
       EXTRACT(EPOCH FROM (j.updated_at - j.created_at)) AS seconds
FROM item_batch_jobs j JOIN item_batches b ON b.id = j.batch_id
WHERE b.source = 'AI_GENERATED' AND b.requested_count = 10 ORDER BY j.created_at DESC;
-- Ngưỡng: trung vị seconds (kind='GENERATE', status='DONE') ≤ 30 trên ≥ 3 lô; job FAILED/attempts > 1 ghi rõ lý do (last_error)
```

**R-08 — M10 độ chính xác AI** (sau khi GV A/GV B xử lý xong các lô của R-07)
```sql
SELECT COUNT(*) FILTER (WHERE i.status IN ('SECOND_APPROVED','FINAL_APPROVED')) AS passed,
       COUNT(*) FILTER (WHERE i.status IN ('AI_REJECTED','REJECTED'))          AS rejected,
       COUNT(*) FILTER (WHERE i.status IN ('DRAFT','FIRST_APPROVED'))          AS pending
FROM items i JOIN item_batches b ON b.id = i.batch_id
WHERE b.source = 'AI_GENERATED' AND b.id IN (<3+ batch ids>);
-- Tỉ lệ = passed / (passed + rejected), mẫu passed + rejected ≥ 30, pending phải = 0
SELECT r.checkpoint, r.level, COUNT(*) FROM item_check_results r JOIN items i ON i.id = r.item_id
WHERE i.batch_id IN (<3+ batch ids>) GROUP BY 1, 2 ORDER BY 1, 2;
```

**R-09 — M6/M7 mô phỏng:** cần commit script mô phỏng N = 200 (dùng đúng `ComputeEapUseCase`, `CatEngineService` và cấu hình `.env`; ghi seed ngẫu nhiên) vào `backend/scripts/`. In ra số câu trung bình, % `SE_THRESHOLD`, RMSE, CEFR ±1. *Việc của nhóm, chưa có trong repo.*

**R-10 — M6/M7 trên phiên thật** (sau buổi thi thử)
```sql
SELECT s.stopping_reason, COUNT(*) AS sessions, ROUND(AVG(n.items), 2) AS avg_items, MAX(n.items) AS max_items
FROM test_sessions s JOIN (SELECT session_id, COUNT(*) AS items FROM session_responses GROUP BY 1) n ON n.session_id = s.id
WHERE s.status = 'COMPLETED' GROUP BY ROLLUP (s.stopping_reason);
-- M7: sessions(SE_THRESHOLD) / sessions(tổng) ≥ 0,85
```

**R-11 — C4 bảo mật:** gọi API không có cookie (mong đợi `401`), gọi bằng role sai (`403`), SV gọi `/sessions/<phiên của SV khác>/result` (`403`), gọi `placement-profiles/<MSSV khác>` (`404`, QĐ #32), đăng nhập sai liên tiếp (`429`), gọi EduZ không có key hoặc sai key (`401`/`503`). Lưu mã HTTP vào `testing/evidence/`.

**R-12 — M8 trên Staging:** trong một phiên `IN_PROGRESS`:
1. Xóa key Redis của phiên (`DEL` key do `RedisSessionCacheService` đặt; tra prefix trong mã), rồi gọi `GET next-item`. Mong đợi θ/SE/kỹ năng kế tiếp khớp `session_responses` mới nhất.
2. Gửi 2 request `GET next-item` đồng thời. Mong đợi cả hai trả cùng `itemId`.

> **Chỉ chạy bước 1 trên phiên của tài khoản thử, không chạy trên phiên của SV thật.**

---

## 6. Phụ lục B — Việc còn lại để chốt bản nghiệm thu cuối

| # | Việc | Gỡ metric | Người phụ trách |
|---|---|---|---|
| 1 | ~~Deploy `develop` lên Staging~~ đã deploy 11/12 (`50eebc2`/`b836cd8`). Còn lại: kiểm HTTPS công khai, bật monitor | C1, M5 | Phương |
| 2 | Commit script mô phỏng N=200 (R-09) và spec benchmark EAP (R-02b) | M2, M6, M7 | Đăng |
| 3 | Đặt `Q1Q8_TEST_DATABASE_URL` cho job CI để 11 file e2e bị skip được chạy (cần kiểm điều kiện `safe` trong các spec), cân nhắc đưa Playwright vào CI | M3 | Đăng |
| 4 | ~~SQL R-03 trên Staging~~ đã chạy 11/12, `C3` đạt. Còn lại: ghi quyết định cho đợt bổ sung lời giải seed; tăng câu ở các mức CEFR mỏng; tạo lại lô AI thử để đo M9/M10 (các lô AI thử cũ đã bị xóa khỏi Staging) | C3, M9, M10 | Phương |
| 5 | Pilot ≥ 3 lô AI × 10 câu (R-07), sau đó duyệt chéo 2 vòng (R-08) | M9, M10 | Phương (Admin) + Đăng (GV A/GV B) |
| 6 | Mở kỳ thi `OPEN`, chạy R-01, R-02, R-12 và luồng đầu–cuối | M1, M2, M8, M11, C2 | Hai thành viên |
| 7 | Re-test 11 defect sang `Verified`, chạy 7 TC hồi quy | C2, M3 | Hai thành viên |
| 8 | Bật monitor 72h (R-06) | M5 | Phương |
| 9 | Điền thông tin hành chính, ký G1, cập nhật `COMMITMENT_BASELINE.md` và `04_CAM_KET_...docx` | C5, G1 | Hai thành viên + GVHD |

---

## 7. Phân công trách nhiệm & xác nhận

| Thành viên | Phạm vi chính (theo `COMMITMENT_BASELINE.md` §5) | Metric chịu trách nhiệm đo (đã xác nhận 11/12) | % khối lượng |
|---|---|---|---|
| **Huỳnh Hoài Phương** | Phân hệ Admin (`user-admin`, `user-import`, `exam-round`, `item-generation`, `llm-gateway`, `ai-explainer`), CI/CD & VPS Staging, UAT Auth/Admin, hồ sơ cam kết & tracking | C1, C3, M1, M5, M9, M11 (độ phủ) | 50% |
| **Phạm Trần Thiên Đăng** | Phân hệ Student & Teacher (`auth`, `cat-engine`, `test-session`, `language-profile`, `reporting`, `item-bank` duyệt 2 vòng), thuật toán CAT (`DC-46`), UAT Student/Teacher, kiểm thử phục hồi Redis | C2, M2, M3, M4, M6, M7, M8, M10 (vai GV) | 50% |

- Sinh viên 1 (Huỳnh Hoài Phương): _________________________ Ngày: __________
- Sinh viên 2 (Phạm Trần Thiên Đăng): _________________________ Ngày: __________
- GVHD: _________________________ Ngày: __________ *(chữ ký, email trả lời hoặc comment trên tài liệu đều hợp lệ)*
