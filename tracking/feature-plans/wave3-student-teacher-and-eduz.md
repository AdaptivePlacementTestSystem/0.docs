# Kế hoạch triển khai: Wave 3 — Student, Teacher & EduZ (T-W3-02 / T-W3-04 / T-W3-05)

- Slug: `wave3-student-teacher-and-eduz`
- F-ID (SRS Mục IX): **F-07** (Language Profile / EduZ M2M), **F-08** (Student — xem kết quả & lịch sử), **F-09** (Teacher — tra cứu hồ sơ, báo cáo thống kê), **F-26** (GV A duyệt/sửa/từ chối câu hỏi)
- Mã hạng mục nội bộ: `T-W3-02`, `T-W3-04`, `T-W3-05` (BE + FE Student/Teacher)
- Phạm vi: ☑ Tiểu luận (TL) ☐ Đặc tả Khóa luận (KL) — đối chiếu bảng "Must-Have TL vs Spec KL", SRS Mục XIV
- Ngày tạo kế hoạch: 2026-12-10
- Người phụ trách: **Đăng** (toàn bộ phạm vi dưới đây, cả BE và FE Student/Teacher), gồm cả phần dọn biến thừa theo `Q-04` sau khi Phương đồng thuận (`2026-12-10`). Các hạng mục **Admin** vẫn giữ nguyên chờ **Phương** chốt.
- Tuần thực hiện (link): `tracking/weekly-log/Tuan-13.md` (chưa tạo — bắt buộc bổ sung mục "Thay đổi thiết kế & lý do" khi chốt báo cáo tuần 13)

> File này được tạo **trước khi code** theo `tracking/PROMPT_TEMPLATE_FEATURE.md`. Wave 3 dùng **Cách A**: mỗi repo checkout một nhánh độc lập trực tiếp từ `develop`, **không** xếp lên các nhánh `fix/` của Wave 2 (`fix/uat-student-teacher-bugs`, `fix/staging-uat-*`) để tránh xung đột merge và để Đăng chủ động thứ tự merge.

---

## 1. Tham chiếu bắt buộc

- **SRS:** Mục **VII** (Language Competency Profile — JSON Schema v1), Mục **IX** (F-07, F-08, F-09, F-26), Mục **4.6** (Mapping $\theta$ → CEFR), Mục **4.5** (điều kiện dừng), Mục **6.2** (LanguageProfile lưu lai cột + JSONB), Mục **IXb / BR-27** (chạy lại luật cứng + T1–T2 sau khi GV A sửa), Mục **XIV / R20** (lọc trùng: mềm giữa hai ngưỡng, cứng ở ngưỡng cao, không có `pg_trgm` thì tính T2 trong ứng dụng), Mục **15.4** (RBAC `ProfileAccessGuard`).
- **Quyết định đã chốt:** `DECISIONS_LOG.md` **#32** (404 cho cả "không tồn tại" và "không có quyền" — chống dò MSSV), **#15/#18/#22** (single-tenant, `LanguageProfile` lai cột + JSONB), **`DG-04`** (ngưỡng T2 `0.65` mềm / `0.85` cứng, đọc từ env), **`C-1..C-5`** (đồng bộ nghiệm thu), và **mục 2026-12-10 của Wave 3** trong cùng file.
- **Class Diagram liên quan:** `LanguageProfile` (chứa `SkillProfile`, `ErrorPattern`, `TestMetadata`, `AbilityEstimate`), `LanguageProfileService` / `ExportForEduZUseCase`, `ProfileAccessGuard`, `ClassReport` / `GenerateClassReportUseCase`, `Item` / `ItemCheckResult` / `EditItemUseCase` / `ReviewItemUseCase` (xem `Mo_ta_So_do_Lop_ClassDiagram.md`, `SRS_TLCN_ClassDiagram_Analysis.md`).
- **Interface/pattern có sẵn cần tuân theo:** Guard + Policy thuần (`profile-access.policy.ts`), Use Case tách khỏi Controller (CQRS-lite/MediatR-style đang dùng), `contentFingerprint()` (`item-generation/domain/content-fingerprint.ts`), `trigramSimilarity()` / `classifySimilarity()` (`item-generation/domain/text-similarity.ts`), `readT2Thresholds()` (`item-generation/domain/duplicate-config.ts`), `PrismaLanguageProfileRepository`, `PrismaProfileTargetLookup`.
- **Tiêu chí rubric bị ảnh hưởng:** **TC2.1** (nhất quán SRS ↔ code ↔ API ↔ UI, mọi thay đổi thiết kế có lý do), **TC2.4** (Clean Architecture/SOLID, không rò rỉ `PrismaService` vào Controller), **TC2.5** (test case + defect log cho các lỗi UI/UX đã ghi nhận), **TC1** (tính trung thực của dữ liệu hiển thị — không bịa số liệu).

### 1.1. Truy vết (Traceability)

| Hạng mục | F-ID | SRS / Quy tắc | Quyết định | Backend (đường dẫn tương đối repo `backend/`) | Frontend (đường dẫn tương đối repo `frontend/`) | Test |
|---|---|---|---|---|---|---|
| `T-W3-02` — EduZ JSON Schema v1 | F-07, P1-7 | SRS VII, SRS 4.6, SRS 6.2 | `Q-05` (PA-A), `Q-05b/c/d` | `src/modules/language-profile/application/use-cases/export-for-eduz.use-case.ts`, `.../application/mappers/eduz-profile.mapper.ts` (mới), `.../presentation/profile-response.dto.ts`, `src/shared/utils/cefr-label.util.ts` (mới), `src/config/configuration.ts`, `src/modules/test-session/application/use-cases/compute-result.use-case.ts` (làm giàu `test_metadata`) | `openapi.json`, `src/lib/api/schema.d.ts` (chỉ đồng bộ type; không UI mới) | `export-for-eduz.use-case.spec.ts`, `cefr-label.util.spec.ts`, `export-csv.use-case.spec.ts`, `compute-result.use-case.spec.ts` |
| `T-W3-04` — Quyền hồ sơ + reporting | F-07, F-09 | SRS 15.4, SRS 9 (UCGV07/08), QĐ #32 | `Q-06a`, `Q-06b` | `.../language-profile/presentation/guards/profile-access.guard.ts`, `.../domain/policies/profile-access.policy.ts`, `src/modules/reporting/**` (3 use case + controller + module) | `src/features/reports/reports-view.tsx`, `src/features/reports/student-profile-view.tsx` | `profile-access.guard.spec.ts`, `generate-class-report.use-case.spec.ts`, `get-class-error-patterns.use-case.spec.ts`, `export-csv.use-case.spec.ts`, `reporting.controller.spec.ts` |
| `T-W3-04` — Guard đầu vào | F-07, F-09 | SRS X (API contract) | `Q-06e` (hoãn `TestSessionController`) | `exam-round.controller.ts` (`:id/session/current`), `item-bank.controller.ts` (`:id`, `limit`), `teacher-review.controller.ts` (`:batchId`, `:id`) | — | `item-bank.controller.spec.ts`, `reporting.controller.spec.ts`, e2e `exam-round` |
| `T-W3-05` BE — T2 sau khi sửa | F-26 | SRS IXb, BR-27, R20, `DG-04` | `Q-06c` | `item-bank/.../review/edit-item.use-case.ts`, `item-bank/.../review/review-item.use-case.ts`, `item-bank/domain/duplicate-detector.ts` (mới), `item-generation/domain/text-similarity.ts` (tái dùng) | — (chỉ nhận `flags` qua `ReviewItemDetailDto`) | `teacher-review.spec.ts`, `duplicate-detector.spec.ts` |
| `T-W3-05` FE — Student UX trung thực | F-08 | SRS IX (F-08), SRS 4.5, 4.6 | `Q-06d` | — | `src/features/result/review-view.tsx`, `src/features/result/result-card.tsx`, `src/features/exam/exam-intro.tsx`, `src/lib/api/normalize.ts` | `review-view.test.tsx`, `result-card.test.tsx`, `exam-intro.test.tsx`, `normalize.test.ts` |
| `T-W3-05` FE — Teacher UX trung thực | F-09, F-26 | SRS IX (F-09, F-26), SRS 4.6, R20 | `Q-06d` | — | `src/features/reports/student-profile-view.tsx`, `src/features/reports/reports-view.tsx`, `src/features/items/item-list.tsx`, `src/features/items/item-detail.tsx`, `src/lib/api/types.ts`, `src/messages/vi.ts` | `student-profile-view.test.tsx`, `reports-view.test.tsx`, `item-list.test.tsx` |
| `T-W3-05` FE — i18n nội bộ | F-09, F-26 | SRS IX, TC2.5 | `Q-06d` | — | `src/app/(teacher)/teacher/tasks/reviews/[batchId]/page.tsx`, `.../tasks/confirms/page.tsx`, `.../tasks/confirms/[batchId]/page.tsx`, `src/components/review/diff-viewer.tsx`, `src/messages/vi.ts` | `diff-viewer.test.tsx`, `confirms-page.test.tsx` |

### 1.2. Phạm vi

**Trong phạm vi Wave 3 (Đăng chốt, Cách A — độc lập Wave 2):**

1. `T-W3-02` — `ExportForEduZUseCase` + `EduZProfileResponseDto` khớp **SRS VII JSON Schema v1**; formatter CEFR dùng chung; chuẩn hoá bản ghi cũ bằng **map ở read-path** (`EduZProfileMapper`) + làm giàu `test_metadata` tại `ComputeResultUseCase` (không migration phá huỷ JSONB); regenerate OpenAPI (BE) và sync `openapi.json` + `schema.d.ts` (FE).
2. `T-W3-04` — `ProfileAccessGuard` theo QĐ #32 + giới hạn `studentCode === 'me'`; reporting "1 hồ sơ mới nhất mỗi SV" đồng nhất 3 use case (Phân phối, Thống kê điểm yếu, Xuất CSV `distribution` + `profiles`); xoá `GetErrorPatternsUseCase` (dead code); tách `ListReportExamRoundsUseCase`; guard `ParseUUIDPipe` + cap `limit` 1..100.
3. `T-W3-05` BE — kiểm tra trùng gần T2 khi `EditItemUseCase` và `ReviewItemUseCase(APPROVE)`; lưu `ItemCheckResult` mức `SOFT`.
4. `T-W3-05` FE — Student UX (empty state, chặn bắt đầu thi sai điều kiện, bỏ fallback bịa); Teacher UX (hồ sơ không có `latest`, chặn "Gửi tư vấn" khi thiếu email, bỏ ghi chú/lộ trình bịa, đủ 6 mức CEFR, loại `AI_REJECTED` khỏi bộ lọc GV); dọn mã nội bộ khỏi i18n.

**Ngoài phạm vi (giữ nguyên, chờ Phương):**

- Toàn bộ hạng mục **Admin-only** đang chờ Phương (màn quản trị, thống kê AI, import/export Admin). Không sửa file Admin-only để tránh hai người chồng nhánh. **`Q-04` không còn nằm ở đây:** Phương & Đăng đã đồng thuận PA-A ngày `2026-12-10` (cắt sang `[KL]` + dọn `JWT_REFRESH_EXPIRES_IN`).
- **Không** sửa `TestSessionController` (Wave 2 `fix/` đang chạm) — xem `Q-06e`.
- **Không** đổi công thức CAT/EAP, ngưỡng dừng, `outlierThetaMax` hay `CEFRConfidence` (`C-3`, `C-4` đã chốt).
- **Không** tạo bảng/cột DB mới và **không** chạy migration phá huỷ JSONB; dữ liệu cũ được chuẩn hoá ngay ở read-path.
- **Không** đụng `backend` / `frontend` từ repo `0.docs` (kế hoạch này chỉ ghi tài liệu).

---

## 2. Thiết kế OOP dự kiến

### 2.1. `T-W3-02` — EduZ Profile v1

**Class/Interface mới hoặc bị sửa:**

| Thành phần | Loại | Trách nhiệm |
|---|---|---|
| `EduZProfileMapper` (`language-profile/application/mappers/eduz-profile.mapper.ts`) | Mapper thuần (không inject) | Chuyển `LanguageProfile` (domain entity) → payload v1: dựng `ability_estimate`, `skill_profiles` (object key `vocabulary`/`grammar`), `error_patterns` snake_case, `test_metadata`, `$schema`. Không gọi DB, không ném HTTP exception. |
| `EduZProfileResponseDto` (sửa) | DTO/Swagger | Khớp **đúng** payload v1, gồm `$schema` (map `schema` khi serialize), `ability_estimate`, `cefr_level`, `cefr_confidence`, `boundary_effect`, `skill_profiles` (object), `test_metadata`. |
| `ExportForEduZUseCase` (sửa) | Use Case | Nạp profile qua `PrismaLanguageProfileRepository`, gọi mapper, chỉ còn trách nhiệm orchestration + lỗi 404. |
| `formatCefrLabel(level)` (`src/shared/utils/cefr-label.util.ts`) | Hàm/value helper | `PRE_A1 → 'Pre-A1'`, `C1_PLUS → 'C1+'`, còn lại giữ nguyên. Dùng chung cho EduZ (`cefr_level`) và CSV (`CEFRLevel`). |
| `EDUZ_ITEM_BANK_VERSION` (`configuration.ts`) | Config | `item_bank_version` lấy từ config, mặc định `'1.0.0'`, env `EDUZ_ITEM_BANK_VERSION`. |

**Quy tắc dữ liệu đã chốt:**

- `skill_profiles.<skill>.cefr_estimate = null` — **trung thực** với Rasch 1PL (một $\theta$ chung, SRS 4.1) và `Q-D`: không suy ra CEFR theo từng kỹ năng khi chưa hiệu chỉnh đa chiều.
- `score_percent = Math.round(accuracyRate * 100)` (tính từ `correct_count / items_administered`, không lấy `scorePercent` cũ nếu lệch).
- `error_patterns` **snake_case**: `topic_tag`, `skill` (lowercase), `items_attempted`, `correct_count`, `accuracy_rate`, `severity`.
- `test_metadata`: `items_administered`, `test_duration_seconds` (từ `completedAt - startedAt` của phiên), `algorithm: 'CAT-Rasch-1PL'`, `theta_init`, `quadrature_points` (41), `prior: 'N(0,1)'`, `item_bank_version` (config), `stopping_reason`.
- `boundary_effect`, `cefr_confidence` ở **cấp cao nhất** (không còn bọc trong `overall`).
- **Bản ghi cũ (legacy) — map ở read-path, KHÔNG migration phá huỷ:** `EduZProfileMapper.mapSkillProfiles()` chấp nhận cả JSONB legacy dạng mảng `[{ skill, itemsAdministered, correctCount, accuracyRate }]` lẫn object map, rồi luôn xuất `skill_profiles` dạng **object key lowercase** + `cefr_estimate: null`. Bản ghi thiếu `test_duration_seconds`/`stopping_reason` được bù bằng dữ liệu phiên thi (`startedAt`, `completedAt`, `stoppingReason`) do `PrismaLanguageProfileRepository` nạp kèm, và `ComputeResultUseCase` làm giàu `test_metadata` (`theta_init`, `quadrature_points`, `prior`, `item_bank_version`) ngay khi tạo hồ sơ mới. **Lý do:** không đổi hình dạng cột `skillProfiles` trong DB, nên `get-session-result.use-case.ts` và mọi consumer nội bộ đang đọc dạng mảng vẫn chạy nguyên vẹn; tránh migration một chiều khó rollback trên dữ liệu thật.
- **Deep Audit đã xác nhận:** không có file migration backfill nào trong nhánh; toàn bộ tương thích ngược nằm ở mapper + repository + `ComputeResultUseCase` (xem Mục 7).

**Pattern & lý do:** **Mapper (DTO Assembler)** tách khỏi Use Case để hợp đồng tích hợp bên ngoài (EduZ) thay đổi độc lập với luồng nội bộ; **Open/Closed** — thêm version v2 cho KL chỉ cần thêm mapper mới + chọn theo `schemaVersion`, không sửa use case; **DIP** — config lấy qua `ConfigService`, không hardcode `'1.0.0'` trong code.

### 2.2. `T-W3-04` — Quyền truy cập hồ sơ & báo cáo

**Class/Interface mới hoặc bị sửa:**

| Thành phần | Loại | Trách nhiệm |
|---|---|---|
| `ProfileAccessGuard` (sửa) | Guard | `studentCode === 'me'` **chỉ** `UserRole.STUDENT`; role khác → `403`. MSSV không tồn tại → `404`. `STUDENT` truy cập MSSV của SV khác → `404` (không phải `403`) theo QĐ #32. GV/Admin hợp lệ → cho qua. |
| `ProfileAccessPolicy` (sửa) | Domain policy (hàm thuần) | Trả `decision.allowed` + `reason`; không ném exception, không đọc DB → test thuần, tái dùng cho endpoint khác. |
| `LatestProfileQuery` (`reporting/application/queries/latest-profile.query.ts`, mới) | Query option dùng chung | Hằng số/helper `orderBy: { completedAt: 'desc' }, distinct: ['studentId']` để 3 use case không lệch nhau. |
| `GenerateClassReportUseCase` (sửa) | Use Case | Áp `LatestProfileQuery` cho `distribution` (cả system-wide và khi lọc `examRoundId`). |
| `GetClassErrorPatternsUseCase` (sửa) | Use Case | Áp cùng query để "điểm yếu" tính trên đúng 1 hồ sơ/SV. |
| `ExportCsvUseCase` (sửa) | Use Case | Áp cùng query cho **cả** `type=distribution` và `type=profiles`; nhãn CEFR qua `formatCefrLabel`. |
| `ListReportExamRoundsUseCase` (mới) | Use Case | Thay `this.prisma.examRound.findMany()` trong `ReportingController`; controller không còn inject `PrismaService`. |
| `GetErrorPatternsUseCase` | **Xoá** | Dead code (không còn route/handler nào gọi; trùng chức năng `GetClassErrorPatternsUseCase`). |
| `ExamRoundIdPipe` / `ParseUUIDPipe` | Nest pipe | Validate `examRoundId` (query) và các `:id`/`:batchId`; UUID sai → `400`. |

**Guard đầu vào (đúng danh sách, tránh chồng Wave 2):**

- `GET /exam-rounds/:id/session/current` → `ParseUUIDPipe` trên `:id`.
- `ItemBankController`: `:id` → `ParseUUIDPipe`; `GET /items` cap `limit` vào `1..100` (mặc định 10).
- `TeacherReviewController`: `:batchId`, `:id` → `ParseUUIDPipe`.
- **Không** sửa `TestSessionController` (xem `Q-06e`).

**Pattern & lý do:** **Policy Object** tách quyết định khỏi cơ chế Guard (SRP, test không cần Nest); **Use Case extraction** khôi phục Dependency Rule của Clean Architecture (Controller → Use Case → Repository, không Controller → Prisma); **DRY có kiểm soát** — dùng chung một query descriptor thay vì copy `orderBy/distinct` ở 3 nơi (nguồn gốc lỗi "mỗi màn một kiểu").

### 2.3. `T-W3-05` BE — T2 near-duplicate sau khi sửa/duyệt

**Class/Interface mới hoặc bị sửa:**

| Thành phần | Loại | Trách nhiệm |
|---|---|---|
| `ItemDuplicateDetector` (`item-bank/domain/item-duplicate-detector.interface.ts`) | Interface (Port) | `findNearest(content, excludeItemId): Promise<{ id, score } \| null>` — Domain chỉ biết hợp đồng. |
| `PgTrgmDuplicateDetector` | Adapter (Postgres) | `SELECT id, similarity(content, $1) AS score ... ORDER BY score DESC LIMIT 1` (tái dùng đúng mẫu `check-near-duplicates.use-case.ts`). |
| `InMemoryTrigramDuplicateDetector` | Adapter fallback | Dùng `trigramSimilarity()` khi extension `pg_trgm` không khả dụng (R20). |
| `ItemCheckRecorder` (`item-bank/application/services/item-check-recorder.ts`) | Service | Ghi `ItemCheckResult` (`checkpoint: 'C1' \| 'C2'` theo enum Prisma `CheckPoint` — **không** dùng nhãn `'T2'`, `level: 'SOFT'`, `reasonCodes: ['DUPLICATE_NEAR_SUSPECT']`, `suspectedDuplicateId`) và trả `flags` đã refresh. |
| `EditItemUseCase` (sửa) | Use Case | Sau T1 (`contentFingerprint`): chạy T2. `score >= 0.85` → `422 DUPLICATE_AFTER_EDIT`; `0.65 <= score < 0.85` → cho lưu, ghi `ItemCheckResult` SOFT, trả `flags` mới trong response. **Trước khi ghi** phải `deleteMany` các bản ghi SOFT `DUPLICATE_NEAR_SUSPECT` cũ của item, để khi GV A sửa lại xuống dưới `0.65` thì cờ cảnh báo cũ biến mất thay vì tích luỹ. |
| `ReviewItemUseCase` (sửa, nhánh `APPROVE`) | Use Case | Chạy lại T1 + T2 trước khi duyệt. `>= 0.85` → `422 DUPLICATE_AFTER_EDIT`; `0.65..<0.85` → vẫn cho GV A duyệt, giữ `flags` SOFT. |

**Ngưỡng:** đọc bằng `readT2Thresholds()` (`T2_SOFT_THRESHOLD` / `T2_HARD_THRESHOLD`), mặc định `0.65` / `0.85` (`DG-04`). **Không** hardcode trong use case.

**Pattern & lý do:** **Strategy + Adapter** cho phép thay `pg_trgm` bằng fallback JS mà không sửa use case (đúng R20, đúng tinh thần "nếu không có `pg_trgm` thì tính T2 trong ứng dụng"); **Ports & Adapters** giữ Domain không import Prisma; điểm mở rộng sẵn cho **T3 semantic** (KL) chỉ cần thêm một `ItemDuplicateDetector` khác.

### 2.4. `T-W3-05` FE — Student & Teacher trung thực

| Thành phần | Thay đổi |
|---|---|
| `normalize.ts` | Bỏ fallback bịa: `0` (items/duration), `0.35` (SE), `[0, 0]` (CI), `'B1'` (CEFR), `'Cao'` (confidence), `'SE_REACHED'` (stopping reason), `'HIGH'`; trả `null`/`undefined` và để UI hiển thị **"Chưa có"**. |
| `ResultCard` | Không tự chọn `B1`/`Cao`/`0.35`; null → "Chưa có"; thanh CEFR chỉ đặt vị trí khi có level thật. |
| `ReviewView` | Xử lý `filteredEntries.length === 0` (empty state "Chưa có câu trả lời phù hợp bộ lọc") thay vì render bảng rỗng. |
| `ExamIntro` | Disable nút bắt đầu khi `!isOpen \|\| hasInProgressSession \|\| round.sessionStatus === 'COMPLETED'`, kèm lý do hiển thị. |
| `StudentProfileView` | Vẫn render card lịch sử khi `latest === null`; disable/guard "Gửi tư vấn học thuật" khi `!student.email`; bỏ "lộ trình khóa học" bịa, thay bằng CEFR & $\theta$ **thực tế** của hồ sơ mới nhất. |
| `ReportsView` | Bỏ "GHI CHÚ HỌC THUẬT" bịa; thay bằng ghi chú **khoảng $\theta$ theo SRS 4.6** (`< -2.0 → Pre-A1`, `-2.0..-1.0 → A1`, `-1.0..0.0 → A2`, `0.0..1.0 → B1`, `1.0..2.0 → B2`, `>= 2.0 → C1+`); nhãn CEFR tiếng Việt dùng chung một nguồn. |
| `item-list.tsx`, `item-detail.tsx`, `types.ts` | `CefrTarget` mở đủ **6 mức** `PRE_A1 .. C1_PLUS`; render qua `vi.cefrLevel`; filter GV loại `AI_REJECTED`. |
| i18n (`vi.ts`, reviews/confirms pages, `diff-viewer.tsx`) | Bỏ mã nội bộ lộ ra UI (`C-DIFF`, `REJECTED`, `SECOND_APPROVED`), thay bằng câu tiếng Việt nghiệp vụ; xoá copy legacy không còn dùng. |

**Pattern & lý do:** **Adapter/Boundary Mapper** (`normalize.ts`) là nơi duy nhất "dịch" payload BE → view model; component **không** tự bịa default (SRP + trung thực dữ liệu). `vi.cefrLevel` là **single source of truth** cho nhãn 6 mức, tránh mỗi màn format một kiểu.

### 2.5. Điểm mở rộng cho KL & rủi ro "khó update về sau"

- **EduZ schema v2:** chọn mapper theo `schemaVersion`; không sửa `ExportForEduZUseCase`. KL thêm `skill_profiles.<skill>.cefr_estimate` thật khi có hiệu chỉnh đa chiều.
- **T3 semantic duplicate:** thêm `SemanticDuplicateDetector` cài `ItemDuplicateDetector`; use case không đổi (ngưỡng T3 `0.90`, chỉ SOFT — `DG-04`).
- **`distinct: ['studentId']` của Prisma** sinh `DISTINCT ON` — đúng Postgres nhưng **không** portable sang DB khác; đã ghi nhận, chấp nhận vì SRS chốt PostgreSQL.
- **Nợ kỹ thuật có chủ đích:** `TestSessionController` chưa có `ParseUUIDPipe` (chờ Wave 2 merge) — ghi vào mục nợ đồng bộ, không để rơi.
- **Rủi ro tương thích ngược:** mapper phải chịu được **hai** hình dạng JSONB (`skills[]` legacy và `skillProfiles` object) và bản ghi thiếu `testMetadata`; phòng bằng `mapSkillProfiles()`/`mapErrorPatterns()` lọc phần tử không hợp lệ, fallback từ phiên thi cho `test_duration_seconds`/`stopping_reason`, và spec cho hồ sơ legacy.

---

## 3. Câu hỏi cần chốt & Quyết định

> Bảng dưới ghi lại **đầy đủ phương án đã cân nhắc** (kể cả phương án bị loại) để trả lời hội đồng (TC2.1/TC5). Riêng `Q-04` đã được **Phương & Đăng đồng thuận PA-A ngày `2026-12-10`** nên được ghi ở `DECISIONS_LOG.md` + Mục 7 của file này thay vì bảng phương án Student/Teacher; các hạng mục **Admin** vẫn chưa chốt nên chưa đưa vào bảng.

| # | Câu hỏi | Phương án đã đưa ra & đánh đổi (trade-off) | Quyết định | Lý do chọn | Ngày chốt | Đã nhắc ở báo cáo tuần nào |
|---|---|---|---|---|---|---|
| Q-05 | Hình dạng JSON trả cho EduZ: giữ `overall{}` + `skills[]` hiện tại, hay chuyển sang SRS VII v1? | **(PA-A)** Theo đúng SRS VII v1: `$schema`, `ability_estimate`, `cefr_level`/`cefr_confidence`/`boundary_effect` ở cấp cao nhất, `skill_profiles` là object, `test_metadata`. Phải viết mapper read-path + regenerate OpenAPI (không cần migration DB). **(PA-B)** Giữ payload hiện tại, chỉ thêm `$schema`. Rẻ hơn nhưng sai hợp đồng SRS, EduZ phải chuyển đổi. | **PA-A** | SRS VII là hợp đồng tích hợp M2M đã công bố; giữ payload cũ sẽ khiến F-07 không đạt nghiệm thu và phải sửa hai lần. | 2026-12-10 | `Tuan-13` (sẽ ghi) |
| Q-05b | `skill_profiles.<skill>.cefr_estimate` lấy gì khi hệ thống chỉ có **một** $\theta$ (Rasch 1PL)? | (a) `null` — trung thực với mô hình đơn chiều và `Q-D`. (b) Suy từ `score_percent` sang CEFR — lấp chỗ trống nhưng **bịa** ngưỡng không có trong SRS. (c) Bỏ hẳn field — lệch schema v1. | **(a) `null`** | Rasch 1PL không có $\theta$ theo kỹ năng; suy CEFR từ % đúng là ngụy biện đo lường, vi phạm TC1 (trung thực số liệu). | 2026-12-10 | `Tuan-13` |
| Q-05c | `test_metadata.item_bank_version` lấy từ đâu? | (a) Config, mặc định `'1.0.0'`. (b) Hardcode trong mapper. (c) Bỏ field. | **(a) Config** | Khi ngân hàng câu hỏi đổi phiên bản, chỉ cần đổi env; không sửa code, không lệch giữa các môi trường. | 2026-12-10 | `Tuan-13` |
| Q-05d | Bản ghi `language_profiles` cũ (JSONB `skills[]`, `schemaVersion` cũ) xử lý thế nào? | (a) Map ở **read-path** trong `EduZProfileMapper` (+ bù `test_metadata`/`stopping_reason` từ phiên thi), giữ nguyên cột `skillProfiles` trong DB. (b) Migration data-only đổi hẳn JSONB `skills[]` → object + đổi `schemaVersion`. (c) Chỉ map lazy trong use case, DB vẫn bẩn và consumer khác vẫn phải biết 2 định dạng. | **(a) — chốt lại sau Deep Audit** | Deep Audit phát hiện PA (b) là migration phá huỷ một chiều, làm `get-session-result.use-case.ts` (đọc mảng) vỡ nếu rollback. PA (a) cho payload v1 đúng SRS mà không đổi hình dạng dữ liệu, rollback chỉ cần revert code. | 2026-12-10 (điều chỉnh) | `Tuan-13` |
| Q-06a | Báo cáo đang đếm **mọi** hồ sơ, nên 1 SV thi 3 lần bị tính 3 suất trong Phân phối CEFR / Thống kê điểm yếu / CSV. Chọn cách nào? | (a) `orderBy: { completedAt: 'desc' }, distinct: ['studentId']` — 1 hồ sơ mới nhất/SV, áp **đồng nhất** cho `distribution` + `error-patterns` + CSV (`distribution` và `profiles`), cả system-wide lẫn khi lọc `examRoundId`. (b) Cửa sổ thời gian (chỉ N ngày gần nhất) — không đúng nghiệp vụ "năng lực hiện tại". (c) Giữ tất cả — số liệu sai lệch. | **(a)** | Khớp cách `GetSystemOverviewUseCase` đã làm (nguồn tham chiếu nội bộ); "năng lực hiện tại" của SV là hồ sơ mới nhất, không phải tổng số lần thi. | 2026-12-10 | `Tuan-13` |
| Q-06b | `ProfileAccessGuard`: SV xem MSSV của SV khác trả `403` hay `404`? `'me'` có cho GV/Admin dùng? | (a) Theo **QĐ #32**: `404` cho cả "không tồn tại" và "không có quyền"; `'me'` **chỉ** `STUDENT`, role khác `403`. (b) `403` cho SV khác (theo diễn giải cũ 15.4) — cho phép dò MSSV tồn tại. (c) Cho mọi role dùng `'me'` — GV không có `studentCode` nên vô nghĩa. | **(a)** | #32 đã chốt để chống dò MSSV tuần tự; `'me'` là định danh tự thân của SV, không phải đường tắt cho GV. | 2026-12-10 | `Tuan-13` |
| Q-06c | Sau khi GV A sửa, mức nào thì **chặn** và mức nào chỉ **cảnh báo**? | (a) `>= 0.85` chặn `422 DUPLICATE_AFTER_EDIT`; `0.65 .. < 0.85` cho lưu + ghi `ItemCheckResult` `SOFT` (`DUPLICATE_NEAR_SUSPECT`), vẫn cho GV A duyệt. (b) Chặn cả `>= 0.65` — quá tay, câu gần giống hợp lệ bị loại. (c) Chỉ cảnh báo, không chặn — trái BR-27. | **(a)** | Đúng `BR-27` + `R20` (mềm giữa hai ngưỡng, cứng ở ngưỡng cao) và `DG-04` (`0.65/0.85`). | 2026-12-10 | `Tuan-13` |
| Q-06d | UI Student/Teacher còn nhiều số liệu bịa (`0.35`, `'B1'`, `'Cao'`, ghi chú/lộ trình khóa học). Xử lý? | (a) Bỏ toàn bộ fallback bịa, null hiển thị **"Chưa có"**; ghi chú thay bằng khoảng $\theta$ SRS 4.6; lộ trình thay bằng CEFR & $\theta$ thực; đồng bộ nhãn 6 mức CEFR. (b) Giữ nguyên — màn hình "đầy đủ" hơn nhưng sai dữ liệu. | **(a)** | TC1/TC2.1: bịa số liệu trước hội đồng là rủi ro nghiệm thu trực tiếp; SRS 4.6 đã có bảng $\theta$→CEFR để dùng thật. | 2026-12-10 | `Tuan-13` |
| Q-06e | `TestSessionController` thiếu `ParseUUIDPipe`, có sửa trong Wave 3? | (a) **Không** sửa — Wave 2 `fix/` đang chạm file này, sửa song song sẽ conflict. (b) Sửa luôn cho đủ bộ. | **(a) — hoãn, ghi nợ** | Cách A ưu tiên nhánh độc lập, merge sạch; guard đầu vào vẫn phủ 3 controller còn lại nên rủi ro thấp. | 2026-12-10 | `Tuan-13` |
| Cách A | Wave 3 nên checkout từ `develop` hay xếp lên Wave 2 `fix/`? | (a) Nhánh độc lập từ `develop`, merge theo thứ tự Đăng kiểm soát. (b) Xếp lên `fix/uat-student-teacher-bugs` — giảm số nhánh nhưng phụ thuộc tiến độ review/merge của Wave 2. | **(a)** | Wave 2 đang chờ Phương review/merge; Wave 3 không được chặn. Cách A cũng cho phép revert độc lập nếu nghiệm thu lùi. | 2026-12-10 | `Tuan-13` |

### 3.1. Chi tiết đã chốt (để code không phải suy diễn lại)

**`T-W3-02` — payload v1 (thứ tự field theo SRS VII):**

```
$schema: "https://eduz.vn/schemas/language-profile/v1"
student_id, test_session_id, completed_at
ability_estimate: { theta, standard_error, confidence_interval_95 }
cefr_level, cefr_confidence ("high"|"medium"|"low"), boundary_effect
skill_profiles: { vocabulary: { score_percent, cefr_estimate: null, items_administered, correct_count }, grammar: {...} }
error_patterns: [ { topic_tag, skill, items_attempted, correct_count, accuracy_rate, severity } ]
ai_recommendations: string[]
test_metadata: { items_administered, test_duration_seconds, algorithm, theta_init, quadrature_points, prior, item_bank_version, stopping_reason }
```

- `cefr_level` xuất qua `formatCefrLabel()` → `'Pre-A1'`, `'C1+'`.
- `cefr_confidence` **lowercase** (`HIGH → "high"`).
- `score_percent` luôn là số nguyên `Math.round(accuracyRate * 100)`.

**`T-W3-04` — quy tắc reporting & guard:**

- 3 use case dùng chung `LatestProfileQuery`; `examRoundId` **và** danh sách `exam-rounds` validate UUID (`400` khi sai).
- CSV `distribution` và `profiles` phải cho **cùng một tập SV** với màn hình (không lệch do `distinct` chỉ áp một nhánh).
- `GetErrorPatternsUseCase` xoá khỏi `reporting.module.ts` + controller (không còn import).
- `GET /items` `limit > 100` → `100` (không ném lỗi, tránh vỡ UI cũ); `limit < 1` → `1`.
- Lỗi theo `ErrorCode.NOT_FOUND` / `FORBIDDEN`, message tiếng Việt như hiện hành.

**`T-W3-05` BE — hành vi chốt:**

- `EditItemUseCase`: T1 (hash + nguyên văn) chạy **trước** T2; T2 chỉ chạy khi T1 không trùng.
- `>= 0.85` → `UnprocessableEntityException({ code: DUPLICATE_AFTER_EDIT })`, **không** ghi DB.
- `0.65..<0.85` → lưu item + `ItemCheckResult` (`SOFT`), response `flags` chứa `{ level: 'SOFT', reasonCodes: ['DUPLICATE_NEAR_SUSPECT'], suspectedDuplicateId }`.
- `ItemCheckResult.checkpoint` lấy từ enum Prisma `CheckPoint` với giá trị **`C1`** hoặc **`C2`** (không có `'T2'`); T1/T2 chỉ là tên luật nghiệp vụ, không phải giá trị cột.
- Trước khi tạo cờ SOFT mới, `EditItemUseCase` `deleteMany` các bản ghi SOFT `DUPLICATE_NEAR_SUSPECT` cũ của item để cờ tự xoá khi câu được sửa xuống dưới `0.65` và không tích luỹ qua nhiều lần sửa.
- `ReviewItemUseCase(APPROVE)`: chạy lại T1 + T2 trên nội dung **hiện tại** của item; SOFT **không** chặn duyệt.
- Loại trừ khỏi tập so sánh: chính item, `REJECTED`, `AI_REJECTED` (khớp hành vi T1 hiện có).

**`T-W3-05` FE — hành vi chốt:** mọi giá trị thiếu hiển thị **"Chưa có"** (không `0`, không `'B1'`); nút hành động bị chặn phải có lý do hiển thị; nhãn CEFR luôn lấy từ `vi.cefrLevel` (6 mức); không còn chuỗi `C-DIFF`, `REJECTED`, `SECOND_APPROVED` trong UI.

---

## 4. Kế hoạch test

### 4.1. Unit test (bắt buộc cho **mọi** nhóm)

| Nhóm | Spec | Case chính |
|---|---|---|
| EduZ v1 | `export-for-eduz.use-case.spec.ts` (mở rộng) | Đủ 10 field cấp cao nhất; `$schema` đúng URL; `cefr_level` `PRE_A1 → 'Pre-A1'`, `C1_PLUS → 'C1+'`; `cefr_confidence` lowercase; `skill_profiles.cefr_estimate === null`; `score_percent = Math.round(0.685 * 100) = 69`; `test_duration_seconds` từ `completedAt - startedAt`; `item_bank_version` từ config (mặc định `'1.0.0'`, override env); `error_patterns` snake_case; profile không tồn tại → 404. |
| Bản ghi legacy | `export-for-eduz.use-case.spec.ts` | Hồ sơ legacy (`skills[]`, thiếu `testMetadata`) vẫn xuất payload v1 hợp lệ: `skill_profiles` là object, `cefr_estimate === null`, `test_duration_seconds`/`stopping_reason` bù từ phiên thi; mapper không ném lỗi với phần tử rác. **Không** cần test migration vì nhánh không tạo migration. |
| CEFR formatter | `cefr-label.util.spec.ts` (mới) | 6 mức + giá trị lạ (giữ nguyên, không ném lỗi). |
| Profile access | `profile-access.guard.spec.ts` (mở rộng) | `'me'` + `STUDENT` → OK; `'me'` + `TEACHER`/`ADMIN` → 403; MSSV không tồn tại → 404; `STUDENT` xem SV khác → **404** (không 403); GV xem SV → OK; thiếu `user` → 403. |
| Reporting | `generate-class-report.use-case.spec.ts`, `get-class-error-patterns.use-case.spec.ts`, `export-csv.use-case.spec.ts` | Prisma nhận đúng `{ orderBy: { completedAt: 'desc' }, distinct: ['studentId'] }`; system-wide **và** có `examRoundId`; CSV `distribution` và `profiles` cùng tập SV; nhãn CEFR qua formatter; `examRoundId` không tồn tại → 404. |
| Reporting controller | `reporting.controller.spec.ts` | Không còn `PrismaService`/`GetErrorPatternsUseCase`; `exam-rounds` gọi `ListReportExamRoundsUseCase`; `examRoundId` sai UUID → 400. |
| Guard đầu vào | `item-bank.controller.spec.ts`, `reporting.controller.spec.ts`, e2e `exam-round` | `:id`/`:batchId` sai UUID → 400; `limit=0`→1, `limit=500`→100, `limit` mặc định 10. |
| T2 BE | `teacher-review.spec.ts` (mở rộng), `duplicate-detector.spec.ts` (mới) | Sửa thành câu trùng ≥0.85 → 422 `DUPLICATE_AFTER_EDIT`, DB **không** đổi; 0.65..<0.85 → lưu OK + `ItemCheckResult` SOFT + `flags` có `DUPLICATE_NEAR_SUSPECT`; `APPROVE` khi ≥0.85 → 422; SOFT → duyệt được; `pg_trgm` lỗi/không có → fallback JS cho cùng kết quả; item `REJECTED`/`AI_REJECTED` không bị coi là trùng. |
| Student UX | `normalize.test.ts`, `result-card.test.tsx`, `review-view.test.tsx`, `exam-intro.test.tsx` | Payload thiếu `seFinal/ci95/cefrLevel/stoppingReason` → `null` và UI "Chưa có" (không `0.35`/`'B1'`/`'Cao'`); `filteredEntries = []` → empty state; nút Start disable khi `!isOpen`, `hasInProgressSession`, `sessionStatus === 'COMPLETED'`; mở khi đủ điều kiện. |
| Teacher UX | `student-profile-view.test.tsx`, `reports-view.test.tsx`, `item-list.test.tsx` | `latest === null` vẫn render lịch sử; `!student.email` → nút "Gửi tư vấn" disabled + lý do; không còn chuỗi "lộ trình khóa học" bịa; ghi chú hiển thị đúng khoảng $\theta$ (6 mốc, biên `-2.0`, `-1.0`, `0.0`, `1.0`, `2.0`); nhãn CEFR thống nhất 6 mức; filter GV không trả `AI_REJECTED`. |
| i18n | `diff-viewer.test.tsx`, `confirms-page.test.tsx` | Không render `C-DIFF`, `REJECTED`, `SECOND_APPROVED`; chuỗi mới lấy từ `vi.ts`; không còn key legacy mồ côi (`grep` sạch). |

### 4.2. Integration/API test

- `GET /api/v1/placement-profiles/:studentCode` với `EduZApiKeyGuard`: đúng key → 200 đúng schema v1; thiếu/sai key → 401 (giữ nguyên hành vi đã chốt 28/11).
- `GET /reports/distribution`, `/reports/error-patterns`, `/reports/export-csv?type=distribution|profiles` trên seed có **1 SV thi 2 lần**: cả 4 output chỉ tính 1 hồ sơ mới nhất.
- e2e `item-bank`: sửa câu DRAFT thành gần trùng → 422; sửa thành gần giống → 200 + `flags` SOFT; duyệt câu SOFT → 200.

### 4.3. Edge case đặc biệt

- SV có hồ sơ nhưng `completedAt` bằng nhau (2 phiên cùng giây) — `distinct` vẫn trả 1, không panic.
- `examRoundId` là chuỗi rỗng `''` (UI gửi lên) → coi như không lọc, không 400.
- Profile legacy thiếu `errorPatterns`/`aiRecommendations` → mảng rỗng, không `null`.
- `accuracyRate` là `0` (làm sai hết) → `score_percent = 0` **hợp lệ**, phân biệt với "Chưa có".
- `limit` là `NaN`/`abc` → mặc định 10.
- FE: token hết hạn giữa màn kết quả → không rơi vào fallback bịa.

---

## 5. Kế hoạch commit nguyên tử

Nhánh thực tế (Cách A, checkout từ `develop`, **chưa** push/PR trong đợt này):
`0.docs` → `docs/wave3-student-teacher-and-eduz-plan`; `backend` → `feat/w3-eduz-student-teacher-p1` (từ `develop@70a86c7`); `frontend` → `fix/w3-student-teacher-ui-i18n` (từ `develop@ff5f312`).

> Kế hoạch dưới đây giữ nguyên để đối chiếu; số commit thực tế nhiều hơn (BE 7, FE 5) vì phát sinh `e69b36d` (vá phát hiện Deep Audit) và `893d3f5` (sync OpenAPI sạch). Danh sách SHA thực tế nằm ở **Mục 7**.

### 5.1. Backend — 5 commit (kế hoạch)

| # | Commit | Nội dung | Phụ thuộc | Kiểm chứng |
|---|---|---|---|---|
| BE-1 | `feat(language-profile): align EduZ JSON v1 schema and shared CEFR formatter` | `EduZProfileMapper`, `ExportForEduZUseCase`, `EduZProfileResponseDto`, `cefr-label.util.ts`, config `EDUZ_ITEM_BANK_VERSION`, map legacy ở read-path + làm giàu `test_metadata` tại `ComputeResultUseCase`, test | — | `npm run typecheck`, `npm run lint`, `npx vitest run language-profile` |
| BE-2 | `feat(language-profile): enforce profile access decisions (#32, 'me' for STUDENT)` | `ProfileAccessGuard`, `ProfileAccessPolicy`, test | — | `npx vitest run profile-access` |
| BE-3 | `fix(reporting): use latest profile per student and extract report rounds use case` | `LatestProfileQuery`, 3 use case, `ListReportExamRoundsUseCase`, xoá `GetErrorPatternsUseCase`, UUID validate `examRoundId`, CSV dùng `formatCefrLabel`, test | BE-1 (formatter) | `npx vitest run reporting` |
| BE-4 | `fix(api): validate UUID params and cap item list limit` | `ParseUUIDPipe` cho `exam-round :id/session/current`, `ItemBankController :id` + `limit 1..100`, `TeacherReviewController :batchId/:id`, test | — | `npx vitest run item-bank exam-round` |
| BE-5 | `feat(item-bank): T2 near-duplicate check on edit and approve` | `ItemDuplicateDetector` + 2 adapter, `ItemCheckRecorder`, `EditItemUseCase`, `ReviewItemUseCase`, test | BE-4 (spec ổn định) | `npx vitest run teacher-review duplicate-detector`; sau cùng `npm run build` + regenerate `backend/openapi.json` |

### 5.2. Frontend — 4 commit (kế hoạch)

| # | Commit | Nội dung | Phụ thuộc | Kiểm chứng |
|---|---|---|---|---|
| FE-1 | `chore(api): sync Wave 3 OpenAPI and regenerate client types` | Copy `backend/openapi.json` → `frontend/openapi.json`, `npm run gen:api` → `src/lib/api/schema.d.ts`; không sửa tay type | BE-1..BE-5 | `npm run typecheck`, `git diff --stat` chỉ `openapi.json` + `schema.d.ts` |
| FE-2 | `fix(student): honest empty states, exam start guards, and no fabricated results` | `ReviewView`, `ExamIntro`, `ResultCard`, `normalize.ts`, test | FE-1 | `npm run test -- result exam`, `npm run typecheck` |
| FE-3 | `fix(teacher): honest profile and report content with six CEFR levels` | `StudentProfileView`, `ReportsView`, `item-list.tsx`, `item-detail.tsx`, `types.ts`, `vi.cefrLevel`, test | FE-1 | `npm run test -- reports items`, `npm run lint` |
| FE-4 | `chore(i18n): remove internal codes and legacy copy from teacher review screens` | `reviews/[batchId]/page.tsx`, `confirms/page.tsx`, `confirms/[batchId]/page.tsx`, `diff-viewer.tsx`, `messages/vi.ts`, test | FE-2, FE-3 (tránh sửa cùng file 2 lần) | `npm run test -- diff-viewer confirms`, `grep -R "C-DIFF\|SECOND_APPROVED" src/app src/components src/features` sạch |

**Nguyên tắc:** mỗi commit phải **build/test xanh độc lập**; không commit file `dist/`, `.env`, `appsettings.json`; không trộn thay đổi Admin-only; không sửa `TestSessionController`.

---

## 6. Nợ đồng bộ tài liệu & trạng thái

**Nợ đồng bộ (ghi nhận, chưa xử lý trong Wave 3):**

- `TestSessionController` chưa có `ParseUUIDPipe` (chờ Wave 2 merge) — cần bổ sung ngay sau khi Wave 2 vào `develop`.
- `docs-repo/tracking/` là bản sao; sau khi merge cần chép lại `feature-plans/wave3-student-teacher-and-eduz.md` + mục Wave 3 của `DECISIONS_LOG.md`.
- Nếu payload EduZ v1 đổi lần nữa, phải cập nhật đồng thời SRS VII (Markdown + DOCX) và `openapi.json` cả hai repo.
- **SRS `.docx` chưa đồng bộ** nội dung EduZ v1 (`skill_profiles` object, `test_metadata` mới, `cefr_level` viết hoa `Pre-A1`/`C1+`) — để Wave 4 (`T-W4-01`) xử lý cùng lúc với các mục `.docx` khác, tránh sửa bản Final hai lần.
- Definition of Done của đợt: cập nhật `tracking/AI_USAGE_LOG.md` và mục "Thay đổi thiết kế & lý do" của `Tuan-13`.

---

## 7. Kết quả thực thi & kiểm chứng (2026-12-10)

> Số liệu dưới đây lấy từ lần chạy cuối trên máy Đăng ở 2 nhánh độc lập. **Chưa push, chưa mở PR, chưa có người thứ hai review diff** — vì vậy mọi mục "đã xong" ở đây chỉ mang nghĩa *đã code + đã tự kiểm chứng*, không phải đã nghiệm thu.

### 7.1. Backend — `feat/w3-eduz-student-teacher-p1` (7 commit, base `develop@70a86c7`)

| # | Commit | Nội dung |
|---|---|---|
| 1 | `1f44633` | `feat(language-profile): align EduZ export to SRS Schema v1` — `EduZProfileMapper`, `cefr-label.util.ts`, config `EDUZ_ITEM_BANK_VERSION`, DTO v1 |
| 2 | `7ea01d5` | `fix(language-profile): enforce Decision #32 and me-for-STUDENT guard` |
| 3 | `2b9d64e` | `fix(reporting): dedupe latest profile and format PRE_A1 CSV` — `LatestProfileQuery`, `ListReportExamRoundsUseCase`, xoá `GetErrorPatternsUseCase` |
| 4 | `5c9e1f6` | `fix(validation): add UUID pipes and cap item list limit` |
| 5 | `b739165` | `feat(item-bank): T2 near-duplicate check on teacher edit and approve` |
| 6 | `e69b36d` | `fix(wave3): resolve OpenAPI extra model, env config, and T2 flag cleanup` — vá phát hiện Deep Audit (OpenAPI thừa model, `test_metadata` enrichment, `deleteMany` cờ SOFT cũ) |
| 7 | `1d8dbd4` | `chore(auth): remove unused JWT_REFRESH_EXPIRES_IN config (Q-04 [KL])` — dọn biến thừa theo đồng thuận `Q-04` (Phương & Đăng, `2026-12-10`) + bổ sung `configuration.spec.ts` |

**Kiểm chứng đã chạy:** `format:check` PASS · `lint` **0 error** (7 warning tồn tại từ trước, không phát sinh mới) · `typecheck` PASS · `build` PASS · **116 file / 710 test PASS** · OpenAPI regenerate: **0 `$ref` treo**, 85 schema.

### 7.2. Frontend — `fix/w3-student-teacher-ui-i18n` (5 commit, base `develop@ff5f312`)

| # | Commit | Nội dung |
|---|---|---|
| 1 | `7ca5cf6` | `chore(api): sync OpenAPI spec and schema types from Wave 3 BE` |
| 2 | `2014814` | `fix(exam,result): remove fake fallbacks, guard start, fix wrong tab` |
| 3 | `1627eb6` | `fix(reports,items): fix history gate, remove fake copy, align CEFR` |
| 4 | `c8b79e5` | `fix(i18n): clean internal codes and legacy copy in Teacher UI` |
| 5 | `893d3f5` | `fix(wave3): sync clean BE OpenAPI and resolve audit edge cases` — đồng bộ lại `openapi.json` byte-identical với BE `b9312c1`, xử lý ca biên Deep Audit, giữ `cefr_estimate: string \| null` |

**Kiểm chứng đã chạy:** `format:check` PASS · `lint` **0 error** (2 warning font ở layout tồn tại từ trước) · `typecheck` PASS · `build` PASS · **51 file / 362 test PASS** · `openapi.json` **byte-identical** với bản BE `b9312c1`.

### 7.3. Deep Audit (Neon) & các mục đã vá

Deep Audit đối chiếu diff BE/FE với SRS VII + `schema.prisma` và phát hiện 3 điểm, đều đã vá trong `e69b36d`/`893d3f5`:

1. **`skill_profiles` & dữ liệu legacy:** không dùng migration phá huỷ; chuyển sang map read-path ở `EduZProfileMapper` + bù `test_duration_seconds`/`stopping_reason` từ phiên thi, giữ `get-session-result.use-case.ts` đọc mảng nguyên vẹn.
2. **`ItemCheckResult.checkpoint`:** dùng `'C1' | 'C2'` theo enum `CheckPoint`, không dùng nhãn `'T2'`; thêm `deleteMany` cờ SOFT cũ trước khi ghi cờ mới để cờ tự xoá khi sửa xuống dưới `0.65`.
3. **OpenAPI:** loại model thừa và đồng bộ lại spec FE byte-identical; `cefr_estimate` giữ `string | null`.

### 7.4. Việc còn lại (chưa làm)

- **Push 2 nhánh + mở PR** vào `develop` để Phương review chéo (đợt này chưa push theo yêu cầu).
- **Review diff bởi người thứ hai:** chưa có; mọi số test ở trên là tự chạy, chưa được ai xác nhận độc lập.
- **Chạy thử UI/API cục bộ** trên dữ liệu thật (Docker + seed) trước khi tạo PR.
- **Đồng bộ SRS `.docx`** (Wave 4 — `T-W4-01`).
- **`Tuan-13.md`** mục "Thay đổi thiết kế & lý do" chưa viết.

---

## 8. Trạng thái

- [x] Đang lên kế hoạch (Mục 1–2 đã điền, câu hỏi mở của phần Student/Teacher/EduZ đã được Đăng chốt ngày 2026-12-10)
- [x] Đang code — BE 7 commit + FE 5 commit (Mục 7.1, 7.2)
- [x] Test pass (tự chạy): BE 710/710, FE 362/362; `format:check`/`lint`/`typecheck`/`build` PASS
- [x] Deep Audit (Neon) + vá xong 3 phát hiện (Mục 7.3)
- [x] `Q-04` đồng thuận Phương & Đăng — dọn `JWT_REFRESH_EXPIRES_IN` (`backend@1d8dbd4`)
- [ ] Push + mở PR cho Phương review chéo
- [ ] Review diff / chạy thử UI-API bởi người thứ hai
- [x] Đã ghi `tracking/AI_USAGE_LOG.md` (dòng phiên `2026-12-10`)
- [ ] Đồng bộ SRS `.docx` cho EduZ v1 (Wave 4 — `T-W4-01`)
- [ ] Đã nhắc trong `tracking/weekly-log/Tuan-13.md` (bắt buộc — Mục 3 có 10 quyết định)
