# Tuần 4 (07/10 – 13/10)

## Thành viên tham gia & vai trò tuần này
- (điền tên thành viên phụ trách Backend / Frontend / CI-CD; kế hoạch Frontend và CI/CD đang để trống cột "Người phụ trách")

## Công việc đã hoàn thành
- [x] 2026-10-07: rà soát backend scaffold (`D:\TLCN\backend`) so với SRS v2.6/Class Diagram/Rubric → `Tuan4/KE_HOACH_RA_SOAT_VA_HOAN_THIEN_BACKEND.md` + tracking (55 phát hiện, 10 mức Nghiêm trọng, 87 task). **Chưa tái hiện bằng lệnh/test** — mọi phát hiện đến từ đọc mã.
- [x] 2026-10-07: kế hoạch Frontend → `Tuan4/KE_HOACH_TRIEN_KHAI_FRONTEND.md` + tracking (89 task); tạo `feature-plans/frontend-ui.md`; chốt Mục 3 (Quyết định #48–#56).
- [x] 2026-10-07: scaffold `D:\TLCN\frontend` (Next 16.4, shadcn, Vitest, Playwright) — FE0–FE1 hoàn thành (14/89 task, 16%); Quyết định #57. Chưa `git init`.
- [x] 2026-10-08: đối chiếu báo cáo BE/FE, chốt các điểm mâu thuẫn (Quyết định #58–#64); `Tuan4/20261008_TONG_HOP_BE_FE_DE_NHAN_XET.md`.
- [x] 2026-10-09: điểm tối ưu/điểm chặn còn lại (`Tuan4/20261009_DIEM_TOI_UU_DIEM_CHAN_CON_LAI_VA_GIAI_PHAP.md`); kế hoạch CI/CD + triển khai (`Tuan4/KE_HOACH_CI_CD_VA_TRIEN_KHAI.md` + tracking, 70 task); script tạo Google Form khảo sát (`Tuan4/KHAO_SAT_TaoGoogleForm.gs`).
- [ ] Backend: **0/87 task** (đang chờ P0.1 — bạn duyệt Mục 3.3 của kế hoạch; xem `TRACKING_RA_SOAT_VA_HOAN_THIEN_BACKEND.md`).
- [ ] CI/CD: **0/70 task** (chờ CD0.1 và CD0.2 — hỏi GVHD).
- [ ] Khảo sát người dùng: script đã viết nhưng **chưa chạy trên Google, chưa có phiếu nào** (TC1 hiện 0).

## Đối chiếu với khối lượng cam kết (Bước 3 / `tracking/COMMITMENT_BASELINE.md`)
- **Chưa áp dụng được — `COMMITMENT_BASELINE.md` vẫn ⬜ CHƯA KÝ.** Đã vào Tuần 4/12; hạn gate G1 là hết Tuần 6 (còn khoảng 2–3 tuần). Chưa chốt: tên 2 thành viên, GVHD, ngày bắt đầu, mục tiêu số cho 5 KPI, phân công/% khối lượng.
- Tuần này phần lớn là lập kế hoạch/thiết kế; chưa có dòng code backend nào được sửa theo kế hoạch rà soát.

## Vướng mắc / rủi ro phát sinh
- **Gate G1 (COMMITMENT_BASELINE) chưa ký** — rủi ro nghiêm trọng nhất; cần thành viên + GVHD điền và ký trước hết Tuần 6.
- `backend/` và `frontend/` chưa `git init` → chưa có lịch sử commit của code (TC2.4: tuần có commit; gate G8).
- Báo cáo tuần: cần xác nhận GVHD cho Tuần 1–4 (gate G2); hiện các file đều trống mục Xác nhận.
- Hai mâu thuẫn với SRS v2.6/Class Diagram đã chốt, cần hỏi GVHD: #59/#60 (giải thích AI sinh lúc sinh câu hỏi, lệch thiết kế lazy), #55 → #59 (đổi qua lại ExamRound).
- Hạ tầng staging (server 2 GB) và giới hạn dịch vụ bên thứ ba cho CI/CD **chưa xác minh trên tài khoản của nhóm**.

## Thay đổi thiết kế & lý do
- **2026-10-07 — Frontend (#48–#57):** repo FE riêng `D:\TLCN\frontend`, npm (#12 pnpm workspaces coi là bị #34 thay thế một phần); Next App Router + Tailwind/shadcn + TanStack Query; token qua BFF cookie httpOnly (#50); kiểu API sinh từ Swagger/OpenAPI (#51); BE phải trả `expiresAt` và có API tìm phiên dở (#52); cắt UCADM02/03/07, UCGV10 khỏi TL (#53); FE bắt đầu Tuần 5 với mock MSW (#54); từ chối câu hỏi không lưu lý do (#56); tắt `cacheComponents`/`partialPrefetching` (#57).
- **2026-10-07 — #55 (ExamRound, phản hồi đúng/sai giữa bài) lệch SRS v2.6 UCSV03 (thi kín).** Sau đó **bị hủy bởi #59 (2026-10-08)**. Ghi lại cả hai để thấy lý do đổi: #55 cho GV bật/tắt theo đợt; #59 cắt hẳn ExamRound, SV luôn xem review sau khi `COMPLETED`. *Cần hỏi GVHD ảnh hưởng tới User Study.*
- **2026-10-08 — Backend (#58, #61–#64):** `POST /sessions` khi đã có phiên dở → 409 kèm `sessionId` (#58); bổ sung các task FE cần vào tập tối thiểu BE tới G1 (#61); duyệt mặc định ★ cho Q1–Q14 (Q3 = argon2, Q4 = Lua CAS…) (#62); GV chỉ nhân bản, không sửa Item đã `APPROVED` (#64).
- **2026-10-08 — AI (#60, #63) — lệch thiết kế lazy của Class Diagram:** giải thích AI sinh lúc sinh câu hỏi (AI-assisted item drafting, #8/#9), GV duyệt cùng câu hỏi, lưu bảng `explanations` hiện có; Gemini thật chỉ gọi ngoài đường thi. **Đề xuất cập nhật SRS v2.7 / mô tả `AIExplainerService`** — chờ nhóm quyết định (chưa sửa `.docx`, chưa sửa Class Diagram).

## Cập nhật AI Usage Log tuần này?
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` (phiên 07/10 → 09/10).
- Tóm tắt: Claude Code rà soát backend, lập kế hoạch Frontend và CI/CD, scaffold frontend, ghi Quyết định #48–#64, viết script Google Form. **Người dùng tự kiểm chứng:** chưa chạy build/test backend; chưa chạy `npm install/build/test/playwright` của frontend sau scaffold; script Google Form chưa chạy; các thông số hạ tầng/giới hạn dịch vụ chưa xác minh.

## Kế hoạch tuần tiếp theo
- **Ưu tiên 1:** điền và ký `COMMITMENT_BASELINE.md` cùng GVHD (gate G1) — cần chốt 5 KPI mục tiêu.
- Duyệt Mục 3.3 kế hoạch BE (P0.1) và Mục 5.1 kế hoạch CI/CD (CD0.1); hỏi GVHD 4 câu CD0.2 và 2 điểm lệch thiết kế ở trên.
- `git init` cho `backend/` và `frontend/`, đẩy lên organization (theo #34); bắt đầu BE P0–P2 (lõi CAT test-first) và FE2 (hợp đồng API + mock MSW).
- Chạy và gửi Google Form khảo sát sau khi GVHD rà câu hỏi.

## Xác nhận
- Sinh viên: _____________ Ngày: _______
- GVHD (chữ ký/email xác nhận): _____________ Ngày: _______
