# Kế hoạch triển khai: Hồ sơ năng lực & API xuất EduZ (`F-06`, `F-07`)

- Slug: `f06-f07-language-profile-api`
- F-ID (SRS Mục IX): **F-06** (Language Profile v1: `ability_estimate`, `skill_profiles`, `error_patterns`, `test_metadata`) & **F-07** (Profile API Endpoint + EduZ M2M Export)
- Phạm vi: ☑ Tiểu luận (TL)  ☐ Đặc tả Khóa luận (KL) — đối chiếu bảng "Must-Have TL vs Spec KL", SRS Mục XIV (`Language Profile v2` và `EduZ Webhook Push` thuộc `[KL]`)
- Ngày tạo kế hoạch: `2026-12-11` *(bổ sung tài liệu truy vết nền cho `F-06` & `F-07`, liên kết với đợt đồng bộ Wave 3 `tracking/feature-plans/wave3-student-teacher-and-eduz.md` và `p0-critical-fixes-hardening.md`)*
- Người phụ trách: Đăng
- Tuần thực hiện (link): `tracking/weekly-log/Tuan-03.md` → `tracking/weekly-log/Tuan-13.md`

## 1. Tham chiếu bắt buộc

- SRS: Mục **IV.6–4.7** (Mapping $\theta \to \text{CEFR}$, `CEFRConfidence`, `boundary_effect`), Mục **VI / 6.2** (`language_profiles`), Mục **VII** (Language Competency Profile JSON Schema v1), Mục **IX** (`F-06`, `F-07`), Mục **X** (`GET /api/v1/placement-profiles/:studentCode`, `.../history`, `.../eduz-export`), Mục **XV / 15.4** (`ProfileAccessGuard`, `EduzApiKeyGuard`).
- Class Diagram liên quan: `LanguageProfile` (`aggregate root`, `exportForEduZ()`), `AbilityEstimate`, `SkillProfile`, `ErrorPattern`, `TestMetadata` (`Mo_ta_So_do_Lop_ClassDiagram.md` Mục 2.6–2.8, 8).
- Interface/pattern có sẵn cần tuân theo:
  - Lưu trữ lai (Quyết định `#18`): $\theta$, `standardError`, `confidenceInterval95`, `cefrLevel`, `cefrConfidence`, `boundaryEffect` lưu cột phẳng; `skillProfiles`, `errorPatterns`, `testMetadata` lưu JSONB.
  - Pure Mapper (`EduZProfileMapper.buildEduZProfileV1`) tách khỏi repository/controller để dễ mở rộng lên Schema v2 ở `[KL]` (Open/Closed Principle).
- Tiêu chí rubric bị ảnh hưởng: TC2.1 (OOP & khớp SRS VII), TC2.4 (bảo mật M2M & chống dò MSSV QĐ #32), TC2.5 (test contract & edge case).

## 2. Thiết kế OOP dự kiến & Hiện thực đã kiểm chứng

- Class/Module thực tế:
  - `backend/src/modules/test-session/application/use-cases/compute-result.use-case.ts` (`ComputeResultUseCase`: tính `cefrLevel`, `cefrConfidence` theo `CAT_SE_THRESHOLD=0.45` / `CAT_SE_MEDIUM_THRESHOLD=0.60`, `boundaryEffect`, `skillProfiles`, `errorPatterns`, `testMetadata` với `thetaInit`, `quadraturePoints`, `prior`, `itemBankVersion` và tạo `language_profiles`).
  - `backend/src/modules/language-profile/`:
    - Domain: `LanguageProfileEntity` (`domain/entities/language-profile.entity.ts`), `ProfileAccessPolicy` (`domain/policies/profile-access.policy.ts`).
    - Application: `GetProfileUseCase`, `GetStudentHistoryUseCase`, `ExportForEduZUseCase`, `EduZProfileMapper` (`application/mappers/eduz-profile.mapper.ts`).
    - Infrastructure: `PrismaLanguageProfileRepository`, `PrismaProfileTargetLookup`.
    - Presentation: `LanguageProfileController`, `ProfileAccessGuard`, `EduzApiKeyGuard`, `profile-response.dto.ts`.
  - Shared utility: `backend/src/shared/utils/cefr-label.util.ts` (`formatCefrLabel()`: `PRE_A1` → `'Pre-A1'`, `C1_PLUS` → `'C1+'`) và `error-pattern-skill.util.ts`.
- Điểm mở rộng cho KL: Thêm `buildEduZProfileV2` trên `LanguageProfileEntity`/`EduZProfileMapper` cho `F-13` (Writing score, learning path) và đẩy bất đồng bộ qua `BullMQ` cho `F-14` mà không phá hợp đồng v1.
- Rủi ro đã phòng tránh:
  - Dò MSSV tuần tự qua `/placement-profiles/:studentCode` → `ProfileAccessGuard` trả `404` thống nhất cho cả MSSV không tồn tại lẫn SV xem MSSV của SV khác (QĐ `#32`), và chỉ cho `STUDENT` dùng `:studentCode = 'me'` (role khác `403`).
  - Lộ secret EduZ mặc định → `EduzApiKeyGuard` xóa fallback, fail-closed `503` (chưa cấu hình `EDUZ_API_KEY`) / `401` (sai hoặc thiếu header `X-Eduz-API-Key`, so sánh `timingSafeEqual` — `Q-02`).

## 3. Câu hỏi cần chốt & Quyết định

| # | Câu hỏi | Phương án đã đưa ra & đánh đổi (trade-off) | Quyết định | Lý do chọn | Ngày chốt | Đã nhắc ở báo cáo tuần nào |
|---|---|---|---|---|---|---|
| 1 | Kiểu lưu `LanguageProfile` (`#18`)? | (A) Toàn bộ JSONB. (B) Bảng con chuẩn hóa hoàn toàn. (C) Lai cột phẳng + JSONB. | **C (`#18`)** | Phục vụ lọc/đếm nhanh `cefr_level` cho báo cáo và xuất nguyên khối JSON v1. | 2026-09-30 | `Tuan-03.md` |
| 2 | Ngưỡng `CEFRConfidence.MEDIUM` sau khi nâng `HIGH` lên `< 0.45` (`C-4`)? | (A) Giữ `< 0.50`. (B) Nâng lên `< 0.60` qua `ConfigService` (`CAT_SE_MEDIUM_THRESHOLD`). | **B (`C-4`)** | Bảo toàn độ rộng dải `MEDIUM` là `0.15` (`[0.45, 0.60)`). | 2026-12-09 | `Tuan-13.md` |
| 3 | Chuẩn hóa `EduzApiKeyGuard` (`Q-02`) & payload EduZ Schema v1 (`Q-05`)? | `Q-02`: PA-A fail-closed `503`/`401` bỏ fallback. `Q-05`: PA-A chuẩn hóa `$schema`, `ability_estimate`, `skill_profiles` (`cefr_estimate: null`), `test_metadata`, `PRE_A1` → `'Pre-A1'`, backfill read-path cho bản ghi legacy. | **PA-A (`Q-02`, `Q-05`)** | An toàn bảo mật khi thiếu key và khớp 100% hợp đồng SRS VII. | 2026-12-10 | `Tuan-13.md` |

## 4. Kế hoạch test & Kiểm chứng thực tế

- Unit test đã có:
  - `backend/src/modules/test-session/application/use-cases/compute-result.use-case.spec.ts`
  - `backend/src/modules/language-profile/application/use-cases/export-for-eduz.use-case.spec.ts`
  - `backend/src/modules/language-profile/application/use-cases/get-profile.use-case.spec.ts`
  - `backend/src/modules/language-profile/application/use-cases/get-student-history.use-case.spec.ts`
  - `backend/src/modules/language-profile/presentation/guards/eduz-api-key.guard.spec.ts`
  - `backend/src/modules/language-profile/presentation/guards/profile-access.guard.spec.ts`
  - `backend/src/shared/utils/cefr-label.util.spec.ts`
- Edge cases: `EDUZ_API_KEY` trống → `503`; header sai → `401`; SV truy cập `'me'` → `200`, GV/Admin truy cập `'me'` → `403`; SV truy cập MSSV khác hoặc không tồn tại → `404`; bản ghi legacy `skills[]` xuất sang object có `cefr_estimate: null`; `PRE_A1` xuất `'Pre-A1'`.

## 5. Trạng thái

- [x] Đã hoàn thiện thiết kế & đồng bộ SRS VII, Class Diagram, OpenAPI
- [x] Đã triển khai & harden đầy đủ `language-profile` và `ComputeResultUseCase`
- [x] Test pass (nằm trong bộ `738/738` unit tests BE trên `develop`)
- [x] Đã merge — PR `backend#24` (`59f5e41`), `backend#25` (`1d8ece4`)
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` và `tracking/weekly-log/Tuan-13.md`
