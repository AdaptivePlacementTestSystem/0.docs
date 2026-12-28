# CAM KẾT SẢN PHẨM CUỐI KỲ & BỘ METRIC ĐO LƯỜNG KIỂM CHỨNG — v2.1 (bản chính thức, nhóm đã đồng thuận)

> **Ghi chú lịch sử (cập nhật `2026-12-28`):** Đây là **bản chụp lịch sử mốc chốt v2.1 ngày `12/12/2026`** — giữ nguyên số đo gốc tại `BE@44bd3d3`, `FE@855b4e8` để đối chiếu dấu vết. Mọi cập nhật nghiệm thu cuối (`16/16 PASS`, xác nhận GVHD Gate `G1` ngày `17/12/2026`, UptimeRobot `73,60h`, UAT Đợt 2 `114/114`, `main` ngày `26/12/2026`) được ghi nhận tại `tracking/COMMITMENT_BASELINE.md` và `testing/BAO_CAO_NGHIEM_THU_CAM_KET.md` (`v2.4`).

> **Trạng thái tài liệu:** ✅ **BẢN CHÍNH THỨC v2.1 (chốt ngày 12/12/2026).** Hai thành viên đã đồng thuận nội dung: Đăng soạn và chốt các điều chỉnh 12/12; Phương rà soát và đồng thuận ngày 12/12/2026, kèm kết quả nghiệm thu cuối trên Staging. Bản này thay bản nháp v2.0 (`20261211_...`) và bản `COMMITMENT_BASELINE.md` cũ; các bản cũ được chuyển vào `_ARCHIVE_20261212/`. `tracking/COMMITMENT_BASELINE.md` được đồng bộ theo bản này.
>
> **Gửi Đăng (cập nhật 13/12/2026):** Hồ sơ nghiệm thu cuối đã vào `0.docs@develop` (`0e7a50e`); đợt đồng bộ Phương án 1B ngày `13/12/2026` sửa `M1` (`SESSION_ITEM_MISMATCH`), `B1` allowlist, kiểm chứng local `AUTH_013` bước 3–4 và đồng bộ toàn bộ tài liệu trước merge `main`. Nhờ Đăng: (1) điền MSSV của mình ở Mục 1; (2) ký Mục 7. Đã xong ngày 12/12: 8 GitHub Issues `#21–#26`, `#28`, `#29` chuyển `status:verified` và đóng, mỗi issue có bình luận `Resolution & Regression` kèm ảnh; SRS `.md`/`.docx` đã đổi sang tên đề tài theo phiếu đăng ký. Còn lại phía Phương: bật monitor 72 h cho `M5` (hướng dẫn ở Mục 6.2) và xin xác nhận GVHD.
>
> **Gate G1:** ⬜ **CHƯA CÓ XÁC NHẬN CỦA GVHD.** Nhóm đã đồng thuận nội dung, nhưng chữ ký hoặc xác nhận của GVHD chưa có. Tài liệu này không suy ra rằng G1 đã được ký.
>
> **Nguyên tắc số liệu:** mỗi số trong tài liệu đều ghi nguồn (run CI, lệnh đã chạy, tài liệu quyết định). Mục chưa có số đo ghi `chưa đo`. Số liệu chạy trên nhánh PR (chưa merge vào `develop`) được ghi rõ PR/SHA/run ID riêng, không gộp lẫn với `develop` đang chạy trên Staging.

- **Ngày lập:** `2026-12-12` *(nâng cấp từ bản nháp `20261211_CAM_KET_SAN_PHAM_VA_METRIC.md` v2.0)*
- **Người lập:** Phạm Trần Thiên Đăng soạn v2.1 (quyết định `M9`, `M10` Cách 3 và Phụ lục B Mục 2–3). Huỳnh Hoài Phương rà soát, **đồng thuận ngày `2026-12-12`**, và điền số đo nghiệm thu cuối trên Staging (`BE@44bd3d3`, `FE@855b4e8`).
- **Nguồn đối chiếu:** `20261211_CAM_KET_SAN_PHAM_VA_METRIC.md` v2.0, `BAO_CAO_NGHIEM_THU_CAM_KET.md` v1.2, `tracking/COMMITMENT_BASELINE.md`, `tracking/DECISIONS_LOG.md` (đến mục `2026-12-12`), `requirements/SRS_TLCN_v3.0.md` (Mục IV, X, XV), `tracking/TRACKING.md`, `testing/DEFECT_LOG.md`, `testing/KE_HOACH_KIEM_THU_TLCN.md`, mã nguồn và CI của `AdaptivePlacementTestSystem/backend` và `AdaptivePlacementTestSystem/frontend`.
- **Điều kiện đo chốt ngày 11/12/2026** (một thành viên trả lời qua `AskUserQuestion` trong phiên Claude Code; đồng đội còn lại cần rà qua PR):
  1. Vị trí file: bản nháp (`drafts/` / `NopBai/CAMKET/`). Chưa sửa `COMMITMENT_BASELINE.md`.
  2. Hạ tầng: khóa điều kiện đo cho `M1` (Lighthouse, p75 của 5 lần đo sau 1 lần làm nóng) và `M5` (cửa sổ 72h, probe 5 phút trên `/api/v1/ready`). `M4` tính theo **Lines** của từng module lõi, lấy từ `lcov.info` của artifact CI.
  3. Phạm vi cam kết còn **5 phân hệ**. Tích hợp EduZ M2M chưa làm, chỉ là điểm mở rộng. F-10 có làm và tính vào nghiệm thu.
  4. Model sinh/kiểm tra AI lấy theo mã: Gemini `gemini-3.5-flash-lite` (sinh lô) + Groq `openai/gpt-oss-20b` (kiểm định độc lập G5).
  5. Đồng ý phân công đo ở Mục 7. MSSV, GVHD và ngày bắt đầu nhóm tự điền.
- **Điều chỉnh bổ sung ngày 12/12/2026** (Đăng chốt; **Phương đồng thuận ngày 12/12/2026**, ghi tại `tracking/DECISIONS_LOG.md`):
  6. **`M9` (thời gian sinh lô AI):** giữ lô chuẩn **10 câu**, nhưng **tách điều kiện đo**: cam kết trung vị **≤ 30 s** trên **≥ 3 lô** thành công ở lần thử đầu không bị nghẽn `503` từ API free-tier (`attempts = 1`); các lô phát sinh retry (`attempts > 1`) hoặc `FAILED` do lỗi `503` nhà cung cấp được ghi nhận riêng để đánh giá khả năng chịu lỗi/fallback thay vì gộp vào ngưỡng cứng.
  7. **`M10` (Cách 3 — kiểm định kỹ thuật tự động tầng `C1`):** đổi từ *"2 sinh viên tự đóng vai GV A/GV B duyệt ngôn ngữ"* sang **đo thuần kỹ thuật tự động trên tầng kiểm định `C1`**: tỉ lệ câu AI sinh **hợp lệ schema + không bị loại cứng bởi lọc trùng `T1`/`T2` (`status <> 'AI_REJECTED'`) + vượt qua kiểm định chéo độc lập `G5` (`level = 'PASS'` — model khác họ Groq `openai/gpt-oss-20b` tự giải 2 lượt đồng thuận cả đáp án và lời giải)** đạt **≥ 80%** trên mẫu **≥ 30 câu** từ **≥ 3 lô** AI, đo hoàn toàn tự động bằng SQL `R-08` trên `items` & `item_check_results`. *Lý do:* cả 2 thành viên là sinh viên CNPM, không có chuyên môn sư phạm Ngôn ngữ Anh để tự thẩm định chuẩn ngôn ngữ; cách đo mới khách quan và tái lập được 100%, đồng thời ghi nhận trung thực việc mời giảng viên Ngôn ngữ Anh thẩm định hàng loạt vào **Hạn chế & Hướng phát triển (`[KL]`)** (quy trình duyệt 2 vòng GV A → GV B → C3 vẫn được kiểm chứng đầy đủ về mặt chức năng ở `C2` và `M3`).
  8. **Tái lập số liệu CAT & mở khóa E2E CI (Phụ lục B Mục 2–3):** đã hoàn tất triển khai và chạy xanh CI trên 3 PR chờ merge vào `develop` (`backend#31`, `frontend#26`, `0.docs#38`): `compute-eap.benchmark.spec.ts` (`R-02b`), `scripts/simulate-cat.ts` (`R-09`), mở khóa 11 file E2E backend (**59/59 pass, `0 skipped`** trên CI), và thêm job Playwright E2E `flows.spec.ts` (**6/6 pass**) vào CI frontend.

---

## 1. Thông tin đề tài, baseline & Gate G1

- **Tên đề tài (theo phiếu đăng ký):** Xây dựng hệ thống chẩn đoán năng lực ngôn ngữ toàn diện cho sinh viên tích hợp trí tuệ nhân tạo tự thích ứng. Lõi kỹ thuật là hệ thống **CAT–Rasch (1PL)**.
- **Loại đồ án:** Tiểu luận chuyên ngành (TL), 2 thành viên, 12 tuần.
- **Sinh viên:** Huỳnh Hoài Phương — MSSV *(điền)*; Phạm Trần Thiên Đăng — MSSV *(điền)*.
- **GVHD:** *(điền)*. **Ngày bắt đầu:** *(điền)*. **Ngày ký:** *(chưa ký)*.

### 1.1. Baseline Git cuối (`develop` đang chạy Staging, `2026-12-12`)

**Nhánh `develop` cuối (đã merge 3 PR ngày 12/12 bằng squash và deploy lên Staging):**

| Repo | Remote | SHA `develop` | CI trên SHA `develop` |
|---|---|---|---|
| Tài liệu | `AdaptivePlacementTestSystem/0.docs` | `0e7a50e` (nghiệm thu cuối trên `develop`), kèm đợt đồng bộ Phương án 1B `13/12/2026` | `devkit-checks` ✅ (`develop` + PR #38/#39) |
| Backend | `AdaptivePlacementTestSystem/backend` | `44bd3d3` (merge `backend#31`) | ✅ `pipeline` `48930929521`: **771/771** unit, **59/59** E2E (`0 skipped`), coverage; `codeql` `48930929553` ✅; deploy `workflow_dispatch` `48935275284` ✅ |
| Frontend | `AdaptivePlacementTestSystem/frontend` | `855b4e8` (merge `frontend#26`) | ✅ `pipeline` `48931041064`: **380/380** unit, **6/6** Playwright `e2e`; `codeql` `48931041096` ✅; deploy `workflow_dispatch` `48935278751` ✅ |

> `deploy-staging` chỉ chạy khi gọi `workflow_dispatch` trên `develop`; push vào `develop` không tự deploy. Mọi số liệu nghiệm thu cuối dưới đây ghi kèm SHA trên.
>
> *Lịch sử:* trước đợt merge 12/12, `develop` là BE `50eebc2` (`48762485771`), FE `b836cd8` (`48758141955`), docs `db8b202`; ba PR `backend#31` (`2c480dd`), `frontend#26` (`d6509c9`), `0.docs#38` (`abcfd27`) có CI xanh trước khi merge.

**Staging thực tế (kiểm ngày 12/12/2026 qua SSH, chỉ đọc: `docker ps` và `psql` trong giao dịch `READ ONLY` kết thúc bằng `ROLLBACK`):**

| Container | Image / trạng thái |
|---|---|
| `apt-staging-backend-1` | `backend:sha-44bd3d3`, Up (healthy), **khớp `develop@44bd3d3`** |
| `apt-staging-frontend-1` | `frontend:sha-855b4e8`, Up (healthy), **khớp `develop@855b4e8`** |
| `apt-staging-postgres-1` / `apt-staging-redis-1` | `postgres:16-alpine` / `redis:7-alpine`, healthy, không khởi động lại khi deploy |
| `apt-staging-cloudflared-1` | `cloudflare/cloudflared:latest`, Up |
| Schema | 19/19 migration, đợt deploy 12/12 không có migration mới |

### 1.2. Gate G1

| Hạng mục | Trạng thái |
|---|---|
| Nội dung kỹ thuật của cam kết (`C1–C5`, `M1–M11`) | ✅ Bản v2.1 chính thức (`2026-12-12`), đã đồng bộ vào `COMMITMENT_BASELINE.md` |
| Thông tin hành chính (MSSV, GVHD, ngày bắt đầu) | ⬜ chưa điền (nhóm tự điền) |
| Xác nhận của 2 sinh viên | 🟡 Đã đồng thuận nội dung ngày 12/12 (Đăng soạn, Phương rà soát), **chưa ký tên** ở Mục 7 |
| Xác nhận của GVHD (chữ ký, email trả lời hoặc comment trên tài liệu) | ⬜ chưa có |

---

## 2. Tính thực tiễn, khối lượng & ranh giới phạm vi

### 2.1. Bài toán thực tế và giá trị

- **Bài toán:** bài kiểm tra xếp lớp tiếng Anh dạng tuyến tính thường có 40–50 câu cố định. Mọi thí sinh làm cùng một đề, nên thí sinh giỏi và thí sinh yếu đều phải làm nhiều câu không mang thêm thông tin về năng lực của họ. Kết quả chỉ là một điểm số, không chẩn đoán được điểm mạnh, điểm yếu.
- **Giải pháp:** thi thích ứng CAT theo mô hình Rasch 1PL. Mỗi câu kế tiếp được chọn theo năng lực $\hat\theta$ hiện tại (Randomized Top-5 b-matching). Năng lực được ước lượng bằng EAP trên lưới đều 41 điểm (tổng Riemann). Bài thi dừng theo thứ tự ưu tiên: `SE(θ) < 0.45` (`DC-46`), `OUTLIER_EARLY_STOP`, chạm trần 25 câu hoặc hết giờ (`< 8` câu → `ABANDONED`). Kết quả ánh xạ sang CEFR (`Pre-A1` → `C1+`) và xuất **Language Profile JSON v1** cho EduZ (SRS VII, `Q-05`).
- **Giá trị cam kết:**
  - Rút bài thi xuống **trung bình ≤ 20 câu** (tối đa 25), thay cho 40–50 câu.
  - Có chẩn đoán theo kỹ năng và mẫu lỗi.
  - Mỗi câu có lời giải dùng chung, được sinh cùng lúc với câu hỏi. Sinh viên không phải chờ AI trong lúc xem kết quả.
  - Ngân hàng câu hỏi được làm giàu bằng AI có kiểm soát: AI kiểm tự động đa tầng (`C1`: schema + lọc trùng `T1`/`T2`/`T3` + giải độc lập 2 lượt `G5` trên model khác họ), sau đó hỗ trợ quy trình duyệt 2 vòng GV A → GV B → kiểm cuối `C3` → Admin import.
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
- **Điểm mở rộng EduZ (không tính vào cam kết 100%):** đã có endpoint xuất Language Profile JSON v1 (`exportForEduZ`, F-07), `EduzApiKeyGuard` fail-closed (`Q-02`) và Schema v1 (`Q-05`). Hệ thống **chưa tích hợp với EduZ thật**; phần này chỉ để mở rộng trong tương lai. Nghiệm thu chỉ kiểm guard chặn đúng (`R-11`), không kiểm luồng tích hợp.
- **Đồng bộ baseline:** `COMMITMENT_BASELINE.md` cũ ("sáu phân hệ", `M10` duyệt chéo bởi 2 thành viên) đã được thay bằng nội dung v2.1 ngày 12/12; bản cũ ở `_ARCHIVE_20261212/`. Bản Word `04_CAM_KET_...docx` được cập nhật theo cùng nội dung.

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
| Thẩm định sư phạm hàng loạt ngân hàng câu AI bởi giảng viên chuyên ngành Ngôn ngữ Anh *(TL đánh giá kỹ thuật tự động `C1 + G5` ở `M10` và kiểm thử chức năng duyệt 2 vòng ở `C2`/`M3`)* | Quyết định `M10` Cách 3 (`2026-12-12`) |
| Chuông thông báo thời gian thực, webhook EduZ (F-14), Anti-cheating (F-16) | #117, SRS Mục 8 |
| Nginx (Production). Staging dùng Cloudflare Tunnel | `CLAUDE.md` tech stack |

### 2.4. Khối lượng đã thực hiện (cập nhật ngày `2026-12-12`)

| Chỉ tiêu | Số liệu | Nguồn |
|---|---|---|
| Module backend | 14 (`ai-explainer`, `auth`, `cat-engine`, `exam-round`, `health`, `item-bank`, `item-generation`, `language-profile`, `llm-gateway`, `mail`, `reporting`, `test-session`, `user-admin`, `user-import`) | coverage `backend@44bd3d3` |
| Trang Next.js (`page.tsx`) | 43, chia thành `(admin)`, `(auth)`, `(exam)`, `(student)`, `(teacher)` | `find src/app -name page.tsx` |
| Unit test BE | 122 file / **771** test (gồm benchmark EAP + test helper E2E) | CI `develop@44bd3d3` run `48930929521` |
| Integration/E2E BE (Postgres 16 + Redis 7 trên CI) | 20 file / **59/59 pass, `0 skipped`** (trước merge: `36 pass, 23 skipped`) | CI `develop@44bd3d3` run `48930929521` |
| Unit test FE | 52 file / **380** test | CI `develop@855b4e8` run `48931041064` |
| Playwright E2E FE trên CI | job `e2e` chạy `flows.spec.ts` (**6/6 pass**, `MOCK_API=1`) | CI `develop@855b4e8` run `48931041064` |
| Test case thủ công / UAT | 101 TC (Admin 35, Auth 13, Student 28, Teacher 25): **101/101 `Pass`** (`AUTH_013` bước 3–4, `STU_028` bước 1 và `TCH_025` bước 4 kiểm chứng Playwright local `13/12`; các bước còn lại trên Staging) | `testing/cases/*.yaml`, `testing/output/TLCN_TestCases.xlsx`, `testing/evidence/20261213-local-verify/` |
| Defect | 11 defect: **11/11 `Verified`** trên Staging (`DEF-023..025` do Đăng, 8 defect còn lại do Phương ngày 12/12), 0 Blocker/Critical. Thêm 5 quan sát mới `OBS-01..05` chưa mở defect | `testing/DEFECT_LOG.md`, `testing/evidence/20261212-staging-verify/`, `testing/evidence/20261212-final-acceptance/` |
| Sơ đồ thiết kế | 5 loại: Use Case, Class, 15 Sequence, Component, Deployment | `TRACKING.md` TC2.1 |

---

## 3. Năm cam kết trạng thái sản phẩm cuối kỳ (`C1–C5`)

| Mã | Trạng thái bàn giao cam kết | Tiêu chí nghiệm thu tối thiểu | Hiện trạng & bằng chứng (`12/12`) | Việc còn phải chạy trên Staging | Trạng thái |
|---|---|---|---|---|---|
| **C1** | Staging công khai: Docker Compose, Cloudflare Tunnel HTTPS, PostgreSQL 16, Redis 7 | Truy cập HTTPS ổn định; GitHub Actions tự build, test, đóng gói và deploy | CI `pipeline` BE/FE xanh trên `develop` cuối (BE `44bd3d3` run `48930929521`, FE `855b4e8` run `48931041064`). Deploy `workflow_dispatch` (BE `48935275284`, FE `48935278751`) thành công; Staging chạy `backend:sha-44bd3d3` và `frontend:sha-855b4e8` (healthy). **Đo qua HTTPS công khai ngày 12/12:** `/api/v1/health` → `200` (0,43 s), `/api/v1/ready` → `200` (0,25 s, `database: up`, `redis: up`) (`testing/evidence/20261212-final-acceptance/c1_deploy_staging.txt`) | — | **`PASS`** |
| **C2** | 100% năm phân hệ (Mục 2.2) cho 3 vai trò; EduZ chỉ là điểm mở rộng | Luồng đầu–cuối: tạo lô AI/import → C1/C2 → giao việc → GV A → GV B → C3 → import → mở kỳ → thi CAT → kết quả/báo cáo; 0 Blocker/Critical | **Luồng đầu–cuối chạy thật trên Staging `44bd3d3`/`855b4e8` ngày 12/12:** lô AI `M9 Final 1 (Vocab A2)` (10 câu, C1 xong) → giao GV A và GV B (chặn A = B: `409 CONFIRMER_IN_REVIEW_GROUP`) → GV A duyệt 10/10 (GV A mở trang GV B: `403 NOT_ASSIGNED`) → GV B xác nhận tất cả ở chế độ chỉ đọc → Admin kiểm cuối C3 (không còn cờ mềm) → import, lô `Hoàn tất`, ngân hàng 611 câu → kỳ thi `Đang mở` → SV thi 15 câu (`SE_THRESHOLD`, C1+) → S05/S06 → báo cáo S12 và CSV. F-10 (AI gán `topicTag`) xác nhận trên lô tạo bằng giao diện. **11/11 defect `Verified`, 0 Blocker/Critical** (`testing/evidence/20261212-final-acceptance/C2_*.png`, `testing/evidence/20261212-final-acceptance/README.md`) | — | **`PASS`** |
| **C3** | ≥ 250 câu `FINAL_APPROVED` (`VOCABULARY`+`GRAMMAR`, `irt_b ∈ [-4,+4]`, phủ `PRE_A1`…`C1_PLUS`), mỗi câu có lời giải | CAT chỉ chọn `FINAL_APPROVED` (guard ở tầng Repository); payload lúc thi không lộ `correctAnswer`, `irtB` hay lời giải | **R-03 trên Staging ngày 12/12 sau khi import lô AI:** **611** câu `FINAL_APPROVED` (VOCABULARY 347, GRAMMAR 264), `irt_b` từ −4,00 đến +3,905, đủ 6 mức CEFR; **611/611 có lời giải**, 0 rỗng (`testing/evidence/20261212-final-acceptance/r03_final_after_import_readonly.out.txt`). STU_027 xác nhận payload `next-item` chỉ có `id, content, options, skill, cefrTarget` và `/review` bị chặn `400` khi phiên chưa xong. **Lưu ý:** phủ CEFR mỏng ở hai đầu (`PRE_A1` 6, `C1_PLUS` 6, GRAMMAR `B2` 9 câu); 34 câu lô "Dữ liệu giả để dev/test" còn trong ngân hàng và có phương án lộ đáp án (`OBS-03`) | Nhóm quyết định có gỡ 34 câu dữ liệu giả (thao tác ghi DB) | **`PASS`** (kèm lưu ý `OBS-03`) |
| **C4** | RBAC và kiểm tra quyền sở hữu ở server, argon2, OTP băm trong Redis, rate-limit, M2M fail-closed, audit bất biến `item_review_events` | 0 secret (gitleaks, CodeQL); các ca `401`/`403`/IDOR/`429` bị chặn và có test | gitleaks và CodeQL xanh trên `develop` cuối (BE `48930929553`, FE `48931041096`). **R-11 chạy lại trên Staging `44bd3d3` ngày 12/12 (`testing/evidence/20261212-final-acceptance/r11_c4_security_44bd3d3.json`):** không token → `401`; GV gọi `/item-batches` → `403`; SV tạo kỳ thi → `403`; SV xem kết quả/review phiên của SV khác (IDOR) → `403`/`403`; GV gọi `/sessions/:id/result` (`Q2`) → `403`; SV xem hồ sơ MSSV khác (`QĐ #32`) → `404`; MSSV không tồn tại và sai định dạng → cùng `404`; EduZ không key/sai key (`Q-02`) → `401`/`401`; endpoint lời giải rời (`Q-01`) → `404`; đăng nhập sai liên tiếp → `429` ở lần thứ 6. Ngoại lệ `DG-03`, `Q-04` | — | **`PASS`** (kèm ngoại lệ đã chốt) |
| **C5** | Đồng bộ code ↔ SRS `.md`/`.docx` ↔ sơ đồ ↔ OpenAPI ↔ test ↔ `AI_USAGE_LOG` ↔ báo cáo tuần trên `0.docs` | Số liệu nghiệm thu trích từ log chạy thật, ghi kèm SHA | Số đo cuối ghi kèm SHA `develop` và run ID. `COMMITMENT_BASELINE.md`, `TRACKING.md`, `DEFECT_LOG.md`, `cases/*.yaml`, `TLCN_TestCases.xlsx`, `DECISIONS_LOG`, weekly-log `Tuan-13` và `AI_USAGE_LOG` (G4) đã đồng bộ; đợt Phương án 1B `13/12/2026` sửa `M1` (`SESSION_ITEM_MISMATCH`), `B1` allowlist, kiểm chứng local `AUTH_013` bước 3–4 và đồng bộ root/tracking docs trước merge `main`. 8 GitHub Issues defect chuyển `status:verified`, đóng, có bình luận kèm ảnh (12/12). SRS `.md`/`.docx` đã đổi sang tên đề tài theo phiếu đăng ký (12/12, bản cũ ở `_ARCHIVE_20261212/`). **Còn mở:** chưa có xác nhận GVHD cho G1 và G2 | GVHD xác nhận G1 và báo cáo tuần (G2) | `PARTIAL` |

---

## 4. Bộ Metric định lượng (`M1–M11`)

**Trạng thái dùng trong bảng:**
- `PASS`: có số đo thật, đạt ngưỡng, có nguồn chạy lại được.
- `PARTIAL`: một phần đạt, hoặc còn bước merge/UAT/bổ sung mẫu.
- `BLOCKED`: cần chạy kịch bản thực tế trên Staging mới hoàn tất.
- `chưa đo`: đã có phương pháp đo rõ ràng, chưa trích xuất số đo cuối theo điều kiện mới.

### 4.1. Nhóm A — Website & Hạ tầng

| Mã & tên | Ngưỡng cam kết thực tiễn | Công cụ & cách đo thật | Số đo hiện có & trạng thái |
|---|---|---|---|
| **M1** — Thời gian tải trang chính (LCP) | **LCP p75 < 2,5 s** trên 3 trang: `/login`, `/student/dashboard`, trang làm bài thuộc nhóm `(exam)` | Lighthouse (CLI hoặc DevTools), preset **desktop**, trên Staging HTTPS. Mỗi trang: 1 lần làm nóng, sau đó **5 lần đo**, lấy **p75** (giá trị thứ 4 khi xếp tăng dần). Lần đo nào có **TTFB > 1 s** do mạng hoặc Tunnel thì ghi chú và đo lại, tối đa 2 lần. Lưu file JSON của Lighthouse vào `testing/evidence/m1/`. Lệnh: R-01 | **Đo thực tế 11/12/2026 trên `https://staging.adaptiveplacementtest.id.vn` (`BE@50eebc2`/`FE@b836cd8`), đúng điều kiện 1 warm-up + 5 lần đo (18 file JSON tại `testing/evidence/m1/`):** `/login` **p75 = 400 ms** (Score 100, TTFB 172–283 ms); `/student/dashboard` **p75 = 1159 ms** (Score 98, TTFB 249–466 ms); `/student/exams/[roundId]/take` **p75 = 734 ms** (Score 99–100, TTFB 127–157 ms). **3/3 trang < 2,5 s** → **`PASS`** |
| **M2** — Độ trễ API lõi | `POST /sessions/:id/responses` và `GET /sessions/:id/next-item`: **p95 < 300 ms** phía server. `ComputeEapUseCase`: **< 50 ms**/lần | API: script đo trên Staging với phiên thi `IN_PROGRESS` (R-02). EAP: spec tái lập `compute-eap.benchmark.spec.ts` chạy `ComputeEapUseCase` 1.000 lượt × 25 câu (R-02b) | **API CAT đo thật trên Staging (11/12, `50eebc2`, phiên thi 17 câu `SE_THRESHOLD`):** `GET /next-item` avg 123,61 ms, **p95 = 176,32 ms**; `POST /responses` avg 141,83 ms, **p95 = 241,24 ms** (`< 300 ms`). **EAP tái lập được trong repo (`backend#31` `2c480dd`, CI `48853531205`):** local avg **0,094–0,096 ms**, p50 0,084 ms, **p95 = 0,148 ms** (`< 50 ms`; lần đo 11/12 trên `50eebc2`: avg 0,0783 ms, p95 0,1347 ms) → **`PASS`** |
| **M3** — Test đạt (Unit / Integration-E2E / UAT) & lỗi tồn đọng | **100% pass CI cuối** (`0 skipped` E2E BE); **0 Blocker/Critical**; UAT: 101 TC đã thực thi, 11/11 defect `Verified` | `gh run list --branch develop`; log bước `test:cov`, `test:e2e`, job Playwright `e2e`; `testing/DEFECT_LOG.md`; `testing/output/TLCN_TestCases.xlsx` (R-04) | **CI tự động trên `develop` / `main` cuối:** BE `44bd3d3` (`develop` run `48930929521`) & `1138825` (`main` run `49069681150`): **771/771 unit + 59/59 E2E (`0 skipped`)**; FE `855b4e8` (`develop` run `48931041064`) & `6bec884` (`main` run `49070268622`): **380/380 unit + 6/6 Playwright** ✅. **0 Blocker/Critical. Defect: 11/11 `Verified`** (`DEF-023..025` Đăng; `DEF-001..003`, `DEF-021`, `DEF-022`, `DEF-026`, `DEF-028`, `DEF-029` Phương, 12/12). **UAT (101 TC):** **101/101 `Pass`** (Staging `12/12` + Playwright local `13/12` cho `AUTH_013` bước 3–4, `STU_028` bước 1 và `TCH_025` bước 4; bằng chứng `testing/evidence/20261213-local-verify/`) → **`PASS`** |
| **M4** — Code coverage | **Lines ≥ 70% cho từng module** trong 7 module lõi BE: `cat-engine`, `test-session`, `exam-round`, `item-generation`, `auth`, `user-admin`, `user-import`. Số liệu lấy từ `lcov.info` của artifact CI `coverage-backend`. Branches chỉ báo cáo tham khảo | `npm run test:cov` (`@vitest/coverage-v8`) trong CI. Tải artifact về rồi cộng `LH/LF` theo thư mục module (R-05) | Artifact CI run `48930929521` (`develop@44bd3d3`), tổng Lines **80,11%** (4024/5023), Branches 71,22%. Theo module: `user-admin` 98,16; `test-session` 97,55; `auth` 92,98; `cat-engine` 92,38; `user-import` 88,99; `exam-round` 78,52; `item-generation` 74,11 (Branches 65,60, thấp nhất). **7/7 module ≥ 70% Lines** → **`PASS`** (`testing/evidence/20261212-final-acceptance/m4_coverage_develop_44bd3d3.txt`) |
| **M5** — Uptime Staging | **≥ 99%** trong một **cửa sổ 72h liên tục** bao trùm buổi thi thử và ngày bảo vệ. Không cam kết SLA 24/7 cả học kỳ | UptimeRobot hoặc BetterStack (gói miễn phí), probe **5 phút**/lần vào `https://staging.adaptiveplacementtest.id.vn/api/v1/ready`. `ready` kiểm cả PostgreSQL (`SELECT 1`) và Redis, trả `503` khi một trong hai lỗi. 72h tương ứng 864 lần probe; 99% cho phép tối đa 8 lần lỗi. Xuất báo cáo PDF/CSV (R-06) | Probe 30/11 đạt 100% nhưng chỉ 22,17 h, không đủ cửa sổ 72 h. Đến 12/12 **chưa bật monitor 72 h**, nên chưa có số đo theo đúng điều kiện → **`PARTIAL`** *(việc con người phải làm: bật UptimeRobot probe 5 phút vào `/api/v1/ready`, chờ đủ 72 h liên tục rồi xuất báo cáo)* |

### 4.2. Nhóm B — Tích hợp AI (pipeline sinh lô + kiểm định đa tầng C1/C2/C3 + lời giải dùng chung qua `llm-gateway`; không có chatbot trong lúc thi)

| Mã & tên | Ngưỡng cam kết thực tiễn | Công cụ & cách đo thật | Số đo hiện có & trạng thái |
|---|---|---|---|
| **M9** — Thời gian phản hồi tác vụ AI (sinh lô kèm lời giải) | Lô chuẩn **10 câu** (1 chunk). **Trung vị ≤ 30 s** trên **≥ 3 lô** đạt ở lần thử đầu không bị nghẽn `503` từ API free-tier (`attempts = 1`); các lô phát sinh retry (`attempts > 1`) hoặc `FAILED` do `503` được ghi nhận riêng để đánh giá khả năng chịu lỗi/fallback *(điều chỉnh 12/12, chờ Phương đồng thuận trước khi ký G1)*. Thời gian bước kiểm (`CHECK`) ghi riêng, không gộp vào ngưỡng | SQL R-07 trên `item_batch_jobs` (`kind='GENERATE'`, `status='DONE'`), tách riêng `attempts = 1` và `attempts > 1`, lấy `updated_at − created_at`. Số này gồm cả thời gian job chờ trong hàng đợi, nên là cận trên. Repo **không có** cột `generation_duration_sec`. Cấu hình gateway lai: Gemini `gemini-3.5-flash-lite` + Groq `openai/gpt-oss-20b`. | **R-07 trên Staging ngày 12/12 (`testing/evidence/20261212-final-acceptance/r07_r08_final_readonly.out.txt`):** nhóm `attempts = 1` có **4 lô**: Pilot Batch 2 `7,88 s`; M9 Final 1 (Vocab A2) `4,65 s`; M9 Final 2 (Grammar B1) `6,90 s`; M9 Final 3 (tạo qua giao diện, Vocab B1) `21,97 s` → **trung vị `7,39 s`** (`≤ 30 s`). Ghi nhận riêng: nhóm `attempts > 1` có 2 lô (`50,08 s`, `79,90 s`, trung vị `64,99 s`); Pilot Batch 1 có job `FAILED` sau 3 lần thử (`PROCESSING_FAILED`, `78,47 s`), nhưng lô vẫn ở trạng thái `GENERATING` (`OBS-02`). Bước `CHECK` trên 6 lô: trung vị `15,83 s` → **`PASS`** |
| **M10** — Tỉ lệ câu AI đạt kiểm định kỹ thuật tự động tầng `C1` *(Cách 3, điều chỉnh 12/12)* | **≥ 80%** câu đạt trên mẫu **≥ 30 câu** lấy từ **≥ 3 lô** AI (`source = 'AI_GENERATED'`, đã hoàn tất cả `GENERATE` và `CHECK`). Câu **"đạt"** phải đồng thời thỏa: (1) hợp lệ schema (`checkGeneratedBatch`, 4 đáp án A–D khác nhau, 1 đáp án đúng, có lời giải, `irt_b ∈ [-4, 4]`); (2) **không bị loại cứng** bởi lọc trùng `T1`/`T2` (`items.status <> 'AI_REJECTED'`); (3) **đạt kiểm định chéo độc lập `G5`** (`item_check_results` tại `checkpoint = 'C1'` có `level = 'PASS'` và `'INDEPENDENT_ANSWER_CHECKED' = ANY(reason_codes)` — tức model khác họ Groq `openai/gpt-oss-20b` tự giải 2 lượt đồng thuận cả đáp án lẫn lời giải). *Giới hạn học thuật:* nhóm 2 SV CNPM không đủ chuyên môn Ngôn ngữ Anh để tự thẩm định sư phạm; thẩm định bởi giảng viên tiếng Anh chuyển `[KL]`; luồng duyệt 2 vòng GV A/B vẫn kiểm chứng chức năng ở `C2`/`M3` | SQL R-08 trên `items` ⋈ `item_batches` ⋈ `item_check_results` (`checkpoint = 'C1'`, chỉ đọc `READ ONLY`). Tự động 100%, trích xuất cùng phân bố chi tiết `T1` (`DUPLICATE_EXACT`), `T2` (`DUPLICATE_NEAR`/`DUPLICATE_NEAR_SUSPECT`), `T3` (`DUPLICATE_SEMANTIC_SUSPECT`) và `G5` (`INDEPENDENT_ANSWER_CHECKED`/`INDEPENDENT_ANSWER_MISMATCH`). Bắt buộc `missing_g5 = 0` | **R-08 trên Staging ngày 12/12 (`testing/evidence/20261212-final-acceptance/r07_r08_final_readonly.out.txt`):** **6 lô AI, 60 câu**: 4 câu bị loại cứng T1/T2 (`DUPLICATE_NEAR`), **55 câu đạt `G5 PASS`**, 1 câu G5 `MISMATCH` (soft), **`missing_g5 = 0`** → **tỉ lệ đạt 91,67%** (`≥ 80%`). Phân bố cờ C1: PASS `INDEPENDENT_ANSWER_CHECKED` 55; SOFT `DUPLICATE_NEAR_SUSPECT` 2; SOFT `DUPLICATE_SEMANTIC_SUSPECT` 2; SOFT `INDEPENDENT_ANSWER_MISMATCH` 1; HARD `DUPLICATE_NEAR` 4. *(Trên riêng 3 lô Pilot: 29/30 = 96,67%.)* → **`PASS`** |
| **M11** — Độ phủ lời giải & độ trễ trả hồ sơ sau thi | **100%** câu `FINAL_APPROVED` có dòng trong `explanations` với nội dung khác rỗng, không dùng chuỗi dự phòng tĩnh (theo `COMMITMENT_BASELINE.md`). **Profile/kết quả p95 < 500 ms** | Độ phủ: SQL R-03 (phần lời giải). Độ trễ: đo `GET /api/v1/placement-profiles/me` và `GET /api/v1/sessions/:id/result` bằng R-02 (≥ 50 lượt) | **Độ phủ: 611/611 = 100%** (R-03 chạy lại ngày 12/12 sau khi import lô AI; 0 lời giải rỗng hoặc thiếu, `testing/evidence/20261212-final-acceptance/r03_final_after_import_readonly.out.txt`). **Độ trễ đo thật trên Staging (11/12, 50/50 lượt `200 OK`):** `GET /api/v1/placement-profiles/me` avg 149,53 ms, **p95 = 251,46 ms**; `GET /api/v1/sessions/:id/result` avg 96,33 ms, **p95 = 116,99 ms** (`< 500 ms`). Tổng: **`PASS`** |

### 4.3. Nhóm C — Đặc thù học thuật CAT–Rasch (1PL)

| Mã & tên | Ngưỡng cam kết thực tiễn | Công cụ & cách đo thật | Số đo hiện có & trạng thái |
|---|---|---|---|
| **M6** — Số câu trung bình đến khi dừng | **≤ 20 câu** trung bình; tối đa 25 | (a) Script mô phỏng tất định `npm run simulate:cat` (`backend/scripts/simulate-cat.ts`, R-09) chạy N = 200 thí sinh ảo trên `CatEngineService`/`ComputeEapUseCase` thật (`seed=20261211`, 250 câu `[-4, +4]`, Randomized Top-5, `SE < 0.45`). (b) Phiên thật: SQL R-10 đếm `session_responses` của mỗi phiên `COMPLETED` | **Mô phỏng tái lập được (`npm run simulate:cat`, `seed=20261211`, N=200, có trong `develop@44bd3d3`):** trung bình **17,91 câu** (`≤ 20`, tối đa `21`, `0%` chạm trần 25, `RMSE = 0,4524`, `CEFR ±1 = 99,5%`). **Phiên thật trên Staging (R-10 ngày 12/12, `testing/evidence/20261212-final-acceptance/r10_readonly.out.txt`):** 5 phiên `COMPLETED`, trung bình **13,80 câu**, tối đa 17 → **`PASS`** |
| **M7** — Hội tụ `SE(θ) < 0.45` & 3 ca SRS 4.3 + Outlier Early Stop | **≥ 85%** phiên dừng vì `SE_THRESHOLD`. **Pass 3/3 ca SRS 4.3** (toàn đúng, toàn sai, xen kẽ) và các ca Outlier (θ > 1,5 hoặc θ < −2,5, đã làm ≥ 8 câu, `ΔSE < 0.01` trong 3 câu liên tiếp) | Unit test `cat-engine.service.spec.ts` (3 ca SRS 4.3, 7 ca Outlier/biên) và `compute-eap.use-case.spec.ts` chạy trong CI. Tỉ lệ dừng: `npm run simulate:cat` (R-09) và SQL R-10 trên phiên thật | **Phần test:** pass trong CI `develop@44bd3d3` (`48930929521`). **Phần tỉ lệ:** mô phỏng N=200 có **98,5%** dừng vì `SE_THRESHOLD` (`≥ 85%`), 1,5% `ITEM_BANK_BOUNDARY`. **Phiên thật (R-10 ngày 12/12):** 4/5 phiên = 80% dừng `SE_THRESHOLD`; phiên còn lại là phiên `TIMEOUT` nhóm cố ý tạo để kiểm `DEF-022`; nếu chỉ tính phiên dừng tự nhiên thì 4/4. **Kiểm trên Staging (`DEF-026`):** phiên trả lời sai hết có θ < −2,5 từ câu 10 nhưng `|ΔSE| ≥ 0,023`, nên không dừng sớm; dừng `SE_THRESHOLD` ở câu 15 (SE = 0,4488). Nhánh dừng sớm khi `ΔSE < 0.01` chưa tái hiện được trên ngân hàng Staging, chỉ có bằng chứng unit test → **`PASS`** *(theo mô phỏng; mẫu phiên thật nhỏ, ghi rõ ở trên)* |
| **M8** — Phục hồi phiên Redis ↔ PostgreSQL & khóa nguyên tử chống trùng câu | **100%** khôi phục đúng `theta`, `se`, `lastSkillPicked`, `itemsAdministered` sau khi mất key Redis (TTL `REDIS_TTL_SECONDS` mặc định 7200 s). `next-item` gọi đồng thời **không cấp 2 câu khác nhau** cho cùng một phiên | E2E `test/test-session-redis-recovery.e2e-spec.ts` trên Redis/Postgres thật trong CI. Unit `redis-recovery.spec.ts`. Khóa `SET session:{id}:next-item-lock <token> PX 5000 NX` (`P1`, `backend#30` `50eebc2`) có unit test ở `redis-session-cache.service.spec.ts` và `test-session.controller.spec.ts`. Thử trên Staging: R-12 | Recovery E2E **pass trên CI** (`48762485771` & `48853531205`). **Khóa nguyên tử đo thật trên Staging (11/12, R-12 bước 2):** gửi 2 request `GET /sessions/:id/next-item` đồng thời (`Promise.all`), cả 2 trả `200 OK` (`248 ms` & `276 ms`) với **cùng 1 `itemId`** (`1a9f89e6-2c3d-5e5b-9328-eb098fda6ccb`) → **`PASS`** |

### 4.4. Tổng hợp (nghiệm thu cuối `2026-12-12`, `BE@44bd3d3`, `FE@855b4e8`)

| Trạng thái | Số lượng | Hạng mục |
|---|---|---|
| `PASS` | **13** | `C1`, `C2`, `C3`, `C4`, `M1`, `M2`, `M4`, `M6`, `M7`, `M8`, `M9`, `M10`, `M11` |
| `PARTIAL` | **3** | `C5` *(chưa có xác nhận GVHD cho G1/G2)*, `M3` *(CI 100%, 11/11 defect `Verified`; UAT 99/101 `Pass`, 2 TC `Suspended` vì thiếu SV chỉ có phiên bỏ dở)*, `M5` *(chưa bật monitor 72 h, không có số đo)* |
| `BLOCKED` | **0** | — |
| `chưa đo` | **0** | — *(`M5` có phương pháp nhưng chưa có cửa sổ đo; xếp vào `PARTIAL` như các bản trước)* |
| `FAIL` | **0** | — |

> **Thay đổi khi chốt bản chính thức (`2026-12-12`, Phương):** merge 3 PR vào `develop` và deploy SHA cuối; `C2` `BLOCKED` → `PASS` (luồng đầu–cuối chạy thật); `M9` `PARTIAL` → `PASS` (4 lô `attempts = 1`, trung vị 7,39 s); `M10` `chưa đo` → `PASS` (91,67% trên 60 câu, 6 lô); `M3` vẫn `PARTIAL` nhưng chỉ còn 2 bước; `C4`, `M4`, `M6`, `M7`, `M11` đo lại trên SHA cuối.

> **Thay đổi từ v2.0 (`2026-12-11`) sang v2.1 (`2026-12-12`):**
> - **`M2`, `M6`, `M7`:** hoàn tất script/spec tái lập trong repo (`backend#31`, `2c480dd`), chạy tự động trong CI và tái lập tất định 100%.
> - **`M3`:** gỡ bỏ nguyên nhân skip 11 file E2E backend (`59/59 pass, 0 skipped` trên CI run `48853531205`) và đưa Playwright E2E `flows.spec.ts` (`6/6 pass`, CI run `48853544882`) vào CI frontend; còn chờ merge 3 PR vào `develop` và chạy UAT 7 TC + re-test 11 defect.
> - **`M9`:** chốt đề xuất tách ngưỡng `≤ 30 s` cho nhóm `attempts = 1` (không bị nghẽn `503` free-tier), ghi nhận riêng retry/fallback; chuyển từ `FAIL` sang `PARTIAL` (cần thêm ≥ 2 lô `attempts = 1`).
> - **`M10`:** đổi định nghĩa sang **Cách 3** (kiểm định kỹ thuật tự động tầng `C1`: schema + `T1`/`T2` + giải độc lập 2 lượt `G5` trên Groq `openai/gpt-oss-20b` đạt `level = 'PASS'` ≥ 80% trên ≥ 30 câu từ ≥ 3 lô), cập nhật SQL `R-08` tương ứng và ghi rõ giới hạn học thuật `[KL]`; gỡ nút thắt `BLOCKED` (không cần chuyên môn Ngôn ngữ Anh để đo), chuyển sang `chưa đo` chờ chạy SQL `R-08`.

---

## 5. Phụ lục A — Runbook nghiệm thu (chạy trong 1 buổi)

> **An toàn:** các lệnh dưới đây chỉ đọc, ngoại trừ R-07 (tạo lô AI trên Staging, tốn quota) và R-12 (tạo phiên thi). **Không** chạy `run-local.ps1`, migration hay seed trên DB Staging khi chưa đọc kỹ. Không ghi mật khẩu, API key hay IP máy chủ vào file bằng chứng.

**R-00 — Ghi baseline**
```bash
for r in 0.docs backend frontend; do git -C $r rev-parse --short HEAD; git -C $r status -sb | head -1; done
```

**R-01 — M1 LCP** (`npm i -g lighthouse`; trang cần đăng nhập thì đo qua DevTools > Lighthouse bằng phiên đã đăng nhập)
```bash
URL=https://staging.adaptiveplacementtest.id.vn/login
lighthouse "$URL" --preset=desktop --only-categories=performance --output=json --output-path=./warmup.json --quiet
for i in 1 2 3 4 5; do lighthouse "$URL" --preset=desktop --only-categories=performance --output=json --output-path=./lcp-$i.json --quiet; done
node -e 'const v=[1,2,3,4,5].map(i=>require(`./lcp-${i}.json`).audits["largest-contentful-paint"].numericValue).sort((a,b)=>a-b);console.log(v,"p75=",v[3])'
```

**R-02 — M2/M11 độ trễ API** (token lấy từ cookie phiên của tài khoản thử; không lưu token vào repo)
```bash
npx autocannon -c 1 -a 50 -H "Cookie: <cookie>" https://staging.adaptiveplacementtest.id.vn/api/v1/placement-profiles/me
# next-item/responses: gọi theo chuỗi trong một phiên IN_PROGRESS (mỗi câu: GET next-item → POST responses), ghi thời gian từng request rồi tính p95
```

**R-02b — M2 benchmark EAP** *(đã commit trong `backend#31` `2c480dd`)*
```bash
cd backend
npx vitest run src/modules/cat-engine/application/use-cases/compute-eap.benchmark.spec.ts
# Chạy 1.000 lượt × 25 câu trên ComputeEapUseCase thật (seed=20261211), in avg / p50 / p95 và assert avg < 50 ms
```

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
-- Staging 11/12 (READ ONLY): lần 2 (sau bổ sung lời giải seed) final_approved 601, missing_explanation 0, empty_explanation 0
```

**R-04 — M3 kết quả CI & UAT**
```bash
gh run list -R AdaptivePlacementTestSystem/backend  --branch develop --limit 3
gh run list -R AdaptivePlacementTestSystem/frontend --branch develop --limit 3
gh run view <run-id-be> -R AdaptivePlacementTestSystem/backend  --log | grep -E "Test Files|Tests "
gh run view <run-id-fe> -R AdaptivePlacementTestSystem/frontend --log | grep -E "Test Files|Tests |passed|flows\.spec"
python 0.docs/testing/scripts/export_defect_log.py   # đọc script trước khi chạy
```

**R-05 — M4 coverage theo module từ artifact CI**
```bash
gh run download <run-id> -R AdaptivePlacementTestSystem/backend -n coverage-backend -D ./cov
node -e 'const t=require("fs").readFileSync("./cov/lcov.info","utf8");const m={};let k;for(const l of t.split(/\r?\n/)){if(l.startsWith("SF:"))k=(l.replace(/\\/g,"/").match(/src\/modules\/([^/]+)/)||[])[1];if(!k)continue;m[k]=m[k]||{lf:0,lh:0};if(l.startsWith("LF:"))m[k].lf+=+l.slice(3);if(l.startsWith("LH:"))m[k].lh+=+l.slice(3);}for(const[x,v]of Object.entries(m))console.log(x,(100*v.lh/v.lf).toFixed(2))'
```

**R-06 — M5 uptime:** tạo monitor HTTP(s) vào `https://staging.adaptiveplacementtest.id.vn/api/v1/ready`, chu kỳ 5 phút, bắt đầu trước buổi thi thử ≥ 72h hoặc phủ đủ 72h liên tục quanh buổi thi thử và ngày bảo vệ. Xuất báo cáo PDF/CSV kèm số lần probe và số lần lỗi. Kiểm tay: `curl -s -o /dev/null -w "%{http_code} %{time_total}\n" https://staging.adaptiveplacementtest.id.vn/api/v1/ready`.

**R-07 — M9 thời gian sinh lô** (sau khi Admin tạo ≥ 3 lô AI × 10 câu; chạy `READ ONLY`)
```sql
SELECT b.id, b.requested_count, j.kind, j.status, j.attempts, j.last_error,
       ROUND(EXTRACT(EPOCH FROM (j.updated_at - j.created_at))::numeric, 2) AS seconds
FROM item_batch_jobs j JOIN item_batches b ON b.id = j.batch_id
WHERE b.source = 'AI_GENERATED' AND b.requested_count = 10
ORDER BY j.created_at DESC;
-- Ngưỡng M9 (điều chỉnh 12/12): trung vị seconds (kind='GENERATE', status='DONE', attempts=1) ≤ 30 trên ≥ 3 lô.
-- Các job attempts > 1 hoặc status='FAILED' do 503 free-tier được tổng hợp riêng cùng last_error để chứng minh chịu lỗi/fallback.
```

**R-08 — M10 tỉ lệ câu AI đạt kiểm định kỹ thuật tự động tầng `C1`** *(Cách 3, chạy `READ ONLY` sau khi ≥ 3 lô AI của R-07 hoàn tất job `CHECK`)*
```sql
-- (1) Tỉ lệ câu vượt qua đồng thời lọc cứng T1/T2 và kiểm định chéo G5 (Groq openai/gpt-oss-20b đồng thuận 2 lượt)
WITH sample_items AS (
  SELECT i.id, i.batch_id, i.status, i.content_hash
  FROM items i
  JOIN item_batches b ON b.id = i.batch_id
  WHERE b.source = 'AI_GENERATED'
    AND b.id IN (<3+ batch ids đã DONE cả GENERATE và CHECK>)
),
g5_latest AS (
  SELECT DISTINCT ON (r.item_id)
         r.item_id, r.level, r.reason_codes
  FROM item_check_results r
  JOIN sample_items s ON s.id = r.item_id
  WHERE r.checkpoint = 'C1'
    AND 'INDEPENDENT_ANSWER_CHECKED' = ANY(r.reason_codes)
  ORDER BY r.item_id, r.checked_at DESC
)
SELECT COUNT(*) AS total_items,
       COUNT(*) FILTER (WHERE s.status = 'AI_REJECTED') AS hard_rejected_t1_t2,
       COUNT(*) FILTER (WHERE s.status <> 'AI_REJECTED' AND g.level = 'PASS') AS c1_g5_passed,
       COUNT(*) FILTER (WHERE s.status <> 'AI_REJECTED' AND g.level = 'SOFT') AS g5_mismatch_soft,
       COUNT(*) FILTER (WHERE s.status <> 'AI_REJECTED' AND g.item_id IS NULL) AS missing_g5,
       ROUND(
         100.0 * COUNT(*) FILTER (WHERE s.status <> 'AI_REJECTED' AND g.level = 'PASS')
         / NULLIF(COUNT(*), 0),
         2
       ) AS pass_rate_pct
FROM sample_items s
LEFT JOIN g5_latest g ON g.item_id = s.id;
-- Đạt M10: total_items ≥ 30 (từ ≥ 3 lô), missing_g5 = 0, pass_rate_pct ≥ 80.00

-- (2) Phân bố chi tiết cờ kiểm tra C1 theo loại (T1/T2/T3/G5) để đính kèm báo cáo
SELECT r.checkpoint, r.level, unnest(r.reason_codes) AS reason_code, COUNT(*) AS cnt
FROM item_check_results r
JOIN items i ON i.id = r.item_id
WHERE i.batch_id IN (<3+ batch ids>)
  AND r.checkpoint = 'C1'
GROUP BY 1, 2, 3
ORDER BY 1, 2, 3;
```

**R-09 — M6/M7 mô phỏng CAT N = 200 tất định** *(đã commit trong `backend#31` `2c480dd`)*
```bash
cd backend
npm run simulate:cat
# Mặc định: --seed=20261211 --students=200 --bank=250 (dùng đúng CatEngineService & ComputeEapUseCase thật)
# In ra: avgItems, maxItems, % SE_THRESHOLD, % OUTLIER_EARLY_STOP, % ITEM_BANK_BOUNDARY, % MAX_ITEMS, RMSE, CEFR exact, CEFR ±1
```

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

| # | Việc | Gỡ metric | Người phụ trách | Trạng thái (`12/12`) |
|---|---|---|---|---|
| 1 | Deploy `develop` lên Staging, kiểm HTTPS công khai, bật monitor 72h (R-06) | C1, M5 | Phương | ✅ `C1` xong trên `44bd3d3`/`855b4e8` (12/12); ⬜ còn bật monitor 72h (`M5`) |
| 2 | Commit script mô phỏng N=200 (`R-09`) và spec benchmark EAP (`R-02b`) | M2, M6, M7 | Đăng | ✅ Đã merge `backend#31` → `develop@44bd3d3` (12/12) |
| 3 | Mở khóa điều kiện `safe` cho 11 file E2E backend trên CI (`0 skipped`) và đưa Playwright `flows.spec.ts` vào CI frontend | M3 | Đăng | ✅ Đã merge `backend#31` và `frontend#26` (12/12); CI `develop` xanh (`48930929521`, `48931041064`) |
| 4 | SQL R-03 trên Staging, ghi quyết định đợt bổ sung lời giải seed, cân nhắc tăng câu ở mức CEFR mỏng & dọn 34 câu dữ liệu giả | C3 | Phương | ✅ `C3` `PASS` (`611/611`, 12/12). Quyết định đợt bổ sung lời giải seed ghi ở `DECISIONS_LOG`; ⬜ việc gỡ 34 câu dữ liệu giả chờ nhóm quyết định (`OBS-03`) |
| 5 | Đo bổ sung ≥ 2 lô AI × 10 câu ở khung giờ ít nghẽn (`attempts = 1` cho `M9`, R-07) và chạy SQL `R-08` mới trên ≥ 3 lô (≥ 30 câu đã `CHECK`) cho `M10` | M9, M10 | Phương (Admin / DB Staging) | ✅ Xong 12/12: `M9` 4 lô `attempts = 1`, trung vị 7,39 s; `M10` 91,67% (60 câu, 6 lô) |
| 6 | Chạy 1 luồng đầu–cuối đầy đủ trên Staging (Admin tạo lô → C1 → giao GV A & GV B → duyệt 2 vòng → C3 → import → mở kỳ thi `OPEN` → SV thi CAT → kết quả/báo cáo) và lưu ảnh/log vào `testing/evidence/` | C2 | Phương (Admin/GV B) + Đăng (GV A/SV) | ✅ Xong 12/12 (`testing/evidence/20261212-final-acceptance/`) |
| 7 | Re-test 11 defect từ `Fixed` sang `Verified` trong `DEFECT_LOG.md`, chạy 7 TC hồi quy `Not executed` và xuất lại `TLCN_TestCases.xlsx` | C2, M3 | Phương (Admin) + Đăng (GV/SV) | ✅ 11/11 defect `Verified` (GitHub Issues `#21–#26`, `#28`, `#29`: `status:verified`, đã đóng, bình luận kèm ảnh); 7/7 TC hồi quy đều `Pass` (Staging `12/12` + Playwright local `13/12` cho `AUTH_013` bước 3–4, `STU_028` bước 1, `TCH_025` bước 4); xlsx đã xuất lại (**101/101 `Pass`**) |
| 8 | Bật monitor 72h liên tục trên `/api/v1/ready` (UptimeRobot/BetterStack) và xuất báo cáo PDF/CSV (R-06) | M5 | Phương | ⬜ Chưa bật monitor (`M5` giữ `PARTIAL`); hướng dẫn ở Mục 6.2 |
| 9 | Đồng thuận điều chỉnh `M9` & `M10` (Cách 3), điền thông tin hành chính (MSSV, GVHD, ngày bắt đầu), ký Gate G1, lấy xác nhận báo cáo tuần (G2), rà `AI_USAGE_LOG` (G4), cập nhật `COMMITMENT_BASELINE.md` và `04_CAM_KET_...docx` | C5, G1 | Hai thành viên + GVHD | 🟡 Nhóm đã đồng thuận `M9`/`M10` Cách 3 và chốt v2.1 (12/12); `COMMITMENT_BASELINE.md`, `04_CAM_KET_...docx` đã đồng bộ; `AI_USAGE_LOG` đã rà (G4). ⬜ Còn MSSV, GVHD, ngày bắt đầu và xác nhận GVHD (G1, G2) |

### 6.1. Checklist bàn giao nhờ Phương (Admin / VPS Staging) thực hiện nốt

> **Kết quả thực hiện (12/12/2026, Phương):** bước 1–4 đã xong (kể cả đổi nhãn và đóng 8 GitHub Issues, bình luận kèm ảnh); kết quả chi tiết ở Mục 3, Mục 4 và `testing/evidence/20261212-final-acceptance/README.md`. Bước 5 còn 2 việc con người phải làm: bật monitor 72 h cho `M5` và xin xác nhận GVHD cho G1/G2. Phần checklist gốc dưới đây giữ nguyên để đối chiếu.

> **Bối cảnh (12/12/2026):** Đăng đã hoàn tất phần kỹ thuật & kiểm định không cần quyền Admin:
> - Đã xanh CI cả 3 PR (`backend#31`: **771/771 unit + 59/59 E2E `0 skipped`**, `frontend#26`: **380/380 unit + 6/6 Playwright `flows.spec.ts`**, `0.docs#38`: tracking + bằng chứng Staging `testing/evidence/20261212-staging-verify/`).
> - Đã kiểm định trực tiếp trên Staging (`BE@50eebc2`, `FE@b836cd8`): **`C4` R-11 PASS**, **`DEF-023`/`DEF-024`/`DEF-025` → `Verified`**, **`AUTH_013` → `Pass`**, kèm xác minh phần sẵn dữ liệu của `TCH_023`, `TCH_025`, `STU_028`.
> - Hiện còn **4 mục `C2`, `M3`, `M9`, `M10`** bị chặn do cần quyền **ADMIN / SSH Staging** (và 2 mục **`C5`, `M5`** tạm để `PARTIAL`). Nhờ Phương xử lý nốt theo 5 bước gọn dưới đây (~30 phút):

1. **Review & merge 3 PR vào `develop` (gỡ phần CI của `M3`, tái lập `M2`/`M6`/`M7`):**
   - `backend#31` (`https://github.com/AdaptivePlacementTestSystem/backend/pull/31`) — CI `48853531205` đã xanh (`771/771` unit, `59/59` E2E `0 skipped`).
   - `frontend#26` (`https://github.com/AdaptivePlacementTestSystem/frontend/pull/26`) — CI `48853544882` đã xanh (`380/380` unit, `6/6` Playwright).
   - `0.docs#38` (`https://github.com/AdaptivePlacementTestSystem/0.docs/pull/38`) — rà đồng thuận đề xuất điều chỉnh **`M9`** (`attempts = 1` ≤ 30 s) và **`M10` Cách 3** (kiểm định kỹ thuật tự động `C1 + G5 PASS ≥ 80%`).
   - Sau khi merge, ghi lại run ID CI xanh trên `develop` (và chạy lại `R-05` lấy coverage `M4` trên SHA mới).
2. **Đo chốt `M9` & `M10` trên Staging (Admin + DB `READ ONLY`):**
   - **`M9`:** Đăng nhập Admin tạo bổ sung **≥ 2 lô AI × 10 câu** ở khung giờ ít nghẽn để đủ **≥ 3 lô `attempts = 1`** (hiện mới có 1/3 lô đạt `7,88 s`), rồi chạy SQL **`R-07`** (Phụ lục A) lưu kết quả vào `testing/evidence/`.
   - **`M10` (Cách 3):** Chạy truy vấn SQL **`R-08`** (`READ ONLY`, Phụ lục A) trên **≥ 3 lô AI (≥ 30 câu đã `CHECK`)** để lấy `total_items`, `hard_rejected_t1_t2`, `c1_g5_passed`, `g5_mismatch_soft`, `missing_g5`, `pass_rate_pct` (đạt khi `≥ 80%` và `missing_g5 = 0`) + bảng phân bố cờ `T1/T2/T3/G5`.
3. **Khép luồng đầu–cuối `C2` trên Staging (kèm ảnh/log vào `testing/evidence/`):**
   - Dùng 1 lô AI đã qua `C1` → giao việc cho **GV A (`teacher.demo@example.test`)** và **GV B (tài khoản `TEACHER` thứ 2)** → GV A duyệt/sửa → GV B xác nhận → Admin chạy kiểm cuối `C3` & import vào ngân hàng.
   - Tạo & mở (`OPEN`) 1 kỳ thi thử, thêm thí sinh (`student1@example.test` / `student2@example.test`) → SV thi hoàn chỉnh 1 phiên CAT → kiểm kết quả S05, review S06, báo cáo thống kê S12.
4. **Hoàn tất UAT còn lại của `M3` (re-test 8 defect + chạy 6 TC hồi quy):**
   - **5 defect Admin cần Phương verify:** `DEF-001` (`/admin/item-bank`), `DEF-002` (tải file mẫu Excel 2 dòng ví dụ), `DEF-003` (tạo lô AI không lỗi 503), `DEF-028` (nút `"Thêm thí sinh"` lẻ trên kỳ nháp), `DEF-029` (Việt hóa & khử lặp kết quả kiểm tra câu trong chi tiết lô).
   - **3 defect GV/SV cần Admin chuẩn bị dữ liệu (rồi Phương hoặc Đăng verify):**
     - `DEF-021` (`TCH_007` — cần có lô giao cho GV A `teacher.demo` để thử sửa câu trùng → `422 DUPLICATE_AFTER_EDIT`).
     - `DEF-022` (`STU_010` — cần mở 1 kỳ thi thời lượng ngắn 2–3 phút, SV làm ≥ 8 câu rồi để hết giờ → tự chốt `COMPLETED`/`TIMEOUT`).
     - `DEF-026` (`STU_015` — cần mở 1 kỳ thi `OPEN`, SV trả lời đúng/sai liên tiếp vùng biên kiểm Outlier Early Stop `ΔSE < 0.01` trong 3 câu liên tiếp).
   - **6 TC hồi quy còn `Not executed`:**
     - `TCH_024` (T2 trùng gần khi GV A sửa — chạy chung trên lô giao GV A của bước trên).
     - `STU_026` (hết giờ `< 8` câu → `ABANDONED`, đưa về Trang chủ — chạy chung trên kỳ thi thời lượng ngắn 1–2 phút).
     - `STU_027` (bảo mật đáp án/lời giải lúc đang thi & chặn `/review` khi chưa xong — chạy trong lúc SV đang làm bài kỳ `OPEN`).
     - `STU_028` (bước 2 đã Pass; bổ sung bước 1 lịch sử khi chỉ có bài bỏ dở & bước 3–4 tab `"Chỉ câu sai"` khi đúng 100%).
     - `TCH_023` (bước 1–2 chống dò MSSV đã Pass; bổ sung bước 3–4 xác nhận 1 SV thi ≥ 2 kỳ không bị đếm trùng trên `/teacher/reports`).
     - `TCH_025` (bước 1–2 CSV `Pre-A1` đã Pass; bổ sung bước 3–4 với 1 SV mức `Pre-A1` và 1 SV có phiên `ABANDONED`).
   - Cập nhật `testing/DEFECT_LOG.md` (11/11 `Verified`), `testing/cases/{student,teacher}.yaml` (101/101 đã thực thi) và chạy lại script xuất `testing/output/TLCN_TestCases.xlsx`.
5. **Hai mục tạm để `PARTIAL` (`M5`, `C5` — làm tiếp sau khi xong 4 bước trên):**
   - **`M5`:** Bật monitor 72h trên UptimeRobot/BetterStack ping `https://staging.adaptiveplacementtest.id.vn/api/v1/ready` mỗi 5 phút, xuất PDF/CSV.
   - **`C5` (Gate G1/G2/G4):** Điền MSSV, tên GVHD, ngày bắt đầu; chốt bản cam kết & xin xác nhận GVHD (G1), xác nhận báo cáo tuần (G2), rà tên/SHA còn trống ở `AI_USAGE_LOG.md` (G4), đồng bộ `COMMITMENT_BASELINE.md` và `04_CAM_KET_...docx`.

---

### 6.2. Hướng dẫn bật monitor 72 h cho `M5` (UptimeRobot, gói miễn phí)

**Mục tiêu đo:** uptime **≥ 99%** trong **72 giờ liên tục**, probe 5 phút trên `/api/v1/ready` (endpoint kiểm cả PostgreSQL và Redis, khác `/health` chỉ báo tiến trình còn sống). 72 h × 12 lần/giờ = **864 lần kiểm**; 99% cho phép tối đa **≈ 43 phút** ngừng (tương đương 8 lần kiểm thất bại).

1. **Chọn thời điểm:** cửa sổ 72 h phải bao trùm buổi thi thử hoặc ngày bảo vệ. Trong 72 h đó **không deploy**, không khởi động lại container; nếu buộc phải deploy thì ghi lại giờ và lý do.
2. **Tạo tài khoản** tại `uptimerobot.com` (gói Free: probe tối thiểu 5 phút). Email nhận cảnh báo là email cá nhân, **không ghi vào repo**.
3. **Kiểm thử trước:** mở `https://staging.adaptiveplacementtest.id.vn/api/v1/ready` trên trình duyệt, phải trả **HTTP 200**.
4. **Tạo monitor:** *+ New monitor* → loại **HTTP(s)** → *Friendly name* `APT Staging /api/v1/ready` → URL ở bước 3 → *Monitoring interval* **5 minutes** → bật cảnh báo email → *Create monitor*.
5. **Kiểm 15 phút đầu:** monitor phải hiện **Up**. Nếu báo `Down` với mã 403/503 trong khi trình duyệt mở được, có thể Cloudflare đang chặn bot: kiểm trong Cloudflare Dashboard → *Security → Events*, rồi cho phép User-Agent của UptimeRobot. Ghi giờ bắt đầu cửa sổ đo vào `TRACKING.md`.
6. **(Tùy chọn) Status page:** *Status pages* → tạo trang công khai gắn monitor trên, để đưa link vào báo cáo.
7. **Sau đủ 72 h, lưu bằng chứng** vào `testing/evidence/<ngày>-m5-uptime/`:
   - ảnh trang chi tiết monitor có **Uptime %**, khoảng thời gian, số lần/ tổng thời gian Down;
   - file log/sự kiện xuất từ UptimeRobot nếu gói đang dùng có nút *Export*; nếu không có, chụp danh sách sự kiện Up/Down;
   - ghi giờ bắt đầu và kết thúc (GMT+7). Không đưa email, API key của UptimeRobot hay IP VPS vào file.
8. **Cập nhật kết quả:** điền số đo vào dòng `M5` (Mục 4.1), Mục 4.4, `COMMITMENT_BASELINE.md`, `04_CAM_KET_...docx`, `TRACKING.md`. Đạt khi ≥ 99% thì chuyển `M5` từ `PARTIAL` sang `PASS`, không đạt thì ghi `FAIL` kèm nguyên nhân. Không điền số trước khi đủ 72 h.

---

## 7. Phân công trách nhiệm & xác nhận

| Thành viên | Phạm vi chính (theo `COMMITMENT_BASELINE.md` §5) | Metric chịu trách nhiệm đo | % khối lượng |
|---|---|---|---|
| **Huỳnh Hoài Phương** | Phân hệ Admin (`user-admin`, `user-import`, `exam-round`, `item-generation`, `llm-gateway`, `ai-explainer`), CI/CD & VPS Staging, UAT Auth/Admin, hồ sơ cam kết & tracking | `C1`, `C3`, `M1`, `M5`, `M9`, `M10` (chạy SQL `R-08` trên DB Staging), `M11` (độ phủ) | 50% |
| **Phạm Trần Thiên Đăng** | Phân hệ Student & Teacher (`auth`, `cat-engine`, `test-session`, `language-profile`, `reporting`, `item-bank` duyệt 2 vòng), thuật toán CAT (`DC-46`), UAT Student/Teacher, kiểm thử phục hồi Redis | `C2` (gồm luồng vai GV A/B + SV), `M2`, `M3`, `M4`, `M6`, `M7`, `M8`, `M10` (đối chiếu tổng hợp kết quả `R-08`), `M11` (độ trễ API) | 50% |

- Sinh viên 1 (Huỳnh Hoài Phương): _________________________ Ngày: __________
- Sinh viên 2 (Phạm Trần Thiên Đăng): _________________________ Ngày: __________
- GVHD: _________________________ Ngày: __________ *(chữ ký, email trả lời hoặc comment trên tài liệu đều hợp lệ)*
