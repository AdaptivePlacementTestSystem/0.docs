# Kế hoạch triển khai: Phiên thi & Dual-Write đồng bộ (`F-04`)

- Slug: `f04-test-session-dual-write`
- F-ID (SRS Mục IX): **F-04** (Test Session — Dual-Write: Redis state cache + PostgreSQL source of truth, chống mất dữ liệu & race condition)
- Phạm vi: ☑ Tiểu luận (TL)  ☐ Đặc tả Khóa luận (KL) — đối chiếu bảng "Must-Have TL vs Spec KL", SRS Mục XIV (`BullMQ Async Write` chuyển sang `[KL]` theo `DG-05`)
- Ngày tạo kế hoạch: `2026-12-11` *(bổ sung tài liệu truy vết tổng hợp cho module `test-session` đã triển khai trên `develop`)*
- Người phụ trách: Đăng
- Tuần thực hiện (link): `tracking/weekly-log/Tuan-03.md` → `tracking/weekly-log/Tuan-13.md`

> Kế hoạch bổ sung nhằm hoàn thiện truy vết `F-01..F-10` theo chuẩn `rubric-tracker`, liên kết với các đợt vá bảo mật/hồi phục tại `tracking/feature-plans/p0-critical-fixes-hardening.md`.

## 1. Tham chiếu bắt buộc

- SRS: Mục **IV.5** (Stopping Criterion & luật K5 `#77`), Mục **VIII** (Dual-Write & Redis Key Schema `TTL 7200s`), Mục **IX** (`F-04`), Mục **IXb / BR-10, BR-11, BR-12**, Mục **X** (`/api/v1/sessions/*`, `/api/v1/exam-rounds/:roundId/session/current`), Mục **XV / 15.2, 15.5** (Redis State Machine `WAITING_FOR_ANSWER` / `READY_FOR_NEXT` & Recovery).
- Class Diagram liên quan: `TestSession`, `SessionResponse`, `SessionCacheState`, `EAPComputationState`, `ExamRound` (`Composition`), `Student` (`Mo_ta_So_do_Lop_ClassDiagram.md` Mục 2.1–2.3, 8).
- Interface/pattern có sẵn cần tuân theo:
  - Repository pattern: `PrismaTestSessionRepository` tách biệt persistence khỏi Use Case; `RedisSessionCacheService` quản lý L1 cache fail-open (`enableOfflineQueue: false`, `retryStrategy: () => null`).
  - State Machine Redis (SRS 15.5): `READY_FOR_NEXT` ↔ `WAITING_FOR_ANSWER`.
- Tiêu chí rubric bị ảnh hưởng: TC2.1 (truy vết kiến trúc & thiết kế OOP), TC2.5 (kiểm thử hồi phục & race condition), NFR 15.2 (Data durability).

## 2. Thiết kế OOP dự kiến & Hiện thực đã kiểm chứng

- Class/UseCase trong `backend/src/modules/test-session/`:
  - Domain: `TestSessionEntity` (`domain/entities/test-session.entity.ts`), `SessionResponseEntity` (`domain/entities/session-response.entity.ts`).
  - Application: `StartSessionUseCase`, `GetActiveSessionUseCase`, `GetCurrentRoundSessionUseCase`, `ResumeSessionUseCase`, `SubmitResponseUseCase`, `ComputeResultUseCase`, `GetSessionResultUseCase`, `GetSessionReviewUseCase`, `SessionCleanupService`.
  - Infrastructure: `PrismaTestSessionRepository`, `RedisSessionCacheService`.
  - Presentation: `TestSessionController` (`/api/v1/sessions/*`); endpoint `GET /api/v1/exam-rounds/:id/session/current` được khai báo trên `ExamRoundController` (`exam-round`) và ủy quyền cho `GetCurrentRoundSessionUseCase`.
- Pattern áp dụng:
  - **Synchronous Dual-Write (`DG-05`):** `SubmitResponseUseCase` ghi `SessionResponse` trực tiếp vào PostgreSQL (unique `[sessionId, itemId]`), cập nhật `SessionCacheState` trên Redis và trả kèm `sessionStatus` (`'IN_PROGRESS' | 'COMPLETED' | 'ABANDONED'`).
  - **PostgreSQL Reconstruct (`C-4`):** Khi Redis miss/restart, `ResumeSessionUseCase`, `GetCurrentRoundSessionUseCase`, `TestSessionController.getNextItem` và `SubmitResponseUseCase` tái tạo đồng bộ `theta`, `se`, `lastSkillPicked`, `thetaInit`, `priorSD = Math.sqrt(priorVariance)` (`1.0`) và `itemsAdministered` từ `session_responses`.
  - **Ownership & Cross-Round Guard:** Chỉ `STUDENT` chủ phiên mới được thao tác; `GET /exam-rounds/:roundId/session/current` đối chiếu cả `examRoundId` lẫn `studentId`.
- Điểm mở rộng cho KL: Tách ghi `SessionResponse` qua hàng đợi bất đồng bộ `BullMQ` (`[KL]`, `DG-05`) để giảm latency ghi ở tải cao mà vẫn giữ nguyên `TestSessionController` và State Machine Redis.
- Rủi ro đã phòng tránh:
  - Race condition double-submit / spam F5 → chặn bằng State Machine `WAITING_FOR_ANSWER` + `currentItemId` trong `SubmitResponseUseCase` và `UNIQUE(session_id, item_id)` ở PostgreSQL.
  - Phiên quá hạn `< 8` câu → `abandon()` chuyển `ABANDONED` (luật K5), không tạo `LanguageProfile`, trả `sessionStatus: 'ABANDONED'` (`Q-03` PA-A).

## 3. Câu hỏi cần chốt & Quyết định

| # | Câu hỏi | Phương án đã đưa ra & đánh đổi (trade-off) | Quyết định | Lý do chọn | Ngày chốt | Đã nhắc ở báo cáo tuần nào |
|---|---|---|---|---|---|---|
| 1 | Kiến trúc ghi `session_responses`: dùng `BullMQ` async hay Dual-Write đồng bộ trong Tiểu luận (`DG-05`)? | (A) Cài `BullMQ` worker ghi bất đồng bộ ngay trong TL. (B) Dùng Dual-Write đồng bộ PostgreSQL + Redis cache ở TL, giữ `BullMQ` sang `[KL]`. | **B (`DG-05` / `C-2`)** | Loại bỏ cửa sổ mất dữ liệu hàng đợi và giảm độ phức tạp vận hành staging 2 GB RAM, khớp mã thật. | 2026-12-09 | `Tuan-13.md` / `DECISIONS_LOG.md` |
| 2 | Cách xử lý khôi phục `lastSkillPicked` & `priorSD` khi Redis cache miss (`C-4`)? | (A) Fallback cứng `0.35` và random lại skill đầu. (B) Tái tạo `lastSkillPicked` từ `session_responses` cuối cùng và fallback `priorSD = 1.0`, `thetaInit = -0.5` từ `ConfigService`. | **B (`C-4`)** | Tránh gãy alternate round-robin và tránh báo khống `CEFRConfidence.HIGH`. | 2026-12-09 | `Tuan-13.md` / `DECISIONS_LOG.md` |
| 3 | Khi quá hạn `< 8` câu (`ABANDONED`), hợp đồng `SubmitResponse` có trả kèm `sessionStatus` không (`Q-03`)? | (A) Thêm `sessionStatus?: 'IN_PROGRESS' \| 'COMPLETED' \| 'ABANDONED'`. (B) Giữ DTO cũ để FE tự suy từ `itemCount < 8`. | **A (`Q-03` PA-A)** | Trạng thái phiên là sự thật nghiệp vụ ở BE, tránh FE hardcode ngưỡng. | 2026-12-10 | `Tuan-13.md` |

## 4. Kế hoạch test & Kiểm chứng thực tế

- Unit test đã có trong `backend/src/modules/test-session/`:
  - `test-session.entity.spec.ts`, `prisma-test-session.repository.spec.ts`, `redis-session-cache.service.spec.ts`
  - `start-session.use-case.spec.ts`, `submit-response.use-case.spec.ts`, `compute-result.use-case.spec.ts`
  - `get-active-session.use-case.spec.ts`, `get-current-round-session.use-case.spec.ts`, `get-session-result.use-case.spec.ts`, `resume-session.use-case.spec.ts`, `session-cleanup.service.spec.ts`
  - `redis-recovery.spec.ts`, `test-session.controller.spec.ts`, `session-idor.spec.ts`, `session-permissions.spec.ts`, `resume-security.spec.ts`
- Integration / E2E test: `backend/test/test-session-redis-recovery.e2e-spec.ts` (khi có Redis/Postgres thật).
- Edge cases: timeout `< 8` câu (`ABANDONED`), timeout `>= 8` câu (`COMPLETED` + `TIMEOUT`), submit khi `READY_FOR_NEXT` hoặc sai `itemId`, Redis miss khôi phục `lastSkillPicked`, cross-round IDOR.

## 5. Trạng thái

- [x] Đã hoàn thiện thiết kế & đối chiếu SRS/Class Diagram
- [x] Đã triển khai trên `backend` (`test-session` module) và `frontend` (`ExamRunner`)
- [x] Test pass (nằm trong bộ `738/738` unit tests BE trên `develop`)
- [x] Đã merge — PR `backend#23` (`70a86c7`), `backend#24` (`59f5e41`), `frontend#20` (`5ef7a2e`)
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` và `tracking/weekly-log/Tuan-13.md`
