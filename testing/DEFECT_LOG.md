# Danh sách Defect & Báo cáo lỗi chi tiết (Rubric TC2.5 — Bảng 6.2)

- **Nguồn Bug Tracker:** GitHub Issues `AdaptivePlacementTestSystem/0.docs` (label `type:defect`)
- **Thời điểm tổng hợp:** 2026-12-28 (bổ sung đối chiếu đầy đủ 24 phiếu Đợt 2 từ GitHub Issues `#59..#75`, `#78`, `#80..#85`)

## 1. Tổng hợp trạng thái Defect

| Tổng số Defect | Open | In Progress | Fixed (chờ verify) | Verified (đã đóng) | Blocker / Critical còn mở |
|---:|---:|---:|---:|---:|---:|
| **32** | 0 | 0 | 0 | 32 | **0** |

## 2. Bảng theo dõi Defect (Bug Tracker Summary)

| Defect ID | Issue | TestCase ID | Module | Summary | Severity | Priority | Reporter | Assigned To | Status | Fix PR / Commit | Regression Test Ref | Verified By & Date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DEF-021 | [#21](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/21) | TCH_007 | BE | GV vai A sửa câu hỏi trùng hoàn toàn nội dung (hoặc toàn bộ câu + phương án + giải thích) với câu đã có trong ngân hàng/lô khác nhưng hệ thống vẫn trả 200 OK và cho lưu thay vì chặn lỗi 422 DUPLICATE_AFTER_EDIT. | Major | High | dangpham258 | Chưa gán | Verified | `backend` nhánh `fix/uat-student-teacher-bugs` (`e5fe8bf`) | `backend/src/modules/item-bank/application/use-cases/review/teacher-review.spec.ts :: chặn trùng theo contentFingerprint chuẩn khi chỉnh sửa (Issue #21 / BR-27) & chặn trùng khi nội dung câu hỏi trùng nguyên văn dù contentHash khác (Issue #21 / BR-27)` | Phương — 2026-12-12, Staging `BE@44bd3d3` / `FE@855b4e8` (deploy run BE `48935275284`, FE `48935278751`): `TCH_007` sửa câu trùng nội dung bị chặn `422 DUPLICATE_AFTER_EDIT`; `TCH_024` câu gần trùng bị gắn cờ `SOFT` và cờ tự gỡ khi khôi phục nội dung. |
| DEF-022 | [#22](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/22) | STU_010 | BE | Khi thí sinh đã trả lời đủ 8 câu và đồng hồ đếm ngược về 00:00, hệ thống chuyển sang trang Kết quả /student/results/[sessionId] nhưng API trả lỗi 400 "Phiên làm bài chưa hoàn thành" thay vì tự động chấm điểm TIMEOUT và hiển thị kết quả CEFR. | Major | High | dangpham258 | Chưa gán | Verified | `backend` nhánh `fix/uat-student-teacher-bugs` (`e5fe8bf`) | `backend/src/modules/test-session/application/use-cases/get-session-result.use-case.spec.ts :: tự chốt COMPLETED + TIMEOUT khi hết giờ và đã làm >= 8 câu (Issue #22 / STU_010) & chốt ABANDONED + TIMEOUT và vẫn ném BadRequestException khi hết giờ nhưng < 8 câu (Issue #22 / STU_011)` | Phương — 2026-12-12, Staging `BE@44bd3d3` / `FE@855b4e8` (deploy run BE `48935275284`, FE `48935278751`): kỳ 5 phút, SV trả lời 8 câu rồi để hết giờ → trang tự chuyển sang Kết quả "Hết thời gian làm bài", Pre-A1 (θ −2,30, SE 0,63); DB (truy vấn READ ONLY) `COMPLETED` + `TIMEOUT`, 8 câu. Hồi quy `STU_026` (< 8 câu) → `ABANDONED` + `TIMEOUT`, không tạo hồ sơ. |
| DEF-023 | [#23](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/23) | STU_016 | BE | Khi Sinh viên mở trực tiếp /student/exams/[roundId] của kỳ thi không thuộc danh sách thí sinh, Backend ném ForbiddenException thiếu mã lỗi NOT_IN_ROUND khiến giao diện chỉ hiện thông báo chung "Bạn không có quyền thực hiện thao tác này.". | Minor | Medium | dangpham258 | Chưa gán | Verified | `backend` nhánh `fix/uat-student-teacher-bugs` (`e5fe8bf`) | `backend/src/modules/exam-round/application/use-cases/get-exam-round-detail.use-case.spec.ts :: chặn 403 NOT_IN_ROUND nếu sinh viên không thuộc danh sách kỳ thi (Issue #23)` | Đăng — 2026-12-12, Staging `BE@50eebc2` / `FE@b836cd8`: SV mở kỳ không thuộc danh sách → `403 NOT_IN_ROUND`, UI hiển thị "Bạn không thuộc danh sách thi của kỳ này.". Phương rà lại 2026-12-12 trên `BE@44bd3d3` (R-11: SV không thuộc kỳ bị chặn 403). |
| DEF-024 | [#24](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/24) | STU_002 | FE | Sau khi đồng bộ ngưỡng dừng CAT Rasch 1PL sang SE < 0.45 (PR #18 trên .docs), giao diện Frontend ở màn giới thiệu bài thi S03 và trang Kết quả S05 vẫn ghi cứng "SE < 0.35". | Minor | Medium | dangpham258 | Chưa gán | Verified | `frontend` nhánh `fix/uat-student-teacher-ui` (`f6fd787`) | `frontend/tests/unit/exam-intro.test.tsx :: hiển thị ngưỡng dừng SE < 0.45 nhất quán (Issue #24) & frontend/tests/unit/result-card.test.tsx :: hiển thị ngưỡng SE < 0.45 và enum MAX_ITEMS_REACHED/ITEM_BANK_BOUNDARY (Issue #24)` | Đăng — 2026-12-12, Staging `BE@50eebc2` / `FE@b836cd8`: S05 hiển thị "Đạt SE < 0.45", không còn "SE < 0.35". Phương rà lại 2026-12-12 trên `FE@855b4e8` (S05 của luồng C2). |
| DEF-025 | [#25](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/25) | STU_013 | FE | Khi nhấn nút "Xem giải thích chi tiết đáp án" trên trang Kết quả /student/results/[sessionId], giao diện mở Dialog tại chỗ giữ nguyên URL thay vì điều hướng sang trang /student/results/[sessionId]/review theo chuẩn tuyến Q6. | Minor | Medium | dangpham258 | Chưa gán | Verified | `frontend` nhánh `fix/uat-student-teacher-ui` (`f6fd787`) | `frontend/tests/unit/result-view.test.tsx :: render nút 'Xem giải thích chi tiết đáp án' là Link điều hướng sang /student/results/[sessionId]/review thay vì mở Dialog (Issue #25)` | Đăng — 2026-12-12, Staging `BE@50eebc2` / `FE@b836cd8`: nút "Xem giải thích chi tiết đáp án" điều hướng sang `/student/results/[sessionId]/review`, đủ 4 tab lọc. Phương rà lại 2026-12-12 trên `FE@855b4e8` (S06 của luồng C2). |
| DEF-026 | [#26](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/26) | STU_015 | BE | Nhánh Outlier Early Stop trong CheckStoppingCriterionUseCase dừng ngay tại câu thứ 8 khi θ > 1.5 hoặc θ < -2.5 mà không kiểm tra điều kiện hội tụ ΔSE < 0.01 trong 3 câu liên tiếp theo SRS Mục 4.5, đồng thời cấu hình mặc định CAT_SE_THRESHOLD trong mã nguồn vẫn là 0.35 thay vì 0.45 theo DC-46. | Major | High | dangpham258 | Chưa gán | Verified | `backend` nhánh `fix/uat-student-teacher-bugs` (`05bd5a4`) | `backend/src/modules/cat-engine/application/services/cat-engine.service.spec.ts :: checkStoppingCriterion (SRS Mục 4.5, DC-46) & fallback mặc định` (19 tests) + `backend/src/modules/test-session/application/use-cases/submit-response.use-case.spec.ts :: truyền seHistory và kiểm tra dừng sớm Outlier Early Stop` (3 tests) | Phương — 2026-12-12, Staging `BE@44bd3d3` / `FE@855b4e8` (deploy run BE `48935275284`, FE `48935278751`): phiên `7d514574` trả lời sai hết; θ < −2,5 từ câu 10 nhưng \|ΔSE\| luôn ≥ 0,023 nên Outlier Early Stop **không** kích hoạt sai; dừng `SE_THRESHOLD` ở câu 15 (SE 0,4488 < 0,45, θ −3,31) — xác nhận ngưỡng đã là 0,45. Nhánh dừng sớm khi điều kiện ΔSE < 0,01 thỏa chưa tái hiện được trên ngân hàng Staging; được bao bởi unit test (Regression Test Ref). |
| DEF-028 | [#28](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/28) | ADM_035 | FE | Trang chi tiết kỳ thi ở trạng thái Bản nháp không có nút/giao diện thêm lẻ từng sinh viên, buộc Quản trị viên phải thao tác qua luồng Import file Excel. | Major | Medium | Hphuong01675 | Hphuong01675 | Verified | `backend` PR `#26` (`0a801de`) + `frontend` PR `#22` (`ef59715`) | `backend/src/modules/exam-round/application/use-cases/admin-exam-rounds.use-case.spec.ts` & `exam-round.controller.spec.ts` (43/43 pass) + `frontend/tests/unit/exam-round-detail.test.tsx` (5/5 pass) | Phương — 2026-12-12, Staging `BE@44bd3d3` / `FE@855b4e8` (deploy run BE `48935275284`, FE `48935278751`): kỳ Bản nháp có nút "Thêm thí sinh"; thêm MSSV 23110289 thành công và hiện trong danh sách. |
| DEF-029 | [#29](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/29) | ADM_029 | FE | Khi mở 'Xem chi tiết' câu hỏi trong trang chi tiết lô, kết quả kiểm tra hiển thị mã kỹ thuật tiếng Anh thô và bị lặp nhiều dòng giống nhau. | Minor | Medium | Hphuong01675 | Hphuong01675 | Verified | `frontend` PR `#19` (`ff5f312`, `src/features/admin-item-batches/check-reason-labels.ts`, `batch-detail.tsx`) | `frontend/tests/unit/check-reason-labels.test.ts` (`formatCheckResults`: ánh xạ nhãn tiếng Việt và gộp dòng lặp) | Phương — 2026-12-12, Staging `BE@44bd3d3` / `FE@855b4e8` (deploy run BE `48935275284`, FE `48935278751`): chi tiết lô hiển thị nhãn tiếng Việt (ví dụ "Nghi trùng nội dung với câu hỏi khác"), không còn mã kỹ thuật thô `C1: DUPLICATE_NEAR_SUSPECT` và không lặp dòng. |
| DEF-059 | [#59](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/59) | N/A | BE | [DEFECT][T-C1] GV A bấm APPROVE chốt sớm lô sang READY_TO_FINALIZE/DONE, khóa chết GV B và chặn Admin Import | Critical | High | Hphuong01675 | dangpham258 | Verified | `backend` PR #43 (`24a56ce`) | `backend/src/modules/item-bank/application/use-cases/review/teacher-review.spec.ts` (chặn chốt sớm lô khi GV A bấm APPROVE) + `TCH_005`, `TCH_009`, `TCH_010`, `TCH_019` | Phương (Hphuong01675) — 2026-12-26, Staging (commit `0c31c80` / `a4a1af3`): GV A duyệt đủ 6/6 câu lô `[QA-1216] AI Multi Skill`, lô không chốt sớm; GV B hoàn tất xác nhận. |
| DEF-060 | [#60](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/60) | N/A | BE | [DEFECT][T-H1] Marker PASS (INDEPENDENT_ANSWER_CHECKED) lọt vào flags GV A/B khiến mọi câu sạch hiện 'Cảnh báo mềm' | Major | High | Hphuong01675 | dangpham258 | Verified | `backend` PR #43 (`24a56ce`) + `frontend` PR #40 (`5eeee9b`) | `backend/src/modules/item-bank/application/use-cases/review/teacher-review.spec.ts` + `frontend` `soft-flags.tsx` / S11 / S35 + `TCH_005`, `TCH_018` | Phương (Hphuong01675) — 2026-12-26, Staging (commit `0c31c80`): lô `M9 Final 3` có `0` cảnh báo mềm giả; chỉ câu nghi trùng ngữ nghĩa thật mới gắn `(!)`. |
| DEF-061 | [#61](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/61) | N/A | BE | [DEFECT][T-H4/T-H5] S11 đếm sai decidedCount/trạng thái; GV B bỏ sót FINAL_APPROVED và lỗi 404 khi mở lô chưa có FIRST_APPROVED | Major | High | Hphuong01675 | dangpham258 | Verified | `backend` PR #43 (`24a56ce`) + `frontend` PR #40 (`5eeee9b`) | `backend/src/modules/item-bank/application/use-cases/review/teacher-review.spec.ts` + S11 `frontend` `reviews/[batchId]/page.tsx` + `TCH_004`, `TCH_005`, `TCH_009`, `TCH_010`, `TCH_016`, `TCH_019` | Phương (Hphuong01675) — 2026-12-26, Staging (commit `0c31c80`): tiến độ `Đã quyết X / Y câu` khớp sau từng thao tác; GV B thấy đủ lô `M9 Final 1` (`10/10 câu`), không còn 404. |
| DEF-062 | [#62](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/62) | N/A | BE | [DEFECT][T-H2] Lộ câu AI_REJECTED cho GV qua TeacherItemAccess, GET /items và hộp việc GV A (vi phạm DC-43) | Major | High | Hphuong01675 | dangpham258 | Verified | `backend` PR #43 (`24a56ce`) | `backend` `teacher-item-access.spec.ts`, `item-bank-access.spec.ts`, `teacher-review.spec.ts` + `TCH_004`, `TCH_014`, `TCH_018` | Phương (Hphuong01675) — 2026-12-26, Staging (commit `0c31c80`): lô `M9 Final 3` chỉ hiển thị 8 câu hợp lệ, không lộ 2 câu `AI_REJECTED`. |
| DEF-063 | [#63](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/63) | N/A | BE | [DEFECT][S-C1] GET /api/v1/sessions/:id/resume trả raw Redis cacheState, rò rỉ theta, se, lastSkillPicked lúc đang thi | Critical | High | Hphuong01675 | dangpham258 | Verified | `backend` PR #43 (`24a56ce`) | `backend` `resume-security.spec.ts`, `resume-session.use-case.spec.ts` + `STU_006`, `STU_021`, `STU_027` | Phương (Hphuong01675) — 2026-12-26, Staging (commit `0c31c80`): resume/thi không lộ `theta`, `se`, `lastSkillPicked`, đáp án hay lời giải. |
| DEF-064 | [#64](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/64) | N/A | FE | [DEFECT][A-C1] Vòng lặp redirect vô hạn (ERR_TOO_MANY_REDIRECTS) khi token bị thu hồi server-side nhưng cookie apt_token chưa hết exp | Critical | High | Hphuong01675 | dangpham258 | Verified | `frontend` PR #40 (`5eeee9b`) + PR #43 (`ed91b27`, `b9410c3` sửa redirect tương đối) | `frontend/tests/unit/auth-session.test.ts` + re-test Staging 3 hop sau deploy `frontend#43` | Phương (Hphuong01675) — 2026-12-26, Staging sau deploy `frontend#43`: `/student/dashboard` → `307 /api/auth/session-expired` → `307 /login?reason=expired` (tương đối), cookie xóa sạch, banner "Phiên đăng nhập đã hết hạn. Vui lòng đăng nhập lại."; không còn `ERR_TOO_MANY_REDIRECTS`/`ERR_ADDRESS_INVALID`. |
| DEF-065 | [#65](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/65) | N/A | FE | [DEFECT][A-C2] 3 route BFF Auth không forward X-Forwarded-For khiến mọi user dùng chung IP Next.js, dễ bị khóa rate-limit toàn hệ thống | Critical | High | Hphuong01675 | dangpham258 | Verified | `frontend` PR #40 (`5eeee9b`) | `frontend/tests/unit/auth-password.test.ts` (`resolveClientIp` + forward `X-Forwarded-For`) + `AUTH_003` | Phương (Hphuong01675) — 2026-12-26, Staging `/api/auth/login` (commit `7ee6f9b`): 6 lần sai liên tiếp từ 1 IP → `401×5`, lần 6 `429`; unit test `23/23` PASS. |
| DEF-066 | [#66](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/66) | N/A | BE | [DEFECT][S-M1] GET /exam-rounds/mine và GET /exam-rounds/:id làm lộ kỳ thi DRAFT chưa công bố cho sinh viên | Major | Medium | Hphuong01675 | dangpham258 | Verified | `backend` PR #43 (`24a56ce`) | `backend` `get-student-exam-rounds.use-case.spec.ts`, `get-exam-round-detail.use-case.spec.ts`, `exam-round.controller.spec.ts`, `get-current-round-session.use-case.spec.ts` + `STU_001` | Phương (Hphuong01675) — 2026-12-26, Staging (commit `0c31c80`): `/student/dashboard` không hiển thị 5 kỳ thi `Bản nháp`. |
| DEF-067 | [#67](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/67) | N/A | BE | [DEFECT][S-H2] SubmitResponseUseCase không kiểm tra quá hạn expiresAt trước khi chấm/lưu đáp án (lách luật K5) | Major | High | Hphuong01675 | dangpham258 | Verified | `backend` PR #43 (`24a56ce`) | `backend` `submit-response.use-case.spec.ts`, `session-cleanup.service.spec.ts`, `get-active-session.use-case.spec.ts` + `STU_011`, `STU_026` | Phương (Hphuong01675) — 2026-12-26, Staging (commit `0c31c80`): kỳ thi 5 phút hết giờ khóa nộp câu mới, chuyển về `/student/dashboard`, chốt "Hết giờ (hủy)" sau ân hạn 60 giây. |
| DEF-068 | [#68](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/68) | N/A | FE | [DEFECT][A-H3] POST /api/auth/change-password biến lỗi JWT hết hạn (401) thành 400 CURRENT_PASSWORD_INVALID và giữ cookie chết | Major | High | Hphuong01675 | dangpham258 | Verified | `backend` PR #43 (`24a56ce`) + `frontend` PR #40 (`5eeee9b`) | `backend` `jwt-auth.guard.spec.ts` + `frontend/tests/unit/auth-password.test.ts` (`23/23` PASS) | Phương (Hphuong01675) — 2026-12-26, Staging `/api/auth/change-password`: trả `401 UNAUTHENTICATED` với cookie hết hạn, xóa `apt_token`; không còn biến thành `400 CURRENT_PASSWORD_INVALID`. |
| DEF-069 | [#69](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/69) | N/A | BE | [DEFECT][ADM-C1] Sai thứ tự T3/G5 tại C3 làm ẩn và bỏ qua cờ trùng ngữ nghĩa (DUPLICATE_SEMANTIC_SUSPECT) khi Import | Critical | High | dangpham258 | Hphuong01675 | Verified | `backend` PR #42 (`20967ec`) | `backend` unit test thứ tự T3/G5 tại C3 (`ADM_028`..`ADM_030`) | Phương (Hphuong01675) — 2026-12-26, Staging `admin.yaml` `41/41 PASS` (commit `c846c1c` / `7ee6f9b`): `ADM_028`, `ADM_029`, `ADM_030`. |
| DEF-070 | [#70](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/70) | N/A | FE | [DEFECT][ADM-H1] BFF Proxy & FE Client cắt timeout 15 giây đối với final-check và retry-checks | Major | High | dangpham258 | Hphuong01675 | Verified | `frontend` PR #39 (`1228f88`) | `frontend` unit test timeout BFF Proxy/FE Client cho final-check & retry-checks (`ADM_028`, `ADM_030`, `ADM_031`) | Phương (Hphuong01675) — 2026-12-26, Staging `admin.yaml` `41/41 PASS` (commit `c846c1c` / `7ee6f9b`): `ADM_028`, `ADM_030`, `ADM_031`. |
| DEF-071 | [#71](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/71) | N/A | BE | [DEFECT][ADM-M1] Lệch hợp đồng tìm kiếm Ngân hàng câu hỏi (AdminItemBank vs PrismaItemRepository.findAll) | Major | Medium | dangpham258 | Hphuong01675 | Verified | `backend` PR #42 (`20967ec`) + `frontend` PR #39 (`1228f88`) | `backend` + `frontend` unit test hợp đồng tìm kiếm Ngân hàng câu hỏi + `ADM_015`, `ADM_016`, `ADM_017` | Phương (Hphuong01675) — 2026-12-26, Staging `admin.yaml` `41/41 PASS` (commit `c846c1c` / `7ee6f9b`): `ADM_015`, `ADM_016`, `ADM_017`. |
| DEF-072 | [#72](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/72) | N/A | BE | [DEFECT][ADM-M2] GET /items thiếu validation enum query (status, skill, cefr, source) gây HTTP 500 | Major | Medium | dangpham258 | Hphuong01675 | Verified | `backend` PR #42 (`20967ec`) | `backend` unit test validation enum query `GET /items` + `ADM_015`, `ADM_016` | Phương (Hphuong01675) — 2026-12-26, Staging `admin.yaml` `41/41 PASS` (commit `c846c1c` / `7ee6f9b`): `ADM_015`, `ADM_016` + unit test hồi quy BE. |
| DEF-073 | [#73](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/73) | N/A | BE | [DEFECT][ADM-L1] FinalCheckBatchUseCase đếm thiếu softFlagged trong response | Minor | Low | dangpham258 | Hphuong01675 | Verified | `backend` PR #42 (`20967ec`) | `backend` unit test `FinalCheckBatchUseCase` đếm `softFlagged` + `ADM_028`, `ADM_029` | Phương (Hphuong01675) — 2026-12-26, Staging `admin.yaml` `41/41 PASS` (commit `c846c1c` / `7ee6f9b`): `ADM_028`, `ADM_029`. |
| DEF-074 | [#74](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/74) | N/A | BE | [DEFECT][ADM-L2] GetSystemOverviewUseCase bỏ sót trạng thái FINAL_CHECKED trong batchesNeedingAction | Minor | Low | dangpham258 | Hphuong01675 | Verified | `backend` PR #42 (`20967ec`) + `0.docs` PR #76 (`5a737e7`, đồng bộ SRS Mục 9b.19) | `backend` unit test `GetSystemOverviewUseCase` (`batchesNeedingAction` gồm `FINAL_CHECKED`) + `ADM_032` | Phương (Hphuong01675) — 2026-12-26, Staging `admin.yaml` `41/41 PASS` (commit `c846c1c` / `7ee6f9b`): `ADM_032`. |
| DEF-075 | [#75](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/75) | N/A | FE | [DEFECT][ADM-L3] Modal Hủy câu chờ duyệt tự đóng và xóa trắng lý do ngay cả khi API thất bại | Minor | Low | dangpham258 | Hphuong01675 | Verified | `frontend` PR #39 (`1228f88`) | `frontend` unit test modal Hủy câu chờ duyệt giữ hộp thoại khi API thất bại + `ADM_025` | Phương (Hphuong01675) — 2026-12-26, Staging `admin.yaml` `41/41 PASS` (commit `7ee6f9b`): `ADM_025` + unit test hồi quy FE. |
| DEF-078 | [#78](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/78) | N/A | BE | [DEFECT][TCH-026] Phiếu PDF Hồ sơ năng lực A4 tràn thành 6 trang trắng footer, mất ký tự θ, chồng chữ và lộ topicTag thô | Major | High | Hphuong01675 | dangpham258, Hphuong01675 | Verified | `backend` PR #44 (`58c2bcb`) | `backend` unit test `PdfKitProfileGenerator` + `TCH_026` (PDF 2 trang A4 `phieu-ho-so-nang-luc-23110289-20261226-1823.pdf`) | Phương (Hphuong01675) — 2026-12-26, Staging `/teacher/students/23110289`: PDF 2 trang A4, hiển thị `Rasch Theta`, không chồng chữ, không lộ `topicTag` thô. |
| DEF-080 | [#80](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/80) | ADM_023 | FE | Sau khi bấm 'Xác nhận giao việc', trang chi tiết lô vẫn hiển thị trạng thái cũ 'Chờ giao việc' và 'Chưa giao' do chưa làm mới cache truy vấn (phải F5 mới thấy 'Đang duyệt'). | Major | High | dangpham258 | Hphuong01675 | Verified | `frontend` PR #41 (`4a34242`) | `frontend/tests/unit/assign-batch.test.tsx` (invalidate `['admin-item-batch', batchId]` & `['admin-item-batches']`) + `ADM_023` | Đăng (dangpham258) — 2026-12-26, Staging: `ADM_023` `5/5` bước PASS, trang chi tiết cập nhật ngay "Đang duyệt" không cần F5. |
| DEF-081 | [#81](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/81) | ADM_018, ADM_019 | FE | Giao diện chi tiết lô câu hỏi và hộp thoại 'Xem chi tiết' không hiển thị nhãn chủ đề (topicTag) của từng câu dù API đã trả về đầy đủ. | Major | Medium | dangpham258 | Hphuong01675 | Verified | `frontend` PR #41 (`4a34242`) | `frontend/tests/unit/admin-batch-detail.test.tsx` (`formatTopicLabel`) + `ADM_018`, `ADM_019` | Đăng (dangpham258) — 2026-12-26, Staging: `ADM_018` `5/5` và `ADM_019` `5/5` PASS, hiển thị nhãn chủ đề + mã chủ đề. |
| DEF-082 | [#82](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/82) | ADM_027 | FE | Sau khi giao việc hoặc điều chỉnh hạn chung, mốc hạn mới cập nhật đúng ở Hộp việc Giảng viên nhưng trang chi tiết lô phía Admin không hiển thị thông tin hạn vòng A / vòng B. | Minor | Medium | dangpham258 | Hphuong01675 | Verified | `backend` PR #45 (`cbd0812`) + `frontend` PR #41 (`4a34242`) | `backend` `get-admin-batch.use-case.spec.ts` + `frontend/tests/unit/admin-batch-detail.test.tsx` + `ADM_027` | Đăng (dangpham258) — 2026-12-26, Staging: `ADM_027` `4/4` bước PASS, hiển thị "Hạn vòng A/B" khớp Hộp việc giảng viên. |
| DEF-083 | [#83](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/83) | ADM_025 | BE | Hộp thoại 'Giao lại câu chưa duyệt' còn hiển thị mã trạng thái DB 'DRAFT' trên nhãn nút/thông báo và vô hiệu hóa nút xác nhận khi trống lý do thay vì báo lỗi hướng dẫn. | Minor | Low | dangpham258 | Hphuong01675 | Verified | `frontend` PR #41 (`4a34242`) + PR #42 (`dea1803`) + `backend` PR #46 (`bd158f4`) | `frontend/tests/unit/batch-reassign.test.tsx` + `backend` unit test retry `P2034` (`runSerializableTransaction`) + `ADM_025` | Đăng (dangpham258) — 2026-12-26, Staging: `ADM_025` `4/4` bước PASS, hộp thoại tiếng Việt, cảnh báo khi trống lý do, xung đột `P2034` → retry/`409`. |
| DEF-084 | [#84](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/84) | ADM_007 | BE | Tài khoản Admin seed (admin@example.test) không xuất hiện trong tab 'Giảng viên' nên không thể kiểm tra khóa nút tự khóa / thu hồi quyền Admin cho chính mình trên UI. | Minor | Medium | dangpham258 | Hphuong01675 | Verified | `0.docs` PR #89 (`370f4c6`) — giữ nguyên hành vi BE ẩn Admin đang đăng nhập, cập nhật kỳ vọng YAML `ADM_007` | `testing/cases-round2/admin.yaml` (`ADM_007` Bước 6) | Đăng (dangpham258) — 2026-12-26, Staging: `ADM_007` `6/6` bước PASS, tab "Giảng viên" chủ động ẩn chính mình với thông báo "Không có tài khoản nào khớp.". |
| DEF-085 | [#85](https://github.com/AdaptivePlacementTestSystem/0.docs/issues/85) | AUTH_001, AUTH_014, ADM_010, ADM_014, ADM_020 | FE | Gom 5 ca Fail Đợt 2 thuộc nhóm lệch nhãn/điều hướng/UX giữa code FE hiện tại và kỳ vọng trong cases-round2/*.yaml để chốt hướng sửa code hay cập nhật YAML. | Minor | Low | dangpham258 | Hphuong01675 | Verified | `frontend` PR #41 (`4a34242`) + `0.docs` PR #89 (`370f4c6`, đồng bộ YAML `cases-round2`) | `frontend/tests/unit` + `testing/cases-round2/{auth,admin}.yaml` + `AUTH_001`, `AUTH_014`, `ADM_010`, `ADM_014`, `ADM_020` | Đăng (dangpham258) — 2026-12-26, Staging: 5/5 mục PASS (`AUTH_001` 7/7, `AUTH_014` 6/6, `ADM_010` 5/5, `ADM_014` 6/6, `ADM_020` 6/6). |

## 3. Phiếu báo cáo lỗi chi tiết (14 trường chuẩn Bảng 6.2)

### DEF-021 — [DEFECT][TCH_007] Lưu sửa câu hỏi trùng nội dung với câu đã tồn tại không bị chặn DUPLICATE_AFTER_EDIT

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | TCH_007 |
| **Name** | [DEFECT][TCH_007] Lưu sửa câu hỏi trùng nội dung với câu đã tồn tại không bị chặn DUPLICATE_AFTER_EDIT |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-04 |
| **Summary** | GV vai A sửa câu hỏi trùng hoàn toàn nội dung (hoặc toàn bộ câu + phương án + giải thích) với câu đã có trong ngân hàng/lô khác nhưng hệ thống vẫn trả 200 OK và cho lưu thay vì chặn lỗi 422 DUPLICATE_AFTER_EDIT. |
| **URL** | PATCH /api/v1/teacher/items/:id (/teacher/tasks/reviews/[batchId]) |
| **Screenshot** | D:\DaiHoc\TLCN\KiemThu\evidence\20261204\teacher\TCH_007_step4_dup_stem.png và TCH_007_step4_full_dup.png |
| **Platform** | API (Backend) |
| **Operating System** | Windows 11 |
| **Browser** | Chrome (Playwright Chromium) |
| **Severity** | Major |
| **Assigned to** | Chưa gán |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` nhánh `fix/uat-student-teacher-bugs` (`e5fe8bf`) |
| **Regression Test Ref** | `backend/src/modules/item-bank/application/use-cases/review/teacher-review.spec.ts :: chặn trùng theo contentFingerprint chuẩn khi chỉnh sửa (Issue #21 / BR-27) & chặn trùng khi nội dung câu hỏi trùng nguyên văn dù contentHash khác (Issue #21 / BR-27)` |
| **CI Run Link** | CI `develop`: BE pipeline [48930929521](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/48930929521) (771/771 unit, 59/59 E2E); FE pipeline [48931041064](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/48931041064) (380/380 unit, 6/6 Playwright) |

**Description:** Đối chiếu mã nguồn phát hiện 2 nguyên nhân gốc ở ackend/src/modules/item-bank/application/use-cases/review/edit-item.use-case.ts:
1. Hàm computeItemContentHash() tự định nghĩa bằng chuỗi ${normContent}######, **lệch hoàn toàn** với hàm chuẩn contentFingerprint() của module item-generation (JSON.stringify({ content, options, correctAnswer, explanation })). Do đó khi GV A sửa câu trùng hệt 100% với câu đã được import/sinh AI/seed theo contentFingerprint, hash không khớp và kiểm tra T1 bỏ lọt hoàn toàn.
2. Khi GV A sửa phần nội dung câu hỏi (content) trùng nguyên văn với một câu hỏi khác chưa bị loại (nhưng khác phương án hoặc giải thích), kiểm tra hiện tại chỉ so contentHash toàn phần nên không chặn DUPLICATE_AFTER_EDIT.

**Steps to Reproduce:**
1. Đăng nhập tài khoản Giảng viên vai A và mở chi tiết lô cần duyệt tại /teacher/tasks/reviews/[batchId].
2. Chọn một câu đang ở trạng thái chờ duyệt vòng 1 ([QA-A3]).
3. Sửa nội dung câu hỏi trùng hoàn toàn với câu đã tồn tại ([QA-A1]), hoặc sửa trùng cả nội dung + 4 phương án A–D + giải thích rồi nhấn nút "Lưu sửa".

**Expected Result:** Hệ thống từ chối lưu với mã lỗi 422 DUPLICATE_AFTER_EDIT và giao diện hiển thị "Lỗi kiểm tra bản sửa: Nội dung sau khi sửa bị trùng với câu đã có.", không lưu đè.

**Actual Result:** API PATCH /api/proxy/teacher/items/:id trả HTTP 200 OK, giao diện thông báo "Đã lưu bản sửa." và lưu thành công câu hỏi bị trùng lặp.

**Notes:** Phát hiện trong đợt UAT Student & Teacher ngày 2026-12-04 trên ackend/develop (d86c7d9). Liên quan SRS F-26, BR-27, UCGV04.

---

### DEF-022 — [DEFECT][STU_010] Hết giờ làm bài khi đã trả lời >= 8 câu chuyển sang trang Kết quả bị báo lỗi 'Phiên làm bài chưa hoàn thành'

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | STU_010 |
| **Name** | [DEFECT][STU_010] Hết giờ làm bài khi đã trả lời >= 8 câu chuyển sang trang Kết quả bị báo lỗi 'Phiên làm bài chưa hoàn thành' |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-04 |
| **Summary** | Khi thí sinh đã trả lời đủ 8 câu và đồng hồ đếm ngược về 00:00, hệ thống chuyển sang trang Kết quả /student/results/[sessionId] nhưng API trả lỗi 400 "Phiên làm bài chưa hoàn thành" thay vì tự động chấm điểm TIMEOUT và hiển thị kết quả CEFR. |
| **URL** | GET /api/v1/sessions/:id/result (/student/results/[sessionId]) |
| **Screenshot** | D:\DaiHoc\TLCN\KiemThu\evidence\20261204\student\STU_010_at_0000.png |
| **Platform** | API (Backend) |
| **Operating System** | Windows 11 |
| **Browser** | Chrome (Playwright Chromium) |
| **Severity** | Major |
| **Assigned to** | Chưa gán |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` nhánh `fix/uat-student-teacher-bugs` (`e5fe8bf`) |
| **Regression Test Ref** | `backend/src/modules/test-session/application/use-cases/get-session-result.use-case.spec.ts :: tự chốt COMPLETED + TIMEOUT khi hết giờ và đã làm >= 8 câu (Issue #22 / STU_010) & chốt ABANDONED + TIMEOUT và vẫn ném BadRequestException khi hết giờ nhưng < 8 câu (Issue #22 / STU_011)` |
| **CI Run Link** | CI `develop`: BE pipeline [48930929521](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/48930929521) (771/771 unit, 59/59 E2E); FE pipeline [48931041064](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/48931041064) (380/380 unit, 6/6 Playwright) |

**Description:** Khi đồng hồ tại ExamRunner (exam-runner.tsx) chạm 0:00, Frontend chuyển hướng ngay sang /student/results/[sessionId] để gọi GET /api/v1/sessions/:id/result. Tuy nhiên GetSessionResultUseCase (ackend/src/modules/test-session/application/use-cases/get-session-result.use-case.ts) không gọi SessionCleanupService để chốt phiên quá hạn (K5/DC-20), mà kiểm tra thẳng session.status !== COMPLETED rồi ném 400 BadRequestException('Phiên làm bài chưa hoàn thành'). Ngoài ra, nếu thí sinh đã hết hạn expiresAt và chủ động sang trang Kết quả thì không nên bắt chờ thêm 60 giây ân hạn mới chấm điểm.

**Steps to Reproduce:**
1. Đăng nhập tài khoản Sinh viên và bắt đầu bài thi trong kỳ đang mở (/student/exams/[roundId]/take).
2. Trả lời và nộp đủ 8 câu hỏi.
3. Không nộp thêm câu nào, chờ đồng hồ đếm ngược chạm 0:00 để hệ thống tự chuyển sang /student/results/[sessionId].

**Expected Result:** Hệ thống tự động kết thúc phiên với lý do TIMEOUT, chấm điểm và hiển thị trang Kết quả gồm mức CEFR và lý do "Hết thời gian làm bài"; trên /student/history hiển thị trạng thái "Hết giờ (chấm điểm)".

**Actual Result:** Trang /student/results/[sessionId] hiển thị lỗi "Phiên làm bài chưa hoàn thành" kèm toast báo lỗi; nhấn "Thử lại" vẫn lỗi do phiên chưa được chốt.

**Notes:** Phát hiện trong đợt UAT Student & Teacher ngày 2026-12-04 trên ackend/develop (d86c7d9). Liên quan SRS F-04, K5, DC-20.

---

### DEF-023 — [DEFECT][STU_016] Mở kỳ thi không thuộc danh sách trả lỗi chung FORBIDDEN thay vì mã NOT_IN_ROUND

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | STU_016 |
| **Name** | [DEFECT][STU_016] Mở kỳ thi không thuộc danh sách trả lỗi chung FORBIDDEN thay vì mã NOT_IN_ROUND |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-04 |
| **Summary** | Khi Sinh viên mở trực tiếp /student/exams/[roundId] của kỳ thi không thuộc danh sách thí sinh, Backend ném ForbiddenException thiếu mã lỗi NOT_IN_ROUND khiến giao diện chỉ hiện thông báo chung "Bạn không có quyền thực hiện thao tác này.". |
| **URL** | GET /api/v1/exam-rounds/:id (/student/exams/[roundId]) |
| **Screenshot** | D:\DaiHoc\TLCN\KiemThu\evidence\20261204\student\STU_016_notassigned.png |
| **Platform** | API (Backend) |
| **Operating System** | Windows 11 |
| **Browser** | Chrome (Playwright Chromium) |
| **Severity** | Minor |
| **Assigned to** | Chưa gán |
| **Priority** | Medium |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` nhánh `fix/uat-student-teacher-bugs` (`e5fe8bf`) |
| **Regression Test Ref** | `backend/src/modules/exam-round/application/use-cases/get-exam-round-detail.use-case.spec.ts :: chặn 403 NOT_IN_ROUND nếu sinh viên không thuộc danh sách kỳ thi (Issue #23)` |
| **CI Run Link** | CI `develop`: BE pipeline [48930929521](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/48930929521) (771/771 unit, 59/59 E2E); FE pipeline [48931041064](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/48931041064) (380/380 unit, 6/6 Playwright) |

**Description:** Trong ackend/src/modules/exam-round/application/use-cases/get-exam-round-detail.use-case.ts (dòng 60), khi kiểm tra thí sinh không có trong bảng exam_round_participants, hệ thống ném 
ew ForbiddenException('Bạn không thuộc danh sách thí sinh của kỳ thi này') mà không gắn { code: ErrorCode.NOT_IN_ROUND, message: ... }. Frontend đã có bản dịch chuẩn i.errors.NOT_IN_ROUND = "Bạn không thuộc danh sách thi của kỳ này." nhưng không nhận được mã NOT_IN_ROUND nên rơi vào thông báo chung của FORBIDDEN.

**Steps to Reproduce:**
1. Đăng nhập bằng tài khoản Sinh viên không thuộc danh sách của một kỳ thi đang mở.
2. Mở trực tiếp đường dẫn /student/exams/[roundId] của kỳ thi đó.

**Expected Result:** Hệ thống từ chối truy cập/bắt đầu phiên và hiển thị rõ thông báo "Bạn không thuộc danh sách thi của kỳ này." (mã lỗi NOT_IN_ROUND).

**Actual Result:** Giao diện hiển thị lỗi chung "Bạn không có quyền thực hiện thao tác này." (HTTP 403 không có code: NOT_IN_ROUND).

**Notes:** Phát hiện trong đợt UAT Student & Teacher ngày 2026-12-04 trên ackend/develop (d86c7d9). Liên quan SRS F-04, UCSV02.

---

### DEF-024 — [DEFECT][STU_002] Giao diện giới thiệu kỳ thi S03 và trang Kết quả S05 vẫn hiển thị ngưỡng cũ 'SE < 0.35' thay vì 'SE < 0.45'

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | STU_002 |
| **Name** | [DEFECT][STU_002] Giao diện giới thiệu kỳ thi S03 và trang Kết quả S05 vẫn hiển thị ngưỡng cũ 'SE < 0.35' thay vì 'SE < 0.45' |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-04 |
| **Summary** | Sau khi đồng bộ ngưỡng dừng CAT Rasch 1PL sang SE < 0.45 (PR #18 trên .docs), giao diện Frontend ở màn giới thiệu bài thi S03 và trang Kết quả S05 vẫn ghi cứng "SE < 0.35". |
| **URL** | /student/exams/[roundId] và /student/results/[sessionId] |
| **Screenshot** | D:\DaiHoc\TLCN\KiemThu\evidence\20261204\student\STU_002_intro.png và STU_025_step1_result.png |
| **Platform** | Web (Frontend) |
| **Operating System** | Windows 11 |
| **Browser** | Chrome (Playwright Chromium) |
| **Severity** | Minor |
| **Assigned to** | Chưa gán |
| **Priority** | Medium |
| **Status** | **Verified** |
| **Fix PR / Commit** | `frontend` nhánh `fix/uat-student-teacher-ui` (`f6fd787`) |
| **Regression Test Ref** | `frontend/tests/unit/exam-intro.test.tsx :: hiển thị ngưỡng dừng SE < 0.45 nhất quán (Issue #24) & frontend/tests/unit/result-card.test.tsx :: hiển thị ngưỡng SE < 0.45 và enum MAX_ITEMS_REACHED/ITEM_BANK_BOUNDARY (Issue #24)` |
| **CI Run Link** | CI `develop`: BE pipeline [48930929521](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/48930929521) (771/771 unit, 59/59 E2E); FE pipeline [48931041064](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/48931041064) (380/380 unit, 6/6 Playwright) |

**Description:** Các chuỗi văn bản hiển thị ngưỡng sai số chuẩn dừng bài thi trên Frontend chưa được cập nhật đồng bộ với quyết định chốt ngưỡng SE < 0.45:
- rontend/src/features/exam/exam-intro.tsx dòng 113: Tối đa 25 câu hỏi (Dừng khi SE < 0.35)
- rontend/src/features/exam/exam-intro.tsx dòng 176: Bài thi có thể dừng sớm (từ câu 8) khi đạt độ tin cậy chuẩn (SE < 0.35).
- rontend/src/features/result/result-card.tsx dòng 151 & 305: "Đạt ngưỡng tin cậy (SE < 0.35)" và Đạt SE < 0.35 (đồng thời dòng 310/319 so sánh "MAX_ITEMS"/"BOUNDARY" thay vì hỗ trợ thêm enum BE "MAX_ITEMS_REACHED"/"ITEM_BANK_BOUNDARY").

**Steps to Reproduce:**
1. Đăng nhập tài khoản Sinh viên, mở /student/dashboard.
2. Nhấn "Bắt đầu bài thi" trên một kỳ thi đang mở để vào /student/exams/[roundId].
3. Kiểm tra dòng mô tả số câu tối đa và Lưu ý số 6 trên màn hình S03 (cũng như pill lý do dừng trên S05 sau khi thi xong).

**Expected Result:** Màn hình giới thiệu hiển thị "Tối đa 25 câu hỏi (Dừng khi SE < 0.45)" và lưu ý số 6 ghi "SE < 0.45"; trang Kết quả hiển thị "Đạt SE < 0.45" nhất quán với thuật toán backend.

**Actual Result:** Cả màn hình S03 lẫn trang Kết quả S05 đều hiển thị "SE < 0.35" dù bài thi dừng thực tế khi SE < 0.45 (ví dụ SE = 0.41).

**Notes:** Phát hiện trong đợt UAT Student & Teacher ngày 2026-12-04 trên rontend/develop (ce40c9f). Liên quan quyết định 20261203_QUYET_DINH_CHOT_NGUONG_SE_045.md.

---

### DEF-025 — [DEFECT][STU_013] Nút 'Xem giải thích chi tiết đáp án' trên S05 mở hộp thoại tại chỗ thay vì điều hướng sang /student/results/[sessionId]/review

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | STU_013 |
| **Name** | [DEFECT][STU_013] Nút 'Xem giải thích chi tiết đáp án' trên S05 mở hộp thoại tại chỗ thay vì điều hướng sang /student/results/[sessionId]/review |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-04 |
| **Summary** | Khi nhấn nút "Xem giải thích chi tiết đáp án" trên trang Kết quả /student/results/[sessionId], giao diện mở Dialog tại chỗ giữ nguyên URL thay vì điều hướng sang trang /student/results/[sessionId]/review theo chuẩn tuyến Q6. |
| **URL** | /student/results/[sessionId] -> /student/results/[sessionId]/review |
| **Screenshot** | D:\DaiHoc\TLCN\KiemThu\evidence\20261204\student\STU_013_dialog.png |
| **Platform** | Web (Frontend) |
| **Operating System** | Windows 11 |
| **Browser** | Chrome (Playwright Chromium) |
| **Severity** | Minor |
| **Assigned to** | Chưa gán |
| **Priority** | Medium |
| **Status** | **Verified** |
| **Fix PR / Commit** | `frontend` nhánh `fix/uat-student-teacher-ui` (`f6fd787`) |
| **Regression Test Ref** | `frontend/tests/unit/result-view.test.tsx :: render nút 'Xem giải thích chi tiết đáp án' là Link điều hướng sang /student/results/[sessionId]/review thay vì mở Dialog (Issue #25)` |
| **CI Run Link** | CI `develop`: BE pipeline [48930929521](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/48930929521) (771/771 unit, 59/59 E2E); FE pipeline [48931041064](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/48931041064) (380/380 unit, 6/6 Playwright) |

**Description:** ResultCard (rontend/src/features/result/result-card.tsx:621-632) đã có sẵn nút <Link href="/student/results//review"> và tuyến /student/results/[sessionId]/review/page.tsx đã được xây dựng hoàn chỉnh theo quyết định Q6. Tuy nhiên ResultView (rontend/src/features/result/result-view.tsx:48) đang truyền callback onOpenReview={(sid) => setReviewSessionId(sid)} để bật Dialog lồng tại chỗ thay vì điều hướng sang trang riêng /review.

**Steps to Reproduce:**
1. Đăng nhập Sinh viên và mở trang Kết quả /student/results/[sessionId] của một bài thi đã hoàn thành.
2. Nhấn nút "Xem giải thích chi tiết đáp án".
3. Quan sát thanh địa chỉ URL và màn hình hiển thị.

**Expected Result:** Điều hướng sang trang /student/results/[sessionId]/review hiển thị danh sách câu đã làm, đánh dấu lựa chọn, đáp án đúng, giải thích AI và 4 tab lọc.

**Actual Result:** URL giữ nguyên /student/results/[sessionId] và hiển thị hộp thoại Dialog tại chỗ (tuy 4 tab lọc bên trong hoạt động đúng).

**Notes:** Phát hiện trong đợt UAT Student & Teacher ngày 2026-12-04 trên rontend/develop (ce40c9f). Liên quan SRS F-05, Q6, UCSV05.

---

### DEF-026 — [DEFECT][STU_015] CheckStoppingCriterionUseCase thiếu điều kiện ΔSE < 0.01 trong 3 câu liên tiếp cho Outlier Early Stop (và mặc định CAT_SE_THRESHOLD vẫn là 0.35)

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | STU_015 |
| **Name** | [DEFECT][STU_015] CheckStoppingCriterionUseCase thiếu điều kiện ΔSE < 0.01 trong 3 câu liên tiếp cho Outlier Early Stop (và mặc định CAT_SE_THRESHOLD vẫn là 0.35) |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-04 |
| **Summary** | Nhánh Outlier Early Stop trong CheckStoppingCriterionUseCase dừng ngay tại câu thứ 8 khi θ > 1.5 hoặc θ < -2.5 mà không kiểm tra điều kiện hội tụ ΔSE < 0.01 trong 3 câu liên tiếp theo SRS Mục 4.5, đồng thời cấu hình mặc định CAT_SE_THRESHOLD trong mã nguồn vẫn là 0.35 thay vì 0.45 theo DC-46. |
| **URL** | POST /api/v1/sessions/:id/responses (CheckStoppingCriterionUseCase / SubmitResponseUseCase) |
| **Screenshot** | Audit trực tiếp mã nguồn `backend/src/modules/cat-engine/application/use-cases/check-stopping-criterion.use-case.ts` (dòng 5–66) và `backend/src/modules/test-session/application/use-cases/submit-response.use-case.ts` (dòng 94–99) ngày 2026-12-04. Trong đợt test hộp đen `STU_015`, phiên thi dừng ngay ở câu 8 với `θ = +2.1057, SE = 0.6505` dù SE chưa đi ngang. |
| **Platform** | API (Backend) |
| **Operating System** | Windows 11 |
| **Browser** | N/A |
| **Severity** | Major |
| **Assigned to** | Chưa gán |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` nhánh `fix/uat-student-teacher-bugs` (`05bd5a4`) |
| **Regression Test Ref** | `backend/src/modules/cat-engine/application/services/cat-engine.service.spec.ts :: checkStoppingCriterion (SRS Mục 4.5, DC-46) & fallback mặc định` (19 tests) + `backend/src/modules/test-session/application/use-cases/submit-response.use-case.spec.ts :: truyền seHistory và kiểm tra dừng sớm Outlier Early Stop` (3 tests) |
| **CI Run Link** | CI `develop`: BE pipeline [48930929521](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/48930929521) (771/771 unit, 59/59 E2E); FE pipeline [48931041064](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/48931041064) (380/380 unit, 6/6 Playwright) |

**Description:** Đối chiếu `0.docs/requirements/SRS_TLCN_v3.0.md` Mục 4.5 (dòng 263, 281–292) và `0.docs/decisions/20261203_QUYET_DINH_CHOT_NGUONG_SE_045.md` (`DC-46` Mục 3 điểm 3) với mã nguồn `backend`:

1. `CheckStoppingParams` trong `backend/src/modules/cat-engine/application/use-cases/check-stopping-criterion.use-case.ts` (dòng 5–11) chỉ nhận `{ itemCount, standardError, currentTheta, expiresAt }`, chưa có lịch sử sai số chuẩn `seHistory`, và `SubmitResponseUseCase` (dòng 94–99) chưa truyền chuỗi `seAfter` của các câu đã trả lời.
2. Nhánh Outlier Early Stop (dòng 57–66) chỉ kiểm tra `itemCount >= 8 && (currentTheta < -2.5 || currentTheta > 1.5)`, bỏ qua hoàn toàn điều kiện `Math.abs(SE[k] - SE[k-1]) < 0.01 && Math.abs(SE[k-1] - SE[k-2]) < 0.01` trong 3 câu liên tiếp. Hệ quả là thí sinh có năng lực vượt mốc +1.5 hoặc -2.5 bị dừng ngay ở câu thứ 8 kể cả khi SE vẫn đang giảm đáng kể.
3. Giá trị fallback mặc định của `CAT_SE_THRESHOLD` trong `check-stopping-criterion.use-case.ts`, `src/config/configuration.ts`, `src/config/validation.schema.ts` và `.env.example` vẫn là `0.35` thay vì `0.45` theo `DC-46`.

**Steps to Reproduce:**
1. Bắt đầu một phiên thi CAT (`POST /api/v1/sessions`) hoặc gọi trực tiếp `CheckStoppingCriterionUseCase.execute(...)`.
2. Trả lời đúng liên tiếp 8 câu hỏi có độ khó cao sao cho `theta > 1.5` tại câu 8 trong khi `SE` vẫn đang giảm mạnh qua 3 câu gần nhất (ví dụ `SE = [..., 0.72, 0.68, 0.65]`, `dSE1 = 0.03 >= 0.01`, `dSE2 = 0.04 >= 0.01`).
3. Quan sát kết quả `shouldStop` và `stoppingReason` trả về.

**Expected Result:** - Khi `itemCount >= 8` và `theta > 1.5` hoặc `theta < -2.5`, hệ thống chỉ dừng với lý do `ITEM_BANK_BOUNDARY` khi đồng thời thỏa `|SE[k] - SE[k-1]| < 0.01` VÀ `|SE[k-1] - SE[k-2]| < 0.01` (SE đi ngang trong 3 câu liên tiếp).
- Nếu `ΔSE >= 0.01` (SE vẫn đang giảm đáng kể), phiên thi phải tiếp tục để đo chính xác hơn thay vì dừng sớm ở câu 8.
- Giá trị mặc định `CAT_SE_THRESHOLD` trong cấu hình backend và `.env.example` là `0.45` (đồng bộ `DC-46`).

**Actual Result:** Hệ thống trả `shouldStop: true, reason: "ITEM_BANK_BOUNDARY"` ngay tại câu thứ 8 ngay cả khi `SE` vẫn đang giảm mạnh (`ΔSE >= 0.01`), vì không kiểm tra `seHistory`. Ngoài ra khi không đặt biến môi trường `CAT_SE_THRESHOLD`, backend fallback về `0.35`.

**Notes:** Phát hiện khi rà soát đối chiếu mã nguồn `backend` (`develop` `d86c7d9` / `fix/uat-student-teacher-bugs` `e5fe8bf`) với `SRS_TLCN_v3.0.md` Mục 4.5 và `DC-46` (`20261203_QUYET_DINH_CHOT_NGUONG_SE_045.md`).

---

### DEF-028 — [DEFECT][ADM_035] Kỳ thi ở trạng thái Bản nháp (/admin/exam-rounds/[roundId]) chưa hỗ trợ thêm lẻ từng sinh viên trực tiếp trên giao diện

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | ADM_035 |
| **Name** | [DEFECT][ADM_035] Kỳ thi ở trạng thái Bản nháp (/admin/exam-rounds/[roundId]) chưa hỗ trợ thêm lẻ từng sinh viên trực tiếp trên giao diện |
| **Reporter** | Hphuong01675 |
| **Submit Date** | 2026-12-07 |
| **Summary** | Trang chi tiết kỳ thi ở trạng thái Bản nháp không có nút/giao diện thêm lẻ từng sinh viên, buộc Quản trị viên phải thao tác qua luồng Import file Excel. |
| **URL** | https://staging.adaptiveplacementtest.id.vn/admin/exam-rounds/[roundId] |
| **Screenshot** | Kết quả kiểm thử UAT Admin (`TLCN_TestCases.xlsx`, sheet `ADM_035`, ngày 2026-12-05).  <img width="1024" height="548" alt="issue-28-adm-035" src="https://github.com/user-attachments/assets/ea045e75-a405-47b2-8568-52d02fa55e3c" /> |
| **Platform** | Web (Next.js App Router + NestJS API) |
| **Operating System** | Windows 11 |
| **Browser** | Google Chrome |
| **Severity** | Major |
| **Assigned to** | Hphuong01675 |
| **Priority** | Medium |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR `#26` (`0a801de`) + `frontend` PR `#22` (`ef59715`) |
| **Regression Test Ref** | `backend/src/modules/exam-round/application/use-cases/admin-exam-rounds.use-case.spec.ts` & `exam-round.controller.spec.ts` (43/43 pass) + `frontend/tests/unit/exam-round-detail.test.tsx` (5/5 pass) |
| **CI Run Link** | CI `develop`: BE pipeline [48930929521](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/48930929521) (771/771 unit, 59/59 E2E); FE pipeline [48931041064](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/48931041064) (380/380 unit, 6/6 Playwright) |

**Description:** Khi Quản trị viên mở trang chi tiết một kỳ thi đang ở trạng thái Bản nháp (`ExamRoundDetailView`), thanh nút thao tác chỉ có 'Sửa kỳ thi', 'Nhập danh sách thi', 'Công bố' và 'Hủy kỳ'. Không có nút hay hộp thoại cho phép bổ sung lẻ từng sinh viên theo MSSV trực tiếp trên màn hình chi tiết kỳ thi.

**Steps to Reproduce:**
1. Đăng nhập tài khoản Quản trị viên.
2. Mở mục 'Kỳ thi' (`/admin/exam-rounds`) và chọn một kỳ thi đang ở trạng thái 'Bản nháp'.
3. Quan sát thanh nút thao tác ở đầu trang và khu vực 'Theo dõi thí sinh' để tìm nút thêm lẻ từng sinh viên.

**Expected Result:** Hiển thị nút thêm lẻ từng sinh viên (ví dụ 'Thêm thí sinh' / 'Thêm sinh viên') bên cạnh nút 'Nhập danh sách thi' để Quản trị viên bổ sung trực tiếp một sinh viên mà không cần tạo file Excel.

**Actual Result:** Chỉ hiển thị các nút 'Sửa kỳ thi', 'Nhập danh sách thi', 'Công bố', 'Hủy kỳ'; không có nút hay giao diện thêm lẻ từng sinh viên, chỉ hỗ trợ thêm qua luồng Import file Excel.

**Notes:** Phát hiện khi kiểm thử UI thủ công phân hệ Admin (F-20, UCADM16, S22).

---

### DEF-029 — [DEFECT][ADM_029] Chi tiết lô câu hỏi (/admin/item-batches/[batchId]) hiển thị mã kỹ thuật tiếng Anh thô (C1: DUPLICATE_NEAR_SUSPECT, C1: INDEPENDENT_ANSWER_CHECKED) và bị lặp nhiều dòng

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | ADM_029 |
| **Name** | [DEFECT][ADM_029] Chi tiết lô câu hỏi (/admin/item-batches/[batchId]) hiển thị mã kỹ thuật tiếng Anh thô (C1: DUPLICATE_NEAR_SUSPECT, C1: INDEPENDENT_ANSWER_CHECKED) và bị lặp nhiều dòng |
| **Reporter** | Hphuong01675 |
| **Submit Date** | 2026-12-07 |
| **Summary** | Khi mở 'Xem chi tiết' câu hỏi trong trang chi tiết lô, kết quả kiểm tra hiển thị mã kỹ thuật tiếng Anh thô và bị lặp nhiều dòng giống nhau. |
| **URL** | https://staging.adaptiveplacementtest.id.vn/admin/item-batches/[batchId] |
| **Screenshot** | Kết quả kiểm thử UAT Admin (`TLCN_TestCases.xlsx`, sheet `ADM_029`, Bước 1 = Fail, ngày 2026-12-06).  <img width="1024" height="421" alt="issue-29-adm-029" src="https://github.com/user-attachments/assets/6c6dba22-0c56-4bf3-8ab5-239be19232be" /> |
| **Platform** | Web (Next.js App Router + NestJS API) |
| **Operating System** | Windows 11 |
| **Browser** | Google Chrome |
| **Severity** | Minor |
| **Assigned to** | Hphuong01675 |
| **Priority** | Medium |
| **Status** | **Verified** |
| **Fix PR / Commit** | `frontend` PR `#19` (`ff5f312`, `src/features/admin-item-batches/check-reason-labels.ts`, `batch-detail.tsx`) |
| **Regression Test Ref** | `frontend/tests/unit/check-reason-labels.test.ts` (`formatCheckResults`: ánh xạ nhãn tiếng Việt và gộp dòng lặp) |
| **CI Run Link** | CI `develop`: BE pipeline [48930929521](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/48930929521) (771/771 unit, 59/59 E2E); FE pipeline [48931041064](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/48931041064) (380/380 unit, 6/6 Playwright) |

**Description:** Trên môi trường kiểm thử, màn hình chi tiết lô câu hỏi (`batch-detail.tsx`) hiển thị trực tiếp các mã kỹ thuật tiếng Anh (`C1: DUPLICATE_NEAR_SUSPECT`, `C1: INDEPENDENT_ANSWER_CHECKED`) kèm UUID câu nghi trùng và lặp lại nhiều dòng giống hệt nhau thay vì Việt hóa và khử lặp.

**Steps to Reproduce:**
1. Đăng nhập tài khoản Quản trị viên.
2. Mở mục 'Lô câu hỏi' (`/admin/item-batches`) và vào trang chi tiết 1 lô câu hỏi đã qua bước kiểm tra tự động (C1/C3).
3. Nhấn 'Xem chi tiết' trên câu hỏi có kết quả kiểm tra và quan sát danh sách kết quả kiểm tra hiển thị bên dưới.

**Expected Result:** Kết quả kiểm tra hiển thị bằng tiếng Việt dễ hiểu, không lặp dòng (VD: 'Kiểm tra sau sinh AI: AI đã kiểm tra đáp án độc lập (đạt)', 'Nghi trùng nội dung với câu hỏi khác', 'Nghi trùng ngữ nghĩa với câu hỏi khác', 'AI nghi ngờ đáp án hoặc lời giải chưa khớp'), không hiển thị mã kỹ thuật tiếng Anh thô.

**Actual Result:** Hiển thị mã kỹ thuật tiếng Anh thô và bị lặp nhiều dòng giống nhau:
- `C1: DUPLICATE_NEAR_SUSPECT · câu nghi trùng a0728b96-9e09-458b-9ebc-a9bc691171bd`
- `C1: INDEPENDENT_ANSWER_CHECKED`
(lặp lại nhiều lần trên cùng một câu hỏi).

**Notes:** Phát hiện khi kiểm thử UI thủ công phân hệ Admin (F-28, UCADM14, S32). Lưu ý: nhánh local FE `fix/admin-batch-popups-and-check-labels` (`b14d918`) đã bổ sung `formatCheckResults()` nhưng chưa merge/deploy lên staging.

---

### DEF-059 — [DEFECT][T-C1] GV A bấm APPROVE chốt sớm lô sang READY_TO_FINALIZE/DONE, khóa chết GV B và chặn Admin Import

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | N/A |
| **Name** | [DEFECT][T-C1] GV A bấm APPROVE chốt sớm lô sang READY_TO_FINALIZE/DONE, khóa chết GV B và chặn Admin Import |
| **Reporter** | Hphuong01675 |
| **Submit Date** | 2026-12-25 |
| **Summary** | [DEFECT][T-C1] GV A bấm APPROVE chốt sớm lô sang READY_TO_FINALIZE/DONE, khóa chết GV B và chặn Admin Import |
| **URL** | N/A |
| **Screenshot** | N/A |
| **Platform** | N/A |
| **Operating System** | N/A |
| **Browser** | N/A |
| **Severity** | Critical |
| **Assigned to** | dangpham258 |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR #43 (`24a56ce`) |
| **Regression Test Ref** | `backend/src/modules/item-bank/application/use-cases/review/teacher-review.spec.ts` (chặn chốt sớm lô khi GV A bấm APPROVE) + `TCH_005`, `TCH_009`, `TCH_010`, `TCH_019` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** —

**Steps to Reproduce:**
—

**Expected Result:** —

**Actual Result:** —

**Notes:** N/A

---

### DEF-060 — [DEFECT][T-H1] Marker PASS (INDEPENDENT_ANSWER_CHECKED) lọt vào flags GV A/B khiến mọi câu sạch hiện 'Cảnh báo mềm'

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | N/A |
| **Name** | [DEFECT][T-H1] Marker PASS (INDEPENDENT_ANSWER_CHECKED) lọt vào flags GV A/B khiến mọi câu sạch hiện 'Cảnh báo mềm' |
| **Reporter** | Hphuong01675 |
| **Submit Date** | 2026-12-25 |
| **Summary** | [DEFECT][T-H1] Marker PASS (INDEPENDENT_ANSWER_CHECKED) lọt vào flags GV A/B khiến mọi câu sạch hiện 'Cảnh báo mềm' |
| **URL** | N/A |
| **Screenshot** | N/A |
| **Platform** | N/A |
| **Operating System** | N/A |
| **Browser** | N/A |
| **Severity** | Major |
| **Assigned to** | dangpham258 |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR #43 (`24a56ce`) + `frontend` PR #40 (`5eeee9b`) |
| **Regression Test Ref** | `backend/src/modules/item-bank/application/use-cases/review/teacher-review.spec.ts` + `frontend` `soft-flags.tsx` / S11 / S35 + `TCH_005`, `TCH_018` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** —

**Steps to Reproduce:**
—

**Expected Result:** —

**Actual Result:** —

**Notes:** N/A

---

### DEF-061 — [DEFECT][T-H4/T-H5] S11 đếm sai decidedCount/trạng thái; GV B bỏ sót FINAL_APPROVED và lỗi 404 khi mở lô chưa có FIRST_APPROVED

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | N/A |
| **Name** | [DEFECT][T-H4/T-H5] S11 đếm sai decidedCount/trạng thái; GV B bỏ sót FINAL_APPROVED và lỗi 404 khi mở lô chưa có FIRST_APPROVED |
| **Reporter** | Hphuong01675 |
| **Submit Date** | 2026-12-25 |
| **Summary** | [DEFECT][T-H4/T-H5] S11 đếm sai decidedCount/trạng thái; GV B bỏ sót FINAL_APPROVED và lỗi 404 khi mở lô chưa có FIRST_APPROVED |
| **URL** | N/A |
| **Screenshot** | N/A |
| **Platform** | N/A |
| **Operating System** | N/A |
| **Browser** | N/A |
| **Severity** | Major |
| **Assigned to** | dangpham258 |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR #43 (`24a56ce`) + `frontend` PR #40 (`5eeee9b`) |
| **Regression Test Ref** | `backend/src/modules/item-bank/application/use-cases/review/teacher-review.spec.ts` + S11 `frontend` `reviews/[batchId]/page.tsx` + `TCH_004`, `TCH_005`, `TCH_009`, `TCH_010`, `TCH_016`, `TCH_019` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** —

**Steps to Reproduce:**
—

**Expected Result:** —

**Actual Result:** —

**Notes:** N/A

---

### DEF-062 — [DEFECT][T-H2] Lộ câu AI_REJECTED cho GV qua TeacherItemAccess, GET /items và hộp việc GV A (vi phạm DC-43)

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | N/A |
| **Name** | [DEFECT][T-H2] Lộ câu AI_REJECTED cho GV qua TeacherItemAccess, GET /items và hộp việc GV A (vi phạm DC-43) |
| **Reporter** | Hphuong01675 |
| **Submit Date** | 2026-12-25 |
| **Summary** | [DEFECT][T-H2] Lộ câu AI_REJECTED cho GV qua TeacherItemAccess, GET /items và hộp việc GV A (vi phạm DC-43) |
| **URL** | N/A |
| **Screenshot** | N/A |
| **Platform** | N/A |
| **Operating System** | N/A |
| **Browser** | N/A |
| **Severity** | Major |
| **Assigned to** | dangpham258 |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR #43 (`24a56ce`) |
| **Regression Test Ref** | `backend` `teacher-item-access.spec.ts`, `item-bank-access.spec.ts`, `teacher-review.spec.ts` + `TCH_004`, `TCH_014`, `TCH_018` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** —

**Steps to Reproduce:**
—

**Expected Result:** —

**Actual Result:** —

**Notes:** N/A

---

### DEF-063 — [DEFECT][S-C1] GET /api/v1/sessions/:id/resume trả raw Redis cacheState, rò rỉ theta, se, lastSkillPicked lúc đang thi

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | N/A |
| **Name** | [DEFECT][S-C1] GET /api/v1/sessions/:id/resume trả raw Redis cacheState, rò rỉ theta, se, lastSkillPicked lúc đang thi |
| **Reporter** | Hphuong01675 |
| **Submit Date** | 2026-12-25 |
| **Summary** | [DEFECT][S-C1] GET /api/v1/sessions/:id/resume trả raw Redis cacheState, rò rỉ theta, se, lastSkillPicked lúc đang thi |
| **URL** | N/A |
| **Screenshot** | N/A |
| **Platform** | N/A |
| **Operating System** | N/A |
| **Browser** | N/A |
| **Severity** | Critical |
| **Assigned to** | dangpham258 |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR #43 (`24a56ce`) |
| **Regression Test Ref** | `backend` `resume-security.spec.ts`, `resume-session.use-case.spec.ts` + `STU_006`, `STU_021`, `STU_027` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** —

**Steps to Reproduce:**
—

**Expected Result:** —

**Actual Result:** —

**Notes:** N/A

---

### DEF-064 — [DEFECT][A-C1] Vòng lặp redirect vô hạn (ERR_TOO_MANY_REDIRECTS) khi token bị thu hồi server-side nhưng cookie apt_token chưa hết exp

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | N/A |
| **Name** | [DEFECT][A-C1] Vòng lặp redirect vô hạn (ERR_TOO_MANY_REDIRECTS) khi token bị thu hồi server-side nhưng cookie apt_token chưa hết exp |
| **Reporter** | Hphuong01675 |
| **Submit Date** | 2026-12-25 |
| **Summary** | [DEFECT][A-C1] Vòng lặp redirect vô hạn (ERR_TOO_MANY_REDIRECTS) khi token bị thu hồi server-side nhưng cookie apt_token chưa hết exp |
| **URL** | N/A |
| **Screenshot** | N/A |
| **Platform** | N/A |
| **Operating System** | N/A |
| **Browser** | N/A |
| **Severity** | Critical |
| **Assigned to** | dangpham258 |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `frontend` PR #40 (`5eeee9b`) + PR #43 (`ed91b27`, `b9410c3` sửa redirect tương đối) |
| **Regression Test Ref** | `frontend/tests/unit/auth-session.test.ts` + re-test Staging 3 hop sau deploy `frontend#43` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** —

**Steps to Reproduce:**
—

**Expected Result:** —

**Actual Result:** —

**Notes:** N/A

---

### DEF-065 — [DEFECT][A-C2] 3 route BFF Auth không forward X-Forwarded-For khiến mọi user dùng chung IP Next.js, dễ bị khóa rate-limit toàn hệ thống

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | N/A |
| **Name** | [DEFECT][A-C2] 3 route BFF Auth không forward X-Forwarded-For khiến mọi user dùng chung IP Next.js, dễ bị khóa rate-limit toàn hệ thống |
| **Reporter** | Hphuong01675 |
| **Submit Date** | 2026-12-25 |
| **Summary** | [DEFECT][A-C2] 3 route BFF Auth không forward X-Forwarded-For khiến mọi user dùng chung IP Next.js, dễ bị khóa rate-limit toàn hệ thống |
| **URL** | N/A |
| **Screenshot** | N/A |
| **Platform** | N/A |
| **Operating System** | N/A |
| **Browser** | N/A |
| **Severity** | Critical |
| **Assigned to** | dangpham258 |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `frontend` PR #40 (`5eeee9b`) |
| **Regression Test Ref** | `frontend/tests/unit/auth-password.test.ts` (`resolveClientIp` + forward `X-Forwarded-For`) + `AUTH_003` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** —

**Steps to Reproduce:**
—

**Expected Result:** —

**Actual Result:** —

**Notes:** N/A

---

### DEF-066 — [DEFECT][S-M1] GET /exam-rounds/mine và GET /exam-rounds/:id làm lộ kỳ thi DRAFT chưa công bố cho sinh viên

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | N/A |
| **Name** | [DEFECT][S-M1] GET /exam-rounds/mine và GET /exam-rounds/:id làm lộ kỳ thi DRAFT chưa công bố cho sinh viên |
| **Reporter** | Hphuong01675 |
| **Submit Date** | 2026-12-25 |
| **Summary** | [DEFECT][S-M1] GET /exam-rounds/mine và GET /exam-rounds/:id làm lộ kỳ thi DRAFT chưa công bố cho sinh viên |
| **URL** | N/A |
| **Screenshot** | N/A |
| **Platform** | N/A |
| **Operating System** | N/A |
| **Browser** | N/A |
| **Severity** | Major |
| **Assigned to** | dangpham258 |
| **Priority** | Medium |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR #43 (`24a56ce`) |
| **Regression Test Ref** | `backend` `get-student-exam-rounds.use-case.spec.ts`, `get-exam-round-detail.use-case.spec.ts`, `exam-round.controller.spec.ts`, `get-current-round-session.use-case.spec.ts` + `STU_001` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** —

**Steps to Reproduce:**
—

**Expected Result:** —

**Actual Result:** —

**Notes:** N/A

---

### DEF-067 — [DEFECT][S-H2] SubmitResponseUseCase không kiểm tra quá hạn expiresAt trước khi chấm/lưu đáp án (lách luật K5)

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | N/A |
| **Name** | [DEFECT][S-H2] SubmitResponseUseCase không kiểm tra quá hạn expiresAt trước khi chấm/lưu đáp án (lách luật K5) |
| **Reporter** | Hphuong01675 |
| **Submit Date** | 2026-12-25 |
| **Summary** | [DEFECT][S-H2] SubmitResponseUseCase không kiểm tra quá hạn expiresAt trước khi chấm/lưu đáp án (lách luật K5) |
| **URL** | N/A |
| **Screenshot** | N/A |
| **Platform** | N/A |
| **Operating System** | N/A |
| **Browser** | N/A |
| **Severity** | Major |
| **Assigned to** | dangpham258 |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR #43 (`24a56ce`) |
| **Regression Test Ref** | `backend` `submit-response.use-case.spec.ts`, `session-cleanup.service.spec.ts`, `get-active-session.use-case.spec.ts` + `STU_011`, `STU_026` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** —

**Steps to Reproduce:**
—

**Expected Result:** —

**Actual Result:** —

**Notes:** N/A

---

### DEF-068 — [DEFECT][A-H3] POST /api/auth/change-password biến lỗi JWT hết hạn (401) thành 400 CURRENT_PASSWORD_INVALID và giữ cookie chết

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | N/A |
| **Name** | [DEFECT][A-H3] POST /api/auth/change-password biến lỗi JWT hết hạn (401) thành 400 CURRENT_PASSWORD_INVALID và giữ cookie chết |
| **Reporter** | Hphuong01675 |
| **Submit Date** | 2026-12-25 |
| **Summary** | [DEFECT][A-H3] POST /api/auth/change-password biến lỗi JWT hết hạn (401) thành 400 CURRENT_PASSWORD_INVALID và giữ cookie chết |
| **URL** | N/A |
| **Screenshot** | N/A |
| **Platform** | N/A |
| **Operating System** | N/A |
| **Browser** | N/A |
| **Severity** | Major |
| **Assigned to** | dangpham258 |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR #43 (`24a56ce`) + `frontend` PR #40 (`5eeee9b`) |
| **Regression Test Ref** | `backend` `jwt-auth.guard.spec.ts` + `frontend/tests/unit/auth-password.test.ts` (`23/23` PASS) |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** —

**Steps to Reproduce:**
—

**Expected Result:** —

**Actual Result:** —

**Notes:** N/A

---

### DEF-069 — [DEFECT][ADM-C1] Sai thứ tự T3/G5 tại C3 làm ẩn và bỏ qua cờ trùng ngữ nghĩa (DUPLICATE_SEMANTIC_SUSPECT) khi Import

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | N/A |
| **Name** | [DEFECT][ADM-C1] Sai thứ tự T3/G5 tại C3 làm ẩn và bỏ qua cờ trùng ngữ nghĩa (DUPLICATE_SEMANTIC_SUSPECT) khi Import |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-25 |
| **Summary** | [DEFECT][ADM-C1] Sai thứ tự T3/G5 tại C3 làm ẩn và bỏ qua cờ trùng ngữ nghĩa (DUPLICATE_SEMANTIC_SUSPECT) khi Import |
| **URL** | N/A |
| **Screenshot** | N/A |
| **Platform** | N/A |
| **Operating System** | N/A |
| **Browser** | N/A |
| **Severity** | Critical |
| **Assigned to** | Hphuong01675 |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR #42 (`20967ec`) |
| **Regression Test Ref** | `backend` unit test thứ tự T3/G5 tại C3 (`ADM_028`..`ADM_030`) |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** —

**Steps to Reproduce:**
—

**Expected Result:** —

**Actual Result:** —

**Notes:** N/A

---

### DEF-070 — [DEFECT][ADM-H1] BFF Proxy & FE Client cắt timeout 15 giây đối với final-check và retry-checks

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | N/A |
| **Name** | [DEFECT][ADM-H1] BFF Proxy & FE Client cắt timeout 15 giây đối với final-check và retry-checks |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-25 |
| **Summary** | [DEFECT][ADM-H1] BFF Proxy & FE Client cắt timeout 15 giây đối với final-check và retry-checks |
| **URL** | N/A |
| **Screenshot** | N/A |
| **Platform** | N/A |
| **Operating System** | N/A |
| **Browser** | N/A |
| **Severity** | Major |
| **Assigned to** | Hphuong01675 |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `frontend` PR #39 (`1228f88`) |
| **Regression Test Ref** | `frontend` unit test timeout BFF Proxy/FE Client cho final-check & retry-checks (`ADM_028`, `ADM_030`, `ADM_031`) |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** —

**Steps to Reproduce:**
—

**Expected Result:** —

**Actual Result:** —

**Notes:** N/A

---

### DEF-071 — [DEFECT][ADM-M1] Lệch hợp đồng tìm kiếm Ngân hàng câu hỏi (AdminItemBank vs PrismaItemRepository.findAll)

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | N/A |
| **Name** | [DEFECT][ADM-M1] Lệch hợp đồng tìm kiếm Ngân hàng câu hỏi (AdminItemBank vs PrismaItemRepository.findAll) |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-25 |
| **Summary** | [DEFECT][ADM-M1] Lệch hợp đồng tìm kiếm Ngân hàng câu hỏi (AdminItemBank vs PrismaItemRepository.findAll) |
| **URL** | N/A |
| **Screenshot** | N/A |
| **Platform** | N/A |
| **Operating System** | N/A |
| **Browser** | N/A |
| **Severity** | Major |
| **Assigned to** | Hphuong01675 |
| **Priority** | Medium |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR #42 (`20967ec`) + `frontend` PR #39 (`1228f88`) |
| **Regression Test Ref** | `backend` + `frontend` unit test hợp đồng tìm kiếm Ngân hàng câu hỏi + `ADM_015`, `ADM_016`, `ADM_017` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** —

**Steps to Reproduce:**
—

**Expected Result:** —

**Actual Result:** —

**Notes:** N/A

---

### DEF-072 — [DEFECT][ADM-M2] GET /items thiếu validation enum query (status, skill, cefr, source) gây HTTP 500

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | N/A |
| **Name** | [DEFECT][ADM-M2] GET /items thiếu validation enum query (status, skill, cefr, source) gây HTTP 500 |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-25 |
| **Summary** | [DEFECT][ADM-M2] GET /items thiếu validation enum query (status, skill, cefr, source) gây HTTP 500 |
| **URL** | N/A |
| **Screenshot** | N/A |
| **Platform** | N/A |
| **Operating System** | N/A |
| **Browser** | N/A |
| **Severity** | Major |
| **Assigned to** | Hphuong01675 |
| **Priority** | Medium |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR #42 (`20967ec`) |
| **Regression Test Ref** | `backend` unit test validation enum query `GET /items` + `ADM_015`, `ADM_016` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** —

**Steps to Reproduce:**
—

**Expected Result:** —

**Actual Result:** —

**Notes:** N/A

---

### DEF-073 — [DEFECT][ADM-L1] FinalCheckBatchUseCase đếm thiếu softFlagged trong response

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | N/A |
| **Name** | [DEFECT][ADM-L1] FinalCheckBatchUseCase đếm thiếu softFlagged trong response |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-25 |
| **Summary** | [DEFECT][ADM-L1] FinalCheckBatchUseCase đếm thiếu softFlagged trong response |
| **URL** | N/A |
| **Screenshot** | N/A |
| **Platform** | N/A |
| **Operating System** | N/A |
| **Browser** | N/A |
| **Severity** | Minor |
| **Assigned to** | Hphuong01675 |
| **Priority** | Low |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR #42 (`20967ec`) |
| **Regression Test Ref** | `backend` unit test `FinalCheckBatchUseCase` đếm `softFlagged` + `ADM_028`, `ADM_029` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** —

**Steps to Reproduce:**
—

**Expected Result:** —

**Actual Result:** —

**Notes:** N/A

---

### DEF-074 — [DEFECT][ADM-L2] GetSystemOverviewUseCase bỏ sót trạng thái FINAL_CHECKED trong batchesNeedingAction

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | N/A |
| **Name** | [DEFECT][ADM-L2] GetSystemOverviewUseCase bỏ sót trạng thái FINAL_CHECKED trong batchesNeedingAction |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-25 |
| **Summary** | [DEFECT][ADM-L2] GetSystemOverviewUseCase bỏ sót trạng thái FINAL_CHECKED trong batchesNeedingAction |
| **URL** | N/A |
| **Screenshot** | N/A |
| **Platform** | N/A |
| **Operating System** | N/A |
| **Browser** | N/A |
| **Severity** | Minor |
| **Assigned to** | Hphuong01675 |
| **Priority** | Low |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR #42 (`20967ec`) + `0.docs` PR #76 (`5a737e7`, đồng bộ SRS Mục 9b.19) |
| **Regression Test Ref** | `backend` unit test `GetSystemOverviewUseCase` (`batchesNeedingAction` gồm `FINAL_CHECKED`) + `ADM_032` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** —

**Steps to Reproduce:**
—

**Expected Result:** —

**Actual Result:** —

**Notes:** N/A

---

### DEF-075 — [DEFECT][ADM-L3] Modal Hủy câu chờ duyệt tự đóng và xóa trắng lý do ngay cả khi API thất bại

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | N/A |
| **Name** | [DEFECT][ADM-L3] Modal Hủy câu chờ duyệt tự đóng và xóa trắng lý do ngay cả khi API thất bại |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-25 |
| **Summary** | [DEFECT][ADM-L3] Modal Hủy câu chờ duyệt tự đóng và xóa trắng lý do ngay cả khi API thất bại |
| **URL** | N/A |
| **Screenshot** | N/A |
| **Platform** | N/A |
| **Operating System** | N/A |
| **Browser** | N/A |
| **Severity** | Minor |
| **Assigned to** | Hphuong01675 |
| **Priority** | Low |
| **Status** | **Verified** |
| **Fix PR / Commit** | `frontend` PR #39 (`1228f88`) |
| **Regression Test Ref** | `frontend` unit test modal Hủy câu chờ duyệt giữ hộp thoại khi API thất bại + `ADM_025` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** —

**Steps to Reproduce:**
—

**Expected Result:** —

**Actual Result:** —

**Notes:** N/A

---

### DEF-078 — [DEFECT][TCH-026] Phiếu PDF Hồ sơ năng lực A4 tràn thành 6 trang trắng footer, mất ký tự θ, chồng chữ và lộ topicTag thô

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | N/A |
| **Name** | [DEFECT][TCH-026] Phiếu PDF Hồ sơ năng lực A4 tràn thành 6 trang trắng footer, mất ký tự θ, chồng chữ và lộ topicTag thô |
| **Reporter** | Hphuong01675 |
| **Submit Date** | 2026-12-26 |
| **Summary** | [DEFECT][TCH-026] Phiếu PDF Hồ sơ năng lực A4 tràn thành 6 trang trắng footer, mất ký tự θ, chồng chữ và lộ topicTag thô |
| **URL** | N/A |
| **Screenshot** | N/A |
| **Platform** | N/A |
| **Operating System** | N/A |
| **Browser** | N/A |
| **Severity** | Major |
| **Assigned to** | dangpham258, Hphuong01675 |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR #44 (`58c2bcb`) |
| **Regression Test Ref** | `backend` unit test `PdfKitProfileGenerator` + `TCH_026` (PDF 2 trang A4 `phieu-ho-so-nang-luc-23110289-20261226-1823.pdf`) |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** —

**Steps to Reproduce:**
—

**Expected Result:** —

**Actual Result:** —

**Notes:** N/A

---

### DEF-080 — [DEFECT][ADM_023] Trang chi tiết lô giữ cache cũ sau khi xác nhận giao việc (phải F5 mới hiện Đang duyệt)

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | ADM_023 |
| **Name** | [DEFECT][ADM_023] Trang chi tiết lô giữ cache cũ sau khi xác nhận giao việc (phải F5 mới hiện Đang duyệt) |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-26 |
| **Summary** | Sau khi bấm 'Xác nhận giao việc', trang chi tiết lô vẫn hiển thị trạng thái cũ 'Chờ giao việc' và 'Chưa giao' do chưa làm mới cache truy vấn (phải F5 mới thấy 'Đang duyệt'). |
| **URL** | /admin/item-batches/[batchId]/assign -> /admin/item-batches/[batchId] |
| **Screenshot** | - Minh chứng FAIL: https://github.com/AdaptivePlacementTestSystem/0.docs/blob/c846c1c/testing/evidence/20261226-round2/ADM_023_step5_FAIL.png |
| **Platform** | Web (Frontend) |
| **Operating System** | Windows 11 (Staging: https://staging.adaptiveplacementtest.id.vn) |
| **Browser** | Chromium (Playwright headless) |
| **Severity** | Major |
| **Assigned to** | Hphuong01675 |
| **Priority** | High |
| **Status** | **Verified** |
| **Fix PR / Commit** | `frontend` PR #41 (`4a34242`) |
| **Regression Test Ref** | `frontend/tests/unit/assign-batch.test.tsx` (invalidate `['admin-item-batch', batchId]` & `['admin-item-batches']`) + `ADM_023` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** Khi Quản trị viên giao việc cho lô câu hỏi đang ở trạng thái 'Chờ giao việc' và bấm 'Xác nhận giao việc', trình duyệt điều hướng về `/admin/item-batches/[batchId]` nhưng giao diện vẫn đọc cache cũ (trạng thái vẫn là 'Chờ giao việc', cột 'GV duyệt' và 'GV xác nhận' vẫn ghi 'Chưa giao'). Chỉ khi nhấn F5 tải lại trang thì UI mới hiển thị đúng 'Đang duyệt' và tên các giảng viên đã phân công. Điều này gây nhầm lẫn cho Admin (dễ bấm giao việc lại).

**Steps to Reproduce:**
1. Mở chi tiết 1 lô ở trạng thái 'Chờ giao việc' (`/admin/item-batches/[batchId]`), nhấn 'Giao việc'.
2. Chọn nhóm GV A (2 giảng viên), chọn GV B (khác GV A), nhập 'Hạn vòng A' và 'Hạn vòng B' hợp lệ.
3. Nhấn 'Xem trước phân công', sau đó nhấn 'Xác nhận giao việc'.
4. Quan sát ngay trạng thái lô và cột 'GV duyệt' / 'GV xác nhận' sau khi quay về trang chi tiết lô (không bấm F5).

**Expected Result:** Sau khi xác nhận giao việc, quay về trang chi tiết lô hiển thị ngay trạng thái 'Đang duyệt' cùng đúng tên 'GV duyệt' và 'GV xác nhận' đã gán.

**Actual Result:** Giao diện vẫn hiển thị trạng thái cũ 'Chờ giao việc' và cột 'GV duyệt' / 'GV xác nhận' vẫn ghi 'Chưa giao' cho tới khi tải lại trang (F5).

**Notes:** - **Tệp nguồn gợi ý kiểm tra:** `frontend/src/features/admin-item-batches/assign-batch.tsx`, `frontend/src/features/admin-item-batches/batch-detail.tsx`.
- **Hướng sửa đề xuất:** Sau khi mutation giao việc thành công, gọi `await queryClient.invalidateQueries(...)` (hoặc `refetchQueries`) cho query chi tiết lô và danh sách lô trước khi `router.push(...)` (kèm `router.refresh()` nếu trang dùng Server Component).
- Phát hiện trong kiểm thử Đợt 2 Staging (`2026-12-26`, commit đối chiếu `0.docs@c846c1c`, `F-28`, `AC-F28-01`).

---

### DEF-081 — [DEFECT][ADM_018] Trang chi tiết lô và modal xem chi tiết câu hỏi không hiển thị nhãn chủ đề (topicTag)

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | ADM_018, ADM_019 |
| **Name** | [DEFECT][ADM_018] Trang chi tiết lô và modal xem chi tiết câu hỏi không hiển thị nhãn chủ đề (topicTag) |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-26 |
| **Summary** | Giao diện chi tiết lô câu hỏi và hộp thoại 'Xem chi tiết' không hiển thị nhãn chủ đề (topicTag) của từng câu dù API đã trả về đầy đủ. |
| **URL** | /admin/item-batches/[batchId] |
| **Screenshot** | - Minh chứng `ADM_018`: https://github.com/AdaptivePlacementTestSystem/0.docs/blob/c846c1c/testing/evidence/20261226-round2/ADM_018_step5_FAIL.png - Minh chứng `ADM_019`: https://github.com/AdaptivePlacementTestSystem/0.docs/blob/c846c1c/testing/evidence/20261226-round2/ADM_019_step5_FAIL.png |
| **Platform** | Web (Frontend) |
| **Operating System** | Windows 11 (Staging: https://staging.adaptiveplacementtest.id.vn) |
| **Browser** | Chromium (Playwright headless) |
| **Severity** | Major |
| **Assigned to** | Hphuong01675 |
| **Priority** | Medium |
| **Status** | **Verified** |
| **Fix PR / Commit** | `frontend` PR #41 (`4a34242`) |
| **Regression Test Ref** | `frontend/tests/unit/admin-batch-detail.test.tsx` (`formatTopicLabel`) + `ADM_018`, `ADM_019` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** Trong cả 2 kịch bản sinh câu hỏi bằng AI — tự gán chủ đề (`ADM_018`, bỏ trống `topicTag`) và truyền chủ đề cố định (`ADM_019`, `topicTag = past_simple`) — backend đã gán và trả về đúng `topicTag` cho 100% câu hỏi trong payload API. Tuy nhiên, trên trang chi tiết lô `/admin/item-batches/[batchId]` (bảng 'Câu hỏi trong lô' lẫn hộp thoại 'Xem chi tiết'), giao diện không hiển thị nhãn chủ đề của từng câu nên Quản trị viên không thể đối chiếu trực quan chủ đề AI gán trên UI.

**Steps to Reproduce:**
1. Mở `/admin/item-batches/generate`, sinh 1 lô AI bỏ trống chủ đề (`ADM_018`) hoặc nhập chủ đề cố định `'past_simple'` (`ADM_019`).
2. Đợi lô sinh xong và chuyển sang 'Chờ giao việc'.
3. Mở bảng 'Câu hỏi trong lô' và nhấn 'Xem chi tiết' từng câu hỏi trên `/admin/item-batches/[batchId]`.

**Expected Result:** Mỗi câu hỏi hiển thị đủ nội dung, 4 phương án A–D, đáp án đúng, giải thích AI và nhãn chủ đề (`topicTag`) hợp lệ (tự gán ở `ADM_018` hoặc đúng `'past_simple'` ở `ADM_019`).

**Actual Result:** Bảng câu hỏi và hộp thoại 'Xem chi tiết' hiển thị nội dung, 4 phương án, đáp án, giải thích và kết quả kiểm tra AI nhưng hoàn toàn không hiển thị nhãn chủ đề (`topicTag`) của câu hỏi.

**Notes:** - **Tệp nguồn gợi ý kiểm tra:** `frontend/src/features/admin-item-batches/batch-detail.tsx`.
- **Hướng sửa đề xuất:** Render nhãn chủ đề (`formatTopicLabel(item.topicTag)` kèm mã hoặc badge gọn) trên mỗi dòng câu hỏi trong bảng 'Câu hỏi trong lô' và trong hộp thoại 'Xem chi tiết'.
- Phát hiện trong kiểm thử Đợt 2 Staging (`2026-12-26`, commit đối chiếu `0.docs@c846c1c`, `F-10`, `F-24`, `AC-F10-01`, `AC-F10-02`).

---

### DEF-082 — [DEFECT][ADM_027] Trang chi tiết lô phía Quản trị viên không hiển thị mốc hạn vòng A và vòng B

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | ADM_027 |
| **Name** | [DEFECT][ADM_027] Trang chi tiết lô phía Quản trị viên không hiển thị mốc hạn vòng A và vòng B |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-26 |
| **Summary** | Sau khi giao việc hoặc điều chỉnh hạn chung, mốc hạn mới cập nhật đúng ở Hộp việc Giảng viên nhưng trang chi tiết lô phía Admin không hiển thị thông tin hạn vòng A / vòng B. |
| **URL** | /admin/item-batches/[batchId] |
| **Screenshot** | - Minh chứng Hộp việc GV (đã cập nhật): https://github.com/AdaptivePlacementTestSystem/0.docs/blob/c846c1c/testing/evidence/20261226-round2/ADM_027_step4_teacher_inbox.png - Minh chứng chi tiết lô Admin (thiếu mốc hạn): https://github.com/AdaptivePlacementTestSystem/0.docs/blob/c846c1c/testing/evidence/20261226-round2/ADM_027_step4_FAIL.png |
| **Platform** | Web (Frontend) |
| **Operating System** | Windows 11 (Staging: https://staging.adaptiveplacementtest.id.vn) |
| **Browser** | Chromium (Playwright headless) |
| **Severity** | Minor |
| **Assigned to** | Hphuong01675 |
| **Priority** | Medium |
| **Status** | **Verified** |
| **Fix PR / Commit** | `backend` PR #45 (`cbd0812`) + `frontend` PR #41 (`4a34242`) |
| **Regression Test Ref** | `backend` `get-admin-batch.use-case.spec.ts` + `frontend/tests/unit/admin-batch-detail.test.tsx` + `ADM_027` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** Khi Quản trị viên dùng nút 'Điều chỉnh hạn chung' trên lô đang duyệt, hệ thống cập nhật hạn thành công (thông báo 'Đã cập nhật hạn cho các công việc chưa hoàn tất.') và phía Hộp việc Giảng viên hiển thị đúng mốc hạn mới (VD `'Hạn: 15:04 31/12/2026'`). Tuy nhiên, trên trang chi tiết lô `/admin/item-batches/[batchId]` của Admin không hiển thị mốc hạn vòng A / vòng B hiện tại nên Admin không theo dõi trực tiếp được hạn duyệt trên màn hình quản lý lô.

**Steps to Reproduce:**
1. Mở trang chi tiết 1 lô ở trạng thái 'Đang duyệt' (`/admin/item-batches/[batchId]`).
2. Nhấn 'Điều chỉnh hạn chung', nhập 'Hạn vòng A' mới, 'Hạn vòng B' mới (sau Hạn vòng A) và lý do hợp lệ rồi nhấn 'Lưu hạn'.
3. Quan sát lại trang chi tiết lô của Admin sau khi lưu thành công.

**Expected Result:** Mốc hạn vòng A và vòng B mới hiển thị khớp với ngày giờ vừa cập nhật trên cả chi tiết lô Admin lẫn Hộp việc của giảng viên được giao.

**Actual Result:** Hộp việc của giảng viên hiển thị đúng mốc hạn mới, nhưng trang chi tiết lô của Admin không hiển thị bất kỳ thông tin mốc hạn vòng A / vòng B nào.

**Notes:** - **Tệp nguồn gợi ý kiểm tra:** `frontend/src/features/admin-item-batches/batch-detail.tsx`, `frontend/src/features/admin-item-batches/batch-deadlines.tsx`.
- **Hướng sửa đề xuất:** Hiển thị mốc hạn vòng A (`reviewDeadline`) và hạn vòng B (`confirmDeadline`) ở khối thông tin tổng quan của lô trên `batch-detail.tsx` (và invalidate cache ngay sau khi bấm 'Lưu hạn').
- Phát hiện trong kiểm thử Đợt 2 Staging (`2026-12-26`, commit đối chiếu `0.docs@c846c1c`, `F-28`, `BR-24`, `AC-F28-04`).

---

### DEF-083 — [DEFECT][ADM_025] Hộp thoại Giao lại câu chưa duyệt dính chữ kỹ thuật DRAFT và khóa nút khi trống lý do

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | ADM_025 |
| **Name** | [DEFECT][ADM_025] Hộp thoại Giao lại câu chưa duyệt dính chữ kỹ thuật DRAFT và khóa nút khi trống lý do |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-26 |
| **Summary** | Hộp thoại 'Giao lại câu chưa duyệt' còn hiển thị mã trạng thái DB 'DRAFT' trên nhãn nút/thông báo và vô hiệu hóa nút xác nhận khi trống lý do thay vì báo lỗi hướng dẫn. |
| **URL** | /admin/item-batches/[batchId] |
| **Screenshot** | - Minh chứng FAIL: https://github.com/AdaptivePlacementTestSystem/0.docs/blob/c846c1c/testing/evidence/20261226-round2/ADM_025_step2_FAIL.png |
| **Platform** | Web (Frontend) |
| **Operating System** | Windows 11 (Staging: https://staging.adaptiveplacementtest.id.vn) |
| **Browser** | Chromium (Playwright headless) |
| **Severity** | Minor |
| **Assigned to** | Hphuong01675 |
| **Priority** | Low |
| **Status** | **Verified** |
| **Fix PR / Commit** | `frontend` PR #41 (`4a34242`) + PR #42 (`dea1803`) + `backend` PR #46 (`bd158f4`) |
| **Regression Test Ref** | `frontend/tests/unit/batch-reassign.test.tsx` + `backend` unit test retry `P2034` (`runSerializableTransaction`) + `ADM_025` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** Trong hộp thoại 'Giao lại câu chưa duyệt' của lô đang duyệt:
1. Nhãn nút xác nhận vẫn chứa từ tiếng Anh kỹ thuật `DRAFT` thay vì nhãn tiếng Việt (`chưa duyệt` / `Chờ duyệt vòng 1`), không nhất quán với quy ước UI tiếng Việt của hệ thống.
2. Khi đã chọn 2 giảng viên khác nhau nhưng để trống ô 'Lý do giao lại', nút xác nhận bị vô hiệu hóa (`disabled`) nên người dùng không bấm được để thấy thông báo cảnh báo `'Chọn hai giảng viên khác nhau và nhập lý do.'` như kỳ vọng trong `ADM_025` Bước 2.

**Steps to Reproduce:**
1. Mở trang chi tiết 1 lô 'Đang duyệt' có ít nhất 1 câu 'Chờ duyệt vòng 1' và nhấn 'Giao lại câu chưa duyệt'.
2. Chọn 'GV A hiện tại' và 'GV A thay thế' khác nhau, để trống ô 'Lý do giao lại' rồi thử bấm nút xác nhận.

**Expected Result:** Nhãn nút hiển thị tiếng Việt chuẩn (không chứa từ kỹ thuật `DRAFT`); khi trống lý do hiển thị cảnh báo `'Chọn hai giảng viên khác nhau và nhập lý do.'` và không thực hiện giao lại.

**Actual Result:** Nút xác nhận chứa chữ kỹ thuật `DRAFT` và bị vô hiệu hóa khi trống lý do, không hiển thị cảnh báo như kỳ vọng.

**Notes:** - **Tệp nguồn gợi ý kiểm tra:** `frontend/src/features/admin-item-batches/batch-reassign.tsx`.
- **Hướng sửa đề xuất:** Đổi toàn bộ chữ `DRAFT` hiển thị cho người dùng trong `batch-reassign.tsx` sang tiếng Việt (`câu chưa duyệt` / `Chờ duyệt vòng 1`). Đồng thời cho phép bấm nút để hiển thị inline validation `'Chọn hai giảng viên khác nhau và nhập lý do.'` (hoặc hiển thị dòng nhắc ngay dưới ô lý do và đồng bộ với `ADM_025` Bước 2).
- Phát hiện trong kiểm thử Đợt 2 Staging (`2026-12-26`, commit đối chiếu `0.docs@c846c1c`, `F-28`, `BR-22`, `AC-F28-02`).

---

### DEF-084 — [DEFECT][ADM_007] Tài khoản Admin đang đăng nhập (admin@example.test) không hiển thị trong tab Giảng viên

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | ADM_007 |
| **Name** | [DEFECT][ADM_007] Tài khoản Admin đang đăng nhập (admin@example.test) không hiển thị trong tab Giảng viên |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-26 |
| **Summary** | Tài khoản Admin seed (admin@example.test) không xuất hiện trong tab 'Giảng viên' nên không thể kiểm tra khóa nút tự khóa / thu hồi quyền Admin cho chính mình trên UI. |
| **URL** | /admin/users/teachers (GET /api/v1/admin/users?role=TEACHER) |
| **Screenshot** | - Minh chứng FAIL: https://github.com/AdaptivePlacementTestSystem/0.docs/blob/c846c1c/testing/evidence/20261226-round2/ADM_007_step6_FAIL.png |
| **Platform** | Fullstack (FE + BE) |
| **Operating System** | Windows 11 (Staging: https://staging.adaptiveplacementtest.id.vn) |
| **Browser** | Chromium (Playwright headless) |
| **Severity** | Minor |
| **Assigned to** | Hphuong01675 |
| **Priority** | Medium |
| **Status** | **Verified** |
| **Fix PR / Commit** | `0.docs` PR #89 (`370f4c6`) — giữ nguyên hành vi BE ẩn Admin đang đăng nhập, cập nhật kỳ vọng YAML `ADM_007` |
| **Regression Test Ref** | `testing/cases-round2/admin.yaml` (`ADM_007` Bước 6) |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** Các bước 1–5 của `ADM_007` (nâng 1 Giảng viên lên Admin, kiểm tra khóa nút 'Khóa'/'Gửi lại mật khẩu tạm' đối với Admin, thu hồi quyền Admin về Giảng viên) đều hoạt động chính xác. Tuy nhiên ở bước 6, khi tìm tài khoản Admin đang đăng nhập (`admin@example.test`) trong tab 'Giảng viên' (`/admin/users/teachers`), bảng trả về `'Không có tài khoản nào khớp.'` (nguyên nhân nhiều khả năng do query tab Giảng viên lọc theo `teacherProfile` có sẵn trong khi tài khoản Admin seed không có bản ghi `teacherProfile`).

**Steps to Reproduce:**
1. Đăng nhập Quản trị viên (`admin@example.test`), mở `/admin/users/teachers`.
2. Tìm kiếm `'admin@example.test'` trong ô tìm kiếm của tab 'Giảng viên'.

**Expected Result:** Hiển thị dòng tài khoản Admin đang đăng nhập với các nút `'Khóa'` và `'Thu hồi Admin'` bị vô hiệu hóa kèm gợi ý `'Bạn không thể thực hiện thao tác này với chính mình.'`.

**Actual Result:** Không tìm thấy dòng tài khoản `admin@example.test` trong tab 'Giảng viên' (bảng hiển thị `'Không có tài khoản nào khớp.'`).

**Notes:** - **Tệp nguồn gợi ý kiểm tra:** `backend/src/modules/user-admin/` (truy vấn danh sách tab Giảng viên / Admin) và `frontend/src/features/admin-users/accounts-view.tsx`.
- **Hướng sửa đề xuất (Phương chọn 1 trong 2):**
  1. *(Khuyến nghị)* Bổ sung điều kiện liệt kê tất cả `User` có `role IN ('TEACHER', 'ADMIN')` trong tab Giảng viên (không ép phải có `teacherProfile`, hiển thị `—` ở cột Mã GV cho Admin seed) để Admin thấy đầy đủ danh sách Admin và thấy rõ nút bảo vệ chính mình / Admin cuối.
  2. Hoặc nếu thiết kế chỉ hiển thị tài khoản có `teacherProfile`, cập nhật lại tiền điều kiện & Bước 6 `ADM_007` trong `cases-round2/admin.yaml` dùng tài khoản Admin được nâng từ Giảng viên.
- Phát hiện trong kiểm thử Đợt 2 Staging (`2026-12-26`, commit đối chiếu `0.docs@c846c1c`, `F-22`, `BR-17`, `BR-18`, `AC-F22-02`).

---

### DEF-085 — [DEFECT][R2-UI-YAML] Tổng hợp 5 ca lệch hành vi UI và kỳ vọng TC Đợt 2 (AUTH_001, AUTH_014, ADM_010, ADM_014, ADM_020)

| Trường (Bảng 6.2) | Nội dung |
|---|---|
| **TestCase ID** | AUTH_001, AUTH_014, ADM_010, ADM_014, ADM_020 |
| **Name** | [DEFECT][R2-UI-YAML] Tổng hợp 5 ca lệch hành vi UI và kỳ vọng TC Đợt 2 (AUTH_001, AUTH_014, ADM_010, ADM_014, ADM_020) |
| **Reporter** | dangpham258 |
| **Submit Date** | 2026-12-26 |
| **Summary** | Gom 5 ca Fail Đợt 2 thuộc nhóm lệch nhãn/điều hướng/UX giữa code FE hiện tại và kỳ vọng trong cases-round2/*.yaml để chốt hướng sửa code hay cập nhật YAML. |
| **URL** | /teacher/items, /student/dashboard, /admin/exam-rounds/new, /admin/exam-rounds/[id]/edit, /admin/item-batches/import |
| **Screenshot** | - `AUTH_001`: https://github.com/AdaptivePlacementTestSystem/0.docs/blob/c846c1c/testing/evidence/20261226-round2/AUTH_001_step5_FAIL.png - `AUTH_014`: https://github.com/AdaptivePlacementTestSystem/0.docs/blob/c846c1c/testing/evidence/20261226-round2/AUTH_014_step6_FAIL.png - `ADM_010`: https://github.com/AdaptivePlacementTestSystem/0.docs/blob/c846c1c/testing/evidence/20261226-round2/ADM_010_step5_FAIL.png - `ADM_014`: https://github.com/AdaptivePlacementTestSystem/0.docs/blob/c846c1c/testing/evidence/20261226-round2/ADM_014_step2_FAIL.png - `ADM_020`: https://github.com/AdaptivePlacementTestSystem/0.docs/blob/c846c1c/testing/evidence/20261226-round2/ADM_020_step6_FAIL.png |
| **Platform** | Web (Frontend) |
| **Operating System** | Windows 11 (Staging: https://staging.adaptiveplacementtest.id.vn) |
| **Browser** | Chromium (Playwright headless) |
| **Severity** | Minor |
| **Assigned to** | Hphuong01675 |
| **Priority** | Low |
| **Status** | **Verified** |
| **Fix PR / Commit** | `frontend` PR #41 (`4a34242`) + `0.docs` PR #89 (`370f4c6`, đồng bộ YAML `cases-round2`) |
| **Regression Test Ref** | `frontend/tests/unit` + `testing/cases-round2/{auth,admin}.yaml` + `AUTH_001`, `AUTH_014`, `ADM_010`, `ADM_014`, `ADM_020` |
| **CI Run Link** | CI main 26/12/2026: BE pipeline [51961492471](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) (840/840 unit, 59/59 E2E); FE pipeline [51961447048](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) (425/425 unit, 6/6 Playwright) |

**Description:** Trong đợt kiểm thử 50 TC `reviewed_by: Đăng` trên Staging (`2026-12-26`), 5 ca sau bị Fail do lệch giữa hành vi FE hiện tại và mô tả kỳ vọng trong `cases-round2/{auth,admin}.yaml` (không làm hỏng luồng nghiệp vụ cốt lõi). Gom chung vào 1 Issue để Phương quyết định từng mục nên **chỉnh nhẹ FE** hay **cập nhật câu chữ YAML**:

1. **`AUTH_001` (Bước 5 — chắc chắn chỉ cần sửa YAML):** Sidebar Giảng viên hiện `'Hồ sơ sinh viên'` (đúng nhãn mới đã chuẩn hóa), nhưng `auth.yaml` vẫn ghi `'Tra cứu sinh viên'`.
2. **`AUTH_014` (Bước 6):** Admin gõ trực tiếp `/student/dashboard` bị tự động chuyển về `/admin/dashboard` (do `frontend/src/app/(student)/layout.tsx` redirect) thay vì hiện trang `'Không có quyền truy cập'` như khi Admin vào `/teacher/tasks/reviews` (lưu ý: `STU_022` bên phần Phương test cũng ghi nhận hành vi tương tự).
3. **`ADM_010` (Bước 5):** Bấm `'Lưu bản nháp'` ở `create-exam-round-view.tsx` báo `'Đã tạo bản nháp kỳ thi.'` nhưng điều hướng về danh sách `/admin/exam-rounds` thay vì vào thẳng `/admin/exam-rounds/[roundId]`.
4. **`ADM_014` (Bước 2):** Màn hình Sửa kỳ thi ở trạng thái `'Đã lên lịch'` (`edit-exam-round-view.tsx`) ẩn hoàn toàn 2 ô `'Tên kỳ thi'` và `'Thời lượng'` thay vì hiển thị ở chế độ chỉ đọc (`disabled`).
5. **`ADM_020` (Bước 6):** Lưu 1 lô câu hỏi Excel (`import-batch.tsx`) chuyển thẳng sang `/admin/item-batches/[batchId]` mà không hiển thị toast `'Đã tạo ...'`.

**Steps to Reproduce:**
1. **`AUTH_001` B5:** Đăng nhập Giảng viên, quan sát 4 mục trên thanh điều hướng `/teacher/items`.
2. **`AUTH_014` B6:** Đăng nhập Admin, gõ trực tiếp `/student/dashboard` trên thanh địa chỉ.
3. **`ADM_010` B5:** Tạo kỳ thi Bản nháp hợp lệ tại `/admin/exam-rounds/new` và bấm `'Lưu bản nháp'`.
4. **`ADM_014` B2:** Mở trang Sửa (`/edit`) của 1 kỳ thi ở trạng thái `'Đã lên lịch'`.
5. **`ADM_020` B6:** Import 4 câu hỏi Excel hợp lệ tại `/admin/item-batches/import`, nhập tên lô và bấm `'Lưu lô'` → xác nhận.

**Expected Result:** Khớp 100% giữa hành vi FE và kỳ vọng từng bước trong `cases-round2/auth.yaml` & `cases-round2/admin.yaml`.

**Actual Result:** - `AUTH_001`: Sidebar GV hiển thị `'Hồ sơ sinh viên'` (khác `'Tra cứu sinh viên'` trong YAML).
- `AUTH_014`: Admin vào `/student/dashboard` bị redirect về `/admin/dashboard` thay vì hiện trang `'Không có quyền truy cập'`.
- `ADM_010`: Lưu bản nháp quay về `/admin/exam-rounds` thay vì vào `/admin/exam-rounds/[roundId]`.
- `ADM_014`: Màn Sửa kỳ thi `'Đã lên lịch'` ẩn hẳn 2 ô Tên & Thời lượng thay vì hiển thị chỉ đọc.
- `ADM_020`: Lưu 1 lô Excel chuyển thẳng chi tiết lô không có toast `'Đã tạo ...'`.

**Notes:** - **Tệp nguồn liên quan:**
  - `0.docs/testing/cases-round2/auth.yaml` (`AUTH_001`)
  - `frontend/src/app/(student)/layout.tsx` (`AUTH_014`)
  - `frontend/src/features/admin-exam-rounds/create-exam-round-view.tsx` (`ADM_010`)
  - `frontend/src/features/admin-exam-rounds/edit-exam-round-view.tsx` (`ADM_014`)
  - `frontend/src/features/admin-item-batches/import-batch.tsx` (`ADM_020`)
- **Lưu ý bổ sung cho `ADM_041` (đã Pass):** Email tư vấn học thuật do `admin@example.test` gửi nhận đủ nội dung nhưng bị Gmail phân loại vào mục **Thư rác (Spam)** do `Reply-To` dùng domain `.test` — khi demo bảo vệ nên dùng tài khoản Admin có địa chỉ email thật.
- Phát hiện trong kiểm thử Đợt 2 Staging (`2026-12-26`, commit đối chiếu `0.docs@c846c1c`).

---
