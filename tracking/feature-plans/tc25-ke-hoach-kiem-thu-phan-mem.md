# Feature Plan: Hồ sơ Kiểm thử phần mềm (Rubric TC2.5)

- **Slug:** `tc25-ke-hoach-kiem-thu-phan-mem`
- **Ngày chốt v3:** 2026-11-28
- **Nguồn sự thật duy nhất (Single Source of Truth):** Toàn bộ kế hoạch chi tiết bản v3 (đã tiếp thu đủ 13 điểm P0–P2 đối chiếu hệ thống thật & Rubric V2-1 từ `20261128_DANH_GIA_KE_HOACH_KIEM_THU_TC25_V2_DOI_CHIEU_HE_THONG.md`) nằm tại:
  - [`docs-repo/drafts/20261128_KE_HOACH_TRIEN_KHAI_KIEM_THU_TC25.md`](../../../docs-repo/drafts/20261128_KE_HOACH_TRIEN_KHAI_KIEM_THU_TC25.md) *(sẽ chuyển thành `0.docs/testing/KE_HOACH_KIEM_THU_TLCN.md` ở B3)*

> File này giữ vai trò chỉ mục trong `0.docs/tracking/feature-plans/` để tránh duy trì 2 bản kế hoạch trùng lặp gây lệch nội dung giữa hai thành viên.

## Tóm tắt trạng thái các bước (B1 → B7)

| Bước | Nội dung chính | Trạng thái |
|---|---|---|
| **B1** | Chốt Combo (YAML → Excel thuần `openpyxl` + GitHub Issues tập trung `0.docs` → `DEFECT_LOG.md`), chốt P0 CAT Engine ($\Delta\text{SE} < 0.01$ 3 câu, bỏ MLE fallback), hợp đồng M2M 401, phân công Phương/Đăng | ✅ Đã chốt (28/11) |
| **B2** | Dựng `0.docs/testing/` (`README.md`, `cases/_schema.yaml`, `build_testcases_xlsx.py`, `export_defect_log.py`) & `0.docs/.github/ISSUE_TEMPLATE/defect.yml` | ✅ Hoàn thành (28/11) |
| **B3** | Lập bảng `F-ID → AC-ID` (**22 chức năng TL**, gồm `F-10` AI Question Tagging), viết `KE_HOACH_KIEM_THU_TLCN.md` & 6 file YAML (73 TC) + chạy `build_testcases_xlsx.py --strict` | ✅ Hoàn thành (28/11) |
| **B4** | Merge 3 nhánh (`feat/admin-exam-rounds`, `feat/admin-ai-review`, `feat/teacher-item-review`), sửa CAT/EduZ guard, bật `prisma migrate deploy` + `test:e2e` trên CI BE, chạy NFR p95 + Pilot Smoke Test | ⬜ Chưa làm |
| **B5** | Bù Line Coverage ≥ 70% cho toàn bộ module core BE & FE (exclude `src/mocks/**`), viết lại & mở rộng 4–5 E2E Playwright chạy DB thật | ⬜ Chưa làm |
| **B6** | Chạy ~65–70 TC thật, quản lý Defect + Regression trên `0.docs`, chạy full regression CI cuối, xuất `TLCN_TestCases.xlsx` & `DEFECT_LOG.md` | ⬜ Chưa làm |
| **B7** | Đồng bộ `TRACKING.md`, `evidence-checklist.md`, `AI_USAGE_LOG.md`, `weekly-log` và slide TC3 | ⬜ Chưa làm |
