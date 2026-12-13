# Kế hoạch triển khai: Prisma schema (PostgreSQL) từ Class Diagram + 6 hạng mục

- Slug: `prisma-schema`
- F-ID: nền tảng dữ liệu cho F-01/F-02/F-03/F-04/F-05/F-06/F-09 (Nhóm G7 của `Tuan2/KE_HOACH_CAU_TRUC_DU_AN.md`)
- Phạm vi: ☑ Tiểu luận (TL)  ☐ Đặc tả Khóa luận (KL) — `WRITING`, `irt_a`, `irt_c` chỉ là chỗ dành sẵn
- Ngày tạo kế hoạch: 2026-09-30
- Người phụ trách: (điền tên)
- Tuần thực hiện: `tracking/weekly-log/Tuan-03.md`
- Kế hoạch đầy đủ + tracking task: `Tuan3/KE_HOACH_PRISMA_SCHEMA_VA_6_HANG_MUC.md`, `Tuan3/TRACKING_PRISMA_SCHEMA_VA_6_HANG_MUC.md`

## 1. Tham chiếu bắt buộc

- SRS v2.6: Mục 4.3–4.4 (EAP, Top-5), 6.2 (Items schema), VIII (dual-write), 15.4 (RBAC), 15.5 (State Machine), XVI (multi-tenant)
- Class Diagram: trang `Trang-1` của `TLCN.drawio.xml` (đã sửa `Institution 1—1..* User` ngày 2026-09-30); mô tả `0.docs/Mo_ta_So_do_Lop_ClassDiagram.md`
- Pattern có sẵn: Clean Architecture, Repository interface ở `domain/`, Prisma chỉ ở `infrastructure/` (Quyết định #12, #13)
- Rubric: TC2.1 (thiết kế dữ liệu, lý do thay đổi), TC2.4 (chất lượng mã), TC2.5 (test tích hợp trên DB thật)

## 2. Thiết kế OOP dự kiến

- Mới: `PrismaService`/`PrismaModule` (`src/shared/prisma/`); `IItemRepository.findForCAT`; `ISessionResponseRepository.recordAnswer`; `IProfileTargetLookup`; `ProfileAccessPolicy` (thuần) + `ProfileAccessGuard` + `EduZApiKeyGuard`
- Pattern: Repository + DI; Policy (Open/Closed) tách khỏi Guard; Mapper ở `infrastructure` (users + profile → entity)
- Điểm mở rộng KL: thêm cột (`calibrated`, `exposure_rate`…) bằng migration cộng thêm; tách bảng con `skill_profiles/error_patterns` nếu cần thống kê; `institution_id` cho Item nếu multi-tenant thật
- Rủi ro "khó update về sau": drift của partial index (kiểm ở P3.9); composite FK bị Prisma từ chối (dừng hỏi); `times_used` bị tăng sai chỗ → luôn qua `recordAnswer`

## 3. Câu hỏi cần chốt & Quyết định

| # | Câu hỏi | Phương án & đánh đổi | Quyết định | Lý do chọn | Ngày chốt | Đã nhắc ở báo cáo tuần |
|---|---|---|---|---|---|---|
| 1 | Institution–User | (A) FK 1-N (B) bảng nối M:N (C) cả hai | A (`DECISIONS_LOG` #15) | Guard 1 phép so sánh; khớp SRS XVI | 2026-09-30 | Tuần 3 |
| 2 | `times_used` | (A) DB-only, tăng ở submit-response (B) tăng ở select-next-item (C) bỏ | A (#16) | `select-next-item` không có tác dụng phụ; idempotent nhờ UNIQUE | 2026-09-30 | Tuần 3 |
| 3 | Kế thừa `User` | (A) users + profiles (B) 1 bảng nullable | A (#17) | Đúng diagram, không cột NULL thừa | 2026-09-30 | Tuần 3 |
| 4 | Value object của `LanguageProfile` | (A) JSONB (B) bảng con (C) lai | C (#18) | ClassReport cần cột `cefr_level`; phần còn lại xuất nguyên khối | 2026-09-30 | Tuần 3 |
| 5 | Mặc định A1–A14 (Mục 3.2 kế hoạch Tuan3) | Xem bảng trong kế hoạch | **Duyệt nguyên trạng** ("cho phép, thực hiện đi", 2026-09-30) | — | 2026-09-30 | Tuần 3 |

**Câu hỏi mở (chưa chốt, Agent không tự trả lời):** Q2 marker item fallback thay `calibrated` · Q3 Gauss–Hermite vs lưới đều · Q4 vô hiệu hóa `Explanation` khi sửa Item · Q5 `:studentId` UUID hay mã SV · Q6 403/404 · Q1 ai xuất lại PNG diagram.

## 4. Kế hoạch test

- Unit: `ProfileAccessPolicy` (≥ 9 test theo bảng 8.2), Guard (mock lookup), `compute-eap.use-case.spec.ts` (cây Mục 8.5, giá trị chuẩn tính độc lập)
- Integration (DB `apt_test`, Postgres thật): FK tenant, `findForCAT` + `EXPLAIN`, `times_used` idempotent (kể cả song song), CHECK/UNIQUE/CASCADE, UNIQUE `explanations.item_id`
- Edge case: double-submit, item DRAFT không lọt vào CAT, TEACHER khác trường, M2M chỉ `GET`

## 5. Trạng thái

- [x] Đang lên kế hoạch (Mục 1–2 đã điền; câu hỏi #1–#5 đã chốt; Q1–Q6 còn mở, chỉ chặn task tương ứng)
- [ ] Đang code — **bị chặn ở P0.2: chưa có git repo/`apps/backend` (G6)**
- [ ] Test pass
- [ ] Đã merge — commit/PR:
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` (phiên 2026-09-30)
- [x] Đã nhắc trong `tracking/weekly-log/Tuan-03.md`
