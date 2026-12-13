# Tuần 5 (14/10 – 20/10) — ghi đến hết 18/10

## Thành viên tham gia & vai trò tuần này
- Đăng: chốt quyết định kỹ thuật (`Update/20261016_BAN_CHOT_QUYET_DINH_...md`), cập nhật SRS v3.0, UC spec, Class Diagram (đang vẽ lại).
- Phương: rà soát chéo, trả lời 13 điểm mâu thuẫn, chốt tên lô seed và `ItemBatch.name`, cập nhật `CLAUDE.md` và `COMMITMENT_BASELINE.md`.
- (Điền chính thức tên thành viên và phân công backend/frontend/CI-CD.)

## Công việc đã hoàn thành
- [x] 2026-10-14: kế hoạch sinh và duyệt đề AI (`Tuan5/KE_HOACH_SINH_VA_DUYET_DE_AI.md`, DC-27…DC-45, Quyết định #102–#113); đồng bộ SRS, UC, schema, màn hình (#114 — AI diễn giải SV chấp nhận đề xuất mặc định).
- [x] 2026-10-15: `Update/` — đặc tả UC v3.0, UC Diagram, Class Diagram thu nhỏ, `KE_HOACH_CAU_TRUC_DU_AN.md`, SRS v3.0.
- [x] 2026-10-16: rà soát độ khớp giữa `Update/`, `Tuan5/`, `schema.prisma`, `docs-repo/` → `Update/PHAN_TICH_RA_SOAT_UPDATE_VA_GIAI_PHAP_ITEMBATCH_ITEMPACKAGE.md` (Mục 1–12).
- [x] 2026-10-16: bản chốt quyết định (`Update/20261016_BAN_CHOT_QUYET_DINH_...md`); ghi Quyết định #115–#117.
- [x] 2026-10-16: sửa `schema.prisma` (bỏ `Item.source`, `ItemBatchSource`, `Item.batchId` NOT NULL, `ItemBatch.name`, `requestedCount` nullable) và `prisma/seed.ts` (lô seed); `prisma validate` đạt. **Chưa** `prisma generate`/migrate, **chưa** build.
- [x] 2026-10-16: bổ sung 14 bảng đặc tả UC còn thiếu (`Update/20261016_MoHinhHoaYeuCau.docx`, 30 bảng); sửa SRS, plan, danh sách màn hình, `ClassDiagram.puml/.mmd`, `Mo_ta_So_do_Lop_ClassDiagram.md`; đổi mã UCGV11–13 → UCADM15–17 ở các file còn lại; áp dụng `CLAUDE.md` (C1–C18 theo hiện trạng).
- [x] 2026-10-16: `TLCN.drawio.xml` `Trang-1` (bản đầy đủ 47 class) sửa theo schema mới, đặt ở `Update/`; bản thu nhỏ cũ backup ở `Update/_BACKUP_20261016/`.
- [x] 2026-10-16: `TLCN.drawio.xml` Trang-1 chuyển sang bản gọn (~41 lớp: bản 28 lớp của Đăng + nhóm lô/gói/duyệt + service), xuất lại PNG; đặt ở gốc, `Update/`, `docs-repo/design/`.
- [x] 2026-10-17 (đồng đội): chuẩn hóa route theo tiền tố role (#118) và viết `Tuan5/20261017_MO_TA_LUONG_ROLE_VA_MAN_HINH_CHI_TIET_CHO_AI_AGENT.md`; cập nhật `DANH_SACH_MAN_HINH_THEO_ROLE.md`.
- [x] 2026-10-18: xem xét nhận xét đồng đội về danh sách màn hình (11 điểm: chấp nhận 9, bác 2) → sửa `DANH_SACH_MAN_HINH_THEO_ROLE.md`, ghi #119; người dùng chốt P25-1, P18-1, P18-2 (#120) và quy tắc "đến hạn mọi GV phải hoàn thành" (#121); cập nhật SRS (API export), UCADM13, UCADM14, UCADM17.
- [x] 2026-10-16: commit `badf8fd` (đã push) và `58c9786` (chưa push) trên nhánh `docs/dong-bo-dac-ta-v3-tuan-05` của repo docs; cài draw.io CLI để xuất PNG.
- [ ] Đăng xem lại bố cục bản gọn trong draw.io; quyết định có tách 2 trang không.
- [ ] Mã backend/frontend theo mô hình mới (`item-bank` còn `ItemSource`/`MANUAL`/`APPROVED`) — chưa bắt đầu.

## Đối chiếu với khối lượng cam kết (Bước 3 / `tracking/COMMITMENT_BASELINE.md`)
- `COMMITMENT_BASELINE.md` **vẫn ⬜ CHƯA KÝ**. Đã thêm 3 dòng phạm vi mới (F-18…F-28) và ghi rõ chờ GVHD xác nhận phạm vi tăng (Q-11). Hạn gate G1 là hết Tuần 6 (≈ 21–27/10/2026). Chưa điền KPI, tên thành viên, GVHD, ngày bắt đầu.
- % hoàn thành tuần so với kế hoạch: **N/A** (chưa đo; phần lớn tuần là thiết kế và đồng bộ tài liệu, chưa có mã theo mô hình mới).

## Vướng mắc / rủi ro phát sinh
- Phạm vi tăng nhiều (tài khoản, kỳ thi, sinh và duyệt đề AI) so với bản cam kết ban đầu; cần GVHD xác nhận trước G1.
- Trang `Phương` trong `TLCN.drawio.xml` còn mô hình cũ (`Institution`, `ItemSource`); ảnh PNG chưa xuất lại.
- Đã chốt 18/10: đến hạn mọi GV phải hoàn thành, không có luồng xử lý "câu tồn đọng" riêng (hai đề xuất cũ về lô FINAL_CHECKED quay về IN_REVIEW và Admin loại câu REJECTED đã gỡ).
- Q-7…Q-12 của SRS còn mở (ngưỡng, bản quyền ngân hàng tham chiếu, mô hình embedding, `pg_trgm`, phạm vi tăng, test CAT với `irt_b` ∈ [−4, +4]).
- Chưa `git init` ở `backend/`, `frontend/`; `docs-repo/`: commit `58c9786` chưa push và các thay đổi 18/10 (SRS, UC docx, `AI_USAGE_LOG`) chưa commit; chưa mở PR.
- P18-3: route S04 theo `roundId` nhưng API theo `sessionId`; UC spec UCSV04–07 chưa có tiền tố `/student` — chưa thống nhất.

## Thay đổi thiết kế & lý do
- **#115 (16/10):** bỏ `Item.source`; nguồn ở `ItemBatch.source` (`ItemBatchSource`); `Item.batchId` bắt buộc; lô seed theo bộ nguồn (CEFR-J, CLOTH, GV tự soạn) phân biệt bằng `ItemBatch.name`. Lý do: chuẩn hóa 3NF, câu seed không mồ côi, truy vết bản quyền.
- **#116 (16/10):** `ItemPackage` tạo lúc giao việc (OPEN → SENT → DONE); route theo `[packageId]`; `/admin/item-batches/[id]/assign`, `/final-check`; `/admin/exam-rounds/[id]/import`; GV có `/teacher/item-bank` (chỉ xem).
- **#117 (16/10):** thông báo chỉ email + Hộp việc; bổ sung `FORCE_SEND` (phần xử lý câu chưa xử lý sau hạn đã bị #121 thay).
- **#118 (17/10, đồng đội):** route chuẩn theo tiền tố role `/student`, `/teacher`, `/admin`.
- **#119 (18/10):** áp dụng 9/11 điểm nhận xét về màn hình (menu Teacher 4 mục, S20–S23 sang Admin, ẩn nút quản trị ở S08 với GV, Gỡ SV chỉ khi "Chưa thi", file mẫu, Ép gửi theo gói, Giao lại, tự khôi phục phiên, tên GV A); bác xuất kết quả kỳ thi và gửi lại email hàng loạt lúc đó.
- **#120 (18/10):** Admin không làm GV A/B; chỉ giữ gửi lại mật khẩu tạm từng tài khoản; thêm xuất kết quả kỳ thi ở S22 (đồng bộ, theo bộ lọc hoặc dòng được tick, CSV và Excel).
- **#121 (18/10):** đến hạn mọi GV phải hoàn thành, gỡ luồng "câu tồn đọng"; giữ chỉnh hạn, giao lại, ép gửi gói làm dự phòng (diễn giải của AI, chờ xác nhận).

- **#122 (20/10):** chọn mô hình C cho kiểu dùng chung: gói `packages/shared-types` (enum + `ErrorCode` + `ApiError`), DTO sinh từ OpenAPI, nối bằng `file:`; xóa `frontend/src/lib/enums.ts`; đổi `ACTIVE_SESSION_EXISTS` → `SESSION_IN_PROGRESS` (kèm `details.sessionId`). Q2 là diễn giải của AI, chờ xác nhận.
- **21/10:** đồng đội cập nhật mã BE/FE; rà soát thấy lệch (login so mật khẩu thô, bắt đầu phiên tự gán kỳ, hạn phiên theo `startedAt`, CRUD câu hỏi, `institution`), đã áp dụng lại các sửa lần 1 (xem `feature-plans/dong-bo-code-voi-thiet-ke-v3.md` mục 6). Cần xác nhận với đồng đội việc gỡ CRUD.

## Cập nhật AI Usage Log tuần này?
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` cho các lượt 16/10 và 18/10.
- Tóm tắt phạm vi AI hỗ trợ: Claude Code rà soát, soạn 14 bảng UC, sửa schema/seed/SRS/plan/màn hình/Class Diagram text/CLAUDE.md. **Thành viên phải tự kiểm:** mở Word (SRS, UC), draw.io, chạy `prisma generate`/migrate, đối chiếu các điểm "đề xuất" với SRS.

## Nợ đồng bộ tài liệu
- `TLCN-Trang-1.drawio.png` chưa xuất lại; `TLCN.drawio.xml` đã sửa `Trang-1` nhưng chưa tách 2 trang; `AdaptivePlacementTest.xml` (bản `Update/`) còn UC đã bỏ (UCADM02/03/07, UCGV03/05/06/10) và thiếu mã UC ở nhiều tên; ảnh UC JPG lỗi thời.
- Sequence Diagram (`Tuan2/SD_03`, `SD_04` còn lazy, `SD_09–SD_12`) chưa cập nhật theo gói tạo lúc giao việc, thông báo email.
- Mô tả giao diện `Tuan4/` (3 file mô tả màn hình/prompt UI) đã đổi route và mã UC; còn route cũ ở các file kế hoạch FE khác (`KE_HOACH_TRIEN_KHAI_FRONTEND.md`, `KIEN_THUC_KIEN_TRUC_HE_THONG.md`) và trong mã `frontend/`.
- UCSV01/UCSV08 trích BR-05/BR-06 lệch nghĩa so với SRS; UC spec chưa có bảng đặc tả cho `FORCE_SEND` riêng (nằm trong UCADM13).
- `SRS` Mục XII (lộ trình) và Component/Deployment diagram chưa làm.
- Mã backend/frontend đã đồng bộ phần mâu thuẫn với schema v3.0 (19/10, `feature-plans/dong-bo-code-voi-thiet-ke-v3.md`); còn nợ các module mới (exam-round, user-import, user-admin, mail, item-generation, llm-gateway), route `/admin`, đổi/quên mật khẩu, Hộp việc GV, FE bắt đầu phiên chưa gửi `examRoundId`, thư mục thừa `frontend/frontend/`.
- Gói `@apt/shared-types` mới nối bằng `file:`: Docker build FE/BE chưa sửa (context phải ở gốc repo), chưa có script build gốc (`feature-plans/shared-types.md` mục 5).

## Kế hoạch tuần tiếp theo
- **Ưu tiên 1:** chốt cam kết với GVHD và ký `COMMITMENT_BASELINE.md` (G1).
- Đăng xem lại Class Diagram bản gọn; xác nhận `ItemBatch.name`; xác nhận việc giữ `FORCE_SEND` sau #121.
- Đồng bộ UC spec UCSV04–07 với route `/student/...` (P18-3); mở PR cho nhánh `docs/dong-bo-dac-ta-v3-tuan-05` để thành viên còn lại review.
- `prisma generate` + migration (lô seed, `batch_id` NOT NULL); viết lại `item-bank` theo plan; bắt đầu `exam-round`, `auth` mới.

## Xác nhận
- Sinh viên: _____________ Ngày: _______
- GVHD (chữ ký/email xác nhận): _____________ Ngày: _______
