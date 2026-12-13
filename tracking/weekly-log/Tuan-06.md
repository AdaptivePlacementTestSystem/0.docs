# Tuần 6 (21/10 – 27/10) — ghi đến hết 25/10

> Phạm vi: chỉ ghi việc từ 22/10 trở đi. Việc 19–21/10 (đồng bộ code với thiết kế v3, #122) đã nằm trong `Tuan-05.md`, không tính lại.

## Thành viên tham gia & vai trò tuần này
- Phương: rà soát `schema.prisma` với SRS trên PostgreSQL thật; dọn bộ tài liệu thành `docs-repo/` (#123, 24/10).
- Đăng: gói cập nhật repo `20261024_1408PM_CapNhat` (migration `init`, đổi tên biến CAT, test Outlier Early Stop). *Người phụ trách suy ra từ nội dung báo cáo 24/10 (bản báo cáo gọi "bạn Phượng" là người phản biện); cần thành viên xác nhận.*
- (Điền chính thức phân công backend/frontend/CI-CD nếu cần.)

## Công việc đã hoàn thành
- [x] 2026-10-21: vẽ **Component Diagram** và **Deployment Diagram** (UML tiếng Việt) kèm bản mô tả: `TLCN_Component_Deployment.drawio`, `TLCN_ComponentDiagram.png`, `TLCN_DeploymentDiagram.png`, `MO_TA_COMPONENT_VA_DEPLOYMENT_DIAGRAM.md` (nay ở `docs-repo/design/component-deployment/`). Xóa được một khoản nợ đồng bộ của Tuần 5 ("Component/Deployment diagram chưa làm"). Lưu ý: topology staging là thiết kế chưa chạy thật; điểm chưa khớp mã ghi ở mục 5 file mô tả.
- [x] 2026-10-23: kiểm `schema.prisma` trên PostgreSQL 16 tạm: `prisma validate` đạt, tạo toàn bộ bảng, `seed.ts` chạy được; `tsc` đạt ở thời điểm đó. Phát hiện `custom_migrations.sql` còn `'APPROVED'` (lỗi enum) và thiếu 5 ràng buộc/chỉ mục so với SRS.
- [x] 2026-10-23: sửa `custom_migrations.sql` (FINAL_APPROVED, `idx_items_content_hash`, `ck_exam_round_window`, `ck_exam_round_duration`, `ck_batch_assignment_days`, `uq_session_round_student`), `seed.ts` chạy lặp không tạo trùng, `.env.example` bỏ biến cũ (institution, timeout) và thêm `SEED_*_PASSWORD`; kiểm lại: chạy migration 2 lần và seed 2 lần đều đạt.
- [x] 2026-10-24: dọn bộ tài liệu (#123): 97 file chuyển (50 vào `_ARCHIVE_20261024`, 47 vào cấu trúc mới của `docs-repo/`); cập nhật `CLAUDE.md`, `docs-repo/{INDEX,README,CLAUDE}.md`, SRS 15.1.
- [x] 2026-10-24: gói cập nhật repo (báo cáo `20261024_TONG_HOP_...md`): migration `prisma/migrations/20261024000000_init` (522 dòng, gồm cả ràng buộc tùy chỉnh), đổi `CAT_BOUNDARY_*` → `CAT_OUTLIER_THETA_*` + thêm `CAT_ITEM_B_MIN/MAX`, thêm 3 test Outlier Early Stop. Kết quả build/test (vitest BE 10/10, FE 34/34, `next build` 28 route) là **số tự báo cáo, chưa chạy lại**.
- [ ] Áp gói cập nhật vào `backend/backend` thật (chưa có `migrations/` và `CAT_OUTLIER_*` ở đó).
- [ ] Ghi `DECISIONS_LOG` (#124–#127) và bổ sung `AI_USAGE_LOG` cho 23–24/10.

## Đối chiếu với khối lượng cam kết (Bước 3 / `tracking/COMMITMENT_BASELINE.md`)
- `COMMITMENT_BASELINE.md` **vẫn ⬜ CHƯA KÝ**. Theo `PROJECT_STATUS_REPORT_Tuan-05.docx`, hạn thống nhất phạm vi và nộp lên website là trước cuối Tuần 11 (đổi so với mốc Tuần 6 trong tài liệu cũ; `COMMITMENT_BASELINE.md` và `CLAUDE.md` vẫn ghi Tuần 6 — cần đồng bộ).
- % hoàn thành tuần so với kế hoạch: **N/A** (chưa ký cam kết nên chưa đo được).

## Vướng mắc / rủi ro phát sinh
- Phạm vi tăng nhiều (tài khoản, kỳ thi, sinh và duyệt đề AI) chưa được GVHD xác nhận (Q-11).
- Gói cập nhật 24/10 chưa áp vào repo thật; `package.json` BE/FE trong gói vẫn `file:../../packages/shared-types` trong khi báo cáo nói đúng là `../` — phụ thuộc cấu trúc repo đích, chưa chốt.
- 4 quyết định trong báo cáo 24/10 chưa được người dùng xác nhận và chưa ghi `DECISIONS_LOG` (xem dưới).
- `custom_migrations.sql` nay trùng nội dung với migration `init`: có hai nguồn sự thật, dễ lệch.
- Gói cập nhật chứa `.env` (có `JWT_SECRET`); không nên chia sẻ.
- Chưa có CI; kết quả build/test chưa được kiểm độc lập.
- Nợ đồng bộ: SRS dòng 515 (ghi chú "chưa có trong schema.prisma"), `Mo_ta_So_do_Lop_ClassDiagram.md` dòng 492 ("chưa chạy prisma generate/migrate").
- Chưa `git init` ở `backend/`, `frontend/`.

## Thay đổi thiết kế & lý do
> Các mục sau do phiên AI đề xuất/chốt ngày 24/10, **chờ thành viên xác nhận trước khi ghi `DECISIONS_LOG`** (dự kiến #124–#127).
- **Đổi tên biến cấu hình CAT:** `CAT_BOUNDARY_BMIN/BMAX` → `CAT_OUTLIER_THETA_MIN/MAX` (ngưỡng θ của Outlier Early Stop); thêm `CAT_ITEM_B_MIN/MAX` = −4/+4 (khoảng `irt_b` hợp lệ, DC-34). Lý do: tránh nhầm θ với b. Mã còn alias cũ `boundaryBMin/BMax`.
- **`ItemReviewEvent`:** `batch_id`, `actor_id` NOT NULL; `item_id`, `package_id` nullable (hành động cấp lô/gói như CONFIRM_ALL, REASSIGN, EXTEND, FORCE_SEND không gắn một câu).
- **Hoãn `exposure_rate`, `p_value`, `item_fit_mnsq`** ở bảng `items` sang Khóa luận (tránh cột chết; TL chưa có calibration động).
- **Gộp `custom_migrations.sql` vào migration `init`** để một bước `prisma migrate deploy` tạo đủ ràng buộc.

## Cập nhật AI Usage Log tuần này?
- [ ] Chưa: `AI_USAGE_LOG.md` mới có lượt 24/10 (dọn tài liệu); còn thiếu lượt rà soát schema/sửa migration 23/10 và lượt gói cập nhật 24/10.
- Tóm tắt phạm vi AI hỗ trợ: Claude Code kiểm schema trên DB thật, sửa `custom_migrations.sql`/`seed.ts`/`.env.example`, rà báo cáo cập nhật 24/10. **Thành viên phải tự kiểm:** chạy lại `npm install`, `tsc`, `vitest`, `prisma migrate deploy` trên máy mình.

## Kế hoạch tuần tiếp theo
- Xác nhận 4 quyết định trên, ghi `DECISIONS_LOG` #124–#127 và `AI_USAGE_LOG`.
- Chốt đường dẫn `@apt/shared-types` theo cấu trúc repo đích; áp gói cập nhật vào repo thật và chạy lại build/test; bỏ `.env` khỏi gói.
- Quyết định giữ hay bỏ `custom_migrations.sql`; sửa SRS dòng 515 và mô tả lớp dòng 492.
- Trình phạm vi cho GVHD và chuẩn bị ký `COMMITMENT_BASELINE.md`; đồng bộ mốc hạn G1 giữa `CLAUDE.md`, `COMMITMENT_BASELINE.md` và PSR.
- Viết lại `item-bank` theo plan; bắt đầu `exam-round` và `auth` mới.

## Xác nhận
- Sinh viên: _____________ Ngày: _______
- GVHD (chữ ký/email xác nhận): _____________ Ngày: _______
