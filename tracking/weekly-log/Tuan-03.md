# Tuần 3 (30/09 – 06/10)

## Thành viên tham gia & vai trò tuần này
- (điền tên thành viên phụ trách Prisma schema / thiết kế dữ liệu)

## Công việc đã hoàn thành
- [x] Đối chiếu Class Diagram `Trang-1` ↔ SRS v2.6 ↔ 6 hạng mục "khi code thật"; phát hiện 3 mâu thuẫn (Institution M:N, `times_used`, `student_id` UUID vs `VARCHAR(50)`).
- [x] Chốt 4 quyết định qua `AskUserQuestion` (`DECISIONS_LOG.md` #15–#18) và duyệt 14 mặc định A1–A14.
- [x] Soạn `Tuan3/KE_HOACH_PRISMA_SCHEMA_VA_6_HANG_MUC.md` + `Tuan3/TRACKING_PRISMA_SCHEMA_VA_6_HANG_MUC.md`; tạo `feature-plans/prisma-schema.md`.
- [x] Sửa `TLCN.drawio.xml` trang `Trang-1`: nhãn đầu `Institution` của cạnh `Institution—User` từ `1..*` → `1` (backup: `Tuan3/_BACKUP_20260930_TLCN.drawio_ORIGINAL.xml`); cập nhật `Mo_ta_So_do_Lop_ClassDiagram.md` (II.1, II.4, bảng VII).
- [x] 2026-10-02: khởi tạo repo `docs` (git, devkit, hook, cây thư mục) và đưa tài liệu bền lên repo; kế hoạch tạo repo `feature-plans/ke-hoach-tao-repo.md`; kế hoạch AI LLM gateway `feature-plans/ai-llm-gateway.md` (Quyết định #34–#40).
- [x] 2026-10-05: phân tích CLOTH + CEFR-J, chạy lọc cứng offline (script v1→v2), lưu `D:\TLCN\_data\` ngoài repo (Quyết định #41–#47).
- [ ] Thi công schema/migration/test (Phase 2–6 của kế hoạch Tuan3) — **chờ G6 (git init + scaffold monorepo)**.

## Đối chiếu với khối lượng cam kết (Bước 3 / `tracking/COMMITMENT_BASELINE.md`)
- Chưa áp dụng — `COMMITMENT_BASELINE.md` chưa ký (hạn trước Tuần 6, gate G1).

## Vướng mắc / rủi ro phát sinh
- G6: repo `docs` đã `git init` (2026-10-02, 2 commit); `backend/` và `frontend/` **chưa** `git init` — chưa có lịch sử commit cho code (ảnh hưởng TC2.4, gate G8).
- Câu hỏi mở Q1–Q6 (xem `feature-plans/prisma-schema.md` Mục 3), đặc biệt Q3 (SRS gọi "Gauss–Hermite" nhưng mô tả lưới đều bước 0.2) cần đối chiếu SRS/GVHD.
- Cần người xuất lại PNG diagram sau khi sửa `TLCN.drawio.xml` (Q1).

## Thay đổi thiết kế & lý do
- **2026-09-30 — `Institution—User` từ nhiều-nhiều → 1—1..\* (Quyết định #15).** RBAC SRS 15.4 cần so sánh `institution_id`; `LanguageProfile.institutionId`/`ClassReport.institutionId` đã có trên sơ đồ nên `User` không thể thiếu. Hiện thực: `users.institution_id` + `test_sessions.institution_id` + `language_profiles.institution_id` (composite FK ép nhất quán).
- **2026-09-30 — `times_used` giữ ở DB, tăng ở ghi nhận câu trả lời, không ở `select-next-item` (#16).** GET `/next-item` có thể gọi lặp (SRS 15.5) nên tăng ở đây sẽ đếm trùng; UNIQUE(session_id,item_id) làm cập nhật idempotent.
- **2026-09-30 — `User` → `users` + `student_profiles`/`teacher_profiles` (#17); `LanguageProfile` lưu lai cột + JSONB (#18).**
- **Đề xuất SRS v2.7 (chưa sửa `.docx`, chờ nhóm quyết định):** (1) `test_sessions.student_id` từ `VARCHAR(50)` → UUID FK `users.id`; mã SV ở `student_profiles.student_code`, xuất JSON EduZ qua Mapper; (2) thêm `institution_id` vào `test_sessions`; (3) bỏ `calibrated`, `exposure_rate`, `p_value`, `item_fit_mnsq` khỏi Mục 6.2 theo họp GVHD 18/09, định nghĩa `times_used` = số lượt được trả lời; (4) SRS 6.1 dùng `calibrated=false` làm marker item fallback → cần thay marker khác (Q2); (5) Mục 4.3 làm rõ "Gaussian–Hermite" vs lưới đều (Q3); (6) `WRITING` trong enum `Skill` là dự phòng KL.
- **2026-10-01 — Nguồn dữ liệu Item Bank (#19–#21, #25–#26):** chọn phương án P3 (khung CEFR-J + sinh theo nhãn + gán nhãn nhiều phía); Tiểu luận thuần học thuật; thêm lại `calibrated`; 1 GV + nhóm tự gán nhãn (chưa có GV nào); cho phép gửi CLOTH tới API ngoài (rủi ro chấp nhận có ý thức). Chi tiết `Tuan3/KE_HOACH_BO_DU_LIEU_ITEM_BANK.md`, `Tuan3/PHUONG_AN_GAN_NHAN_CEFR_A2_B1_P3.md`.
- **2026-10-01 — Phản hồi kế hoạch Prisma (#22–#24, #27):** `institution_id` nullable cho ADMIN (sửa một phần #15), enum `Skill` bỏ WRITING, API dùng MSSV, đăng nhập SSO bằng mail SV qua Google/Microsoft (lệch SRS F-01), giữ composite FK. **Đề xuất SRS v2.7 bổ sung:** SSO thay EduZ SSO; SRS 15.4 mâu thuẫn 6.2 về `student_id`; `calibrated` khôi phục.
- **2026-10-01 (tiếp) — #28–#30:** SSO với danh sách import sẵn theo email (cần UC "Import danh sách người dùng"); bằng chứng gán nhãn lưu bảng riêng; chạy gán nhãn cả A1–B2; 1 file schema Prisma. **Đề xuất SRS v2.7 bổ sung:** UC import người dùng; bảng `item_label_evidence`.
- **2026-10-01 (chốt mặc định, #31–#33):** duyệt kế hoạch Item Bank và các mặc định D2/D4/D5/D7/D8/D9, DL2; Q6 = 404; `LOCAL` chỉ cho ADMIN seed. Còn blocker: chưa có GV, G6, giấy phép CLOTH.
- **2026-10-02 — Hạ tầng repo & dev-kit (#34–#38):** tách repo backend/frontend/docs (khác khuyến nghị AI là monorepo); cây thư mục repo `docs` theo loại tài liệu; dev-kit git hook + ruleset chặn push sai chuẩn; chỉ đưa tài liệu bền lên repo public, `DECISIONS_LOG`/`weekly-log`/`feature-plans` chỉ lưu máy; riêng `AI_USAGE_LOG.md` được đưa lên repo để hội đồng đối chiếu lịch sử commit (sửa một phần #37).
- **2026-10-02 — Lớp gọi AI có dự phòng & luồng sinh đề (#39–#40):** AI gateway có dự phòng khi Gemini hết token; chỉ câu AI sinh phải qua GV duyệt, bộ đề có sẵn và đề import đi thẳng APPROVED. Chi tiết `feature-plans/ai-llm-gateway.md`.
- **2026-10-05 — Xử lý dữ liệu Item Bank (#41–#47):** chỉ dùng 170 dòng ngữ pháp CEFR-J có nhãn; ký hiệu chỗ trống `____`; luật lọc cứng CLOTH v2 (cho phép nhiều chỗ trống, đáp án nhiều từ); chủ điểm Grammar sinh từ CEFR-J; ~86 hạt giống CLOTH (tham số cấu hình, cần kiểm lại sau lô pilot); kết quả lọc lưu ngoài repo vì CLOTH cấm phân phối lại; `items` chỉ chứa câu đích + đệm duyệt.

## Cập nhật AI Usage Log tuần này?
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md`.
- Tóm tắt (cả tuần, 9 phiên 30/09–05/10): Claude Code đối chiếu diagram/SRS, soạn kế hoạch + tracking Prisma, sửa 1 nhãn cạnh trong `TLCN.drawio.xml`, cập nhật mô tả Class Diagram, tạo feature-plan và weekly-log. Người dùng tự kiểm chứng: schema Prisma chưa chạy `prisma validate`; composite FK chưa thử.

## Kế hoạch tuần tiếp theo
- Thực hiện G6 (git init + scaffold monorepo) rồi Phase 2–6 của kế hoạch Tuan3.
- Đối chiếu Q3 với SRS/GVHD trước khi viết `compute-eap.use-case.spec.ts`.
- Tìm nguồn bộ đề CEFR chuẩn (Quyết định #14).

## Xác nhận
- Sinh viên: _____________ Ngày: _______
- GVHD (chữ ký/email xác nhận): _____________ Ngày: _______
