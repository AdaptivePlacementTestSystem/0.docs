# Kế hoạch triển khai: Xử lý kết quả audit chéo mã nguồn – tài liệu (Q1–Q6, 11/12/2026)

- Slug: `audit-followup-20261211`
- F-ID / vấn đề: hậu kiểm audit ngày 11/12/2026 (báo cáo trong phiên Claude Code). Liên quan F-03 (CAT Engine), F-23/F-24 (lô câu hỏi), F-05 (giải thích AI), RBAC SRS 15.4.
- Phạm vi: ☑ Tiểu luận (TL)  ⬜ Đặc tả Khóa luận (KL)
- Ngày tạo kế hoạch: 2026-12-11
- Người phụ trách: thành viên chạy phiên (chưa ghi tên — cần điền)
- Tuần thực hiện: `tracking/weekly-log/Tuan-13.md`

## 1. Tham chiếu bắt buộc

- SRS: Mục 4.3 (EAP, MLE fallback), 4.4 (chọn câu), F-23/F-24 (Mục IX), 9b.11–9b.12 (tạo lô, C2), Mục X (API), 15.4 (RBAC).
- Quyết định có sẵn: `DECISIONS_LOG.md` 10/12 `Q-06` (B4, B5 → `[KL]`), `decisions/20261203_QUYET_DINH_CHOT_NGUONG_SE_045.md` (SE 0.45).
- Class Diagram: `Explanation` (`Mo_ta_So_do_Lop_ClassDiagram.md`), `CATEngine.pickNextSkill/selectNextItem`.
- Rubric: TC2.1 (thay đổi thiết kế có lý do), TC2.3 (AI log), TC2.5 (test).

## 2. Thiết kế dự kiến

- **Q2 (L5):** `TestSessionController.getResult` thêm `@Roles(UserRole.STUDENT)`; use case vẫn kiểm chủ sở hữu. FE chỉ gọi endpoint từ route `(student)` (đã kiểm `features/result/result-view.tsx`).
- **Q4 (P6):** trong `TestSessionController.getNextItem`, khi kỹ năng đến lượt không còn câu `FINAL_APPROVED` thì thử kỹ năng còn lại; chỉ khi cả hai rỗng mới kết thúc `ITEM_BANK_BOUNDARY`. `lastSkillPicked` ghi theo kỹ năng thực sự được chọn để round-robin tiếp tục đúng. Không thêm enum, không migration.
- **Q5 (L3):** gỡ `POST /items/generate-explanation`, `GenerateExplanationUseCase`, `ItemService.generateExplanation`; cập nhật `openapi.json` BE và bản sao/kiểu sinh ở FE.
- **Q1, Q3, Q6:** chỉ sửa tài liệu (SRS `.md`, kế hoạch AI, mô tả Class Diagram, mô tả màn hình S27, `CLAUDE.md`/`AGENTS.md` gốc).
- Rủi ro khó update về sau: không có (không đổi schema/enum; Q4 chỉ đổi hành vi biên).

## 3. Câu hỏi cần chốt & Quyết định

| # | Câu hỏi | Phương án & đánh đổi | Quyết định | Lý do | Ngày chốt | Báo cáo tuần |
|---|---|---|---|---|---|---|
| 1 | L1/L2: import thiếu lời giải; sinh dư/G6/`PARTIAL` | A: sửa tài liệu theo `Q-06` B4/B5 (ít công). B: cài sinh bù/sinh dư trong TL (tốn quota AI, M9/M11) | **A** | Code đã đúng quyết định 10/12; chỉ tài liệu lệch | 2026-12-11 | Tuan-13 |
| 2 | L5: quyền `GET /sessions/:id/result` | A: chỉ STUDENT chủ sở hữu (đúng SRS X, FE không ảnh hưởng). B: giữ mở cho GV/Admin, sửa SRS | **A** | FE GV/Admin dùng `placement-profiles`, không gọi endpoint này | 2026-12-11 | Tuan-13 |
| 3 | P2: MLE fallback | A: ghi rõ TL không dùng MLE, mô tả sàn SE ≥ 0.1. B: cài MLE kèm guard | **A** | EAP với prior không phân kỳ khi toàn đúng/toàn sai; MLE không cần cho TL | 2026-12-11 | Tuan-13 |
| 4 | P6: một kỹ năng hết câu | A: chuyển kỹ năng kia. B: giữ code, ghi SRS. C: thêm `StoppingReason` mới (migration) | **A** | Tránh dừng phiên khi < 8 câu trong khi kỹ năng kia còn câu | 2026-12-11 | Tuan-13 |
| 5 | L3: `POST /items/generate-explanation` | A: gỡ. B: giữ, thêm hạn mức và ghi SRS | **A** | Không còn nơi gọi ở FE (F-07); giảm bề mặt tấn công/quota | 2026-12-11 | Tuan-13 |
| 6 | M1/M2: `CLAUDE.md`/`AGENTS.md` gốc lỗi thời | A: cập nhật theo SRS kèm ghi chú nguồn chuẩn. B: bỏ số liệu, chỉ trỏ SRS | **A** | Agent đọc file này trước; giữ bản tóm tắt nhưng đúng số | 2026-12-11 | Tuan-13 |

## 4. Kế hoạch test

- Unit: thêm test controller cho Q4 (kỹ năng đến lượt rỗng → chọn kỹ năng kia; cả hai rỗng → `ITEM_BANK_BOUNDARY`); test phân quyền Q2 (TEACHER/ADMIN bị 403 ở `/sessions/:id/result`); cập nhật/xóa test liên quan `generate-explanation` (Q5).
- Chạy toàn bộ unit test BE (`vitest`) và typecheck; FE typecheck sau khi cập nhật kiểu OpenAPI.
- Integration với Postgres/Redis thật: chưa chạy trong phiên này (nợ P7).
- Đợt hoàn thiện (cùng ngày): P1 thêm 2 test khóa ở `redis-session-cache.service.spec.ts` (chỉ một bên giành khóa; Redis lỗi ⇒ khóa trong tiến trình) và 1 test `test-session.controller.spec.ts` (2 request `next-item` đồng thời ⇒ cùng một câu, `findForCAT` gọi 1 lần).

## 5. Trạng thái

- [x] Đang lên kế hoạch (mọi câu hỏi Mục 3 đã chốt qua `AskUserQuestion`)
- [x] Đang code
- [x] Test pass (đợt cuối 11/12: BE build, tsc, oxlint, vitest 120 file/757 test; FE typecheck, eslint 0 lỗi, vitest 52 file/380 test, next build — chưa chạy e2e Postgres/Redis thật vì Docker tắt)
- [x] Đã merge vào `develop` — `backend#30` (`50eebc2`), `frontend#25` (`b836cd8`), `0.docs@db8b202` (`2026-12-11`)
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md`
- [x] Đã nhắc trong `tracking/weekly-log/Tuan-13.md`
