# Tuần 13 (07/12 – 13/12/2026)

## Thành viên tham gia & vai trò tuần này
- **Đăng:** Lập kế hoạch chuẩn hóa Rubric, chốt 5/7 quyết định kỹ thuật & phạm vi Student/Teacher, lập Feature Plan `p0-critical-fixes-hardening.md`, triển khai và kiểm thử đợt vá 5 nhóm lỗi P0 trên BE/FE.
- **Phương:** Tuần này chưa ghi nhận hoạt động — đang chờ Phương phản hồi danh sách mục cần chốt tại Mục 3.9 của `workspace_docs/20261210_TRACKING_CHUAN_HOA_RUBRIC_VA_VA_LOI.md` (`Q-04`, 7 hạng mục Admin của `Q-06`, và `Q-07`).

## Công việc đã hoàn thành
- [x] **Chốt quyết định & lập kế hoạch (Đăng):**
  - Chốt 5/7 quyết định ngày `2026-12-10`, ghi nguyên văn vào `tracking/DECISIONS_LOG.md`: `Q-01` = PA-B, `Q-02` = PA-A, `Q-03` = PA-A, `Q-05` = PA-A, `Q-06` = PA-A phần **Student & Teacher**.
  - Lập Feature Plan `tracking/feature-plans/p0-critical-fixes-hardening.md` (truy vết SRS Mục 4.5/9b.11/15.1–15.4/IV, thiết kế OOP, kế hoạch test, rủi ro bảo trì) — `0.docs@cce3873`.
- [x] **Vá lỗi Backend (nhánh `fix/p0-critical-security-and-cat-fixes`):**
  - `P0-1` — `EduzApiKeyGuard`: xóa secret fallback `'eduz-secret-key-change-in-prod'`, fail-closed `503` khi chưa cấu hình `EDUZ_API_KEY` / `401` khi header sai (`dcfa92f`).
  - `P0-2` — Gỡ hẳn endpoint `GET /api/v1/explanations/items/:itemId` và bỏ sinh lời giải AI lazy; giữ `AiExplainerModule` + export `GeminiFlashProvider` cho `item-bank`, regen `openapi.json` (`99223b6`).
  - `P0-3` — Luật K5: `TIMEOUT` khi số câu `< cat.boundaryMinItems` → `sessionRepository.abandon(...)`, không tạo `LanguageProfile`, trả `sessionStatus: 'ABANDONED'`; thêm `sessionStatus` vào DTO nộp bài và `FinishedSessionDto` (`73ddea6`).
  - `P0-4` — Siết State Machine CAT: chỉ nhận `WAITING_FOR_ANSWER`, chặn `READY_FOR_NEXT`, chống nộp trùng bằng `session.responses` khi Redis miss, chỉ nhận item `FINAL_APPROVED` (`ede798e`).
  - **Sửa sau Deep Audit** — chặn nộp bài vào phiên đã `ABANDONED`, siết guard và bổ sung test controller (`f9ec94b`).
- [x] **Vá lỗi Frontend (nhánh `fix/p0-exam-timeout-and-password-guard`):**
  - Đồng bộ OpenAPI + tái sinh `schema.d.ts` theo contract BE (`b6057ca`).
  - `P0-3` FE — `ExamRunner` đọc `sessionStatus` ở cả 3 điểm (`submitResponse`, `getNextItem` finished, `onExpired`) → đưa SV về `/student/dashboard` kèm thông báo bỏ dở thay vì vào trang kết quả (`9f460fb`).
  - `P0-6` — `toCurrentUser` map `mustChangePassword`; `requireUser` và `src/app/page.tsx` redirect sớm về `/change-password?first=1` (`466da0a`).
  - **Sửa sau Deep Audit** — chống "bounce" 60s grace period khi phiên hết giờ và gia cố unit test (`7d941a2`).
  - Chuẩn hóa Prettier `scripts/merge-admin-exam-spec.cjs` + thêm `.gitattributes` `*.cjs text eol=lf`, `format:check` xanh (`5004c50`).
- [x] **Kiểm thử & Deep Audit:**
  - Backend: **`114/114` file test, `662/662` tests pass**; coverage `auth` **92.81% lines** (87.95% branches), `test-session` **96.71% lines** (80.27% branches) — đều vượt ngưỡng `≥ 70%`.
  - Frontend: **`51/51` file test, `361/361` tests pass**.
  - `format:check`, `lint` (0 error), `typecheck`, `build` **PASS** ở cả BE và FE.
  - Deep Audit (Neon) phát hiện 2 lỗi chặn (nộp bài vào phiên `ABANDONED`; FE bounce sau 60s grace period) → đã sửa dứt điểm và bổ sung test.

## Đối chiếu với khối lượng cam kết (Bước 3 / `tracking/COMMITMENT_BASELINE.md`)
- % hoàn thành tuần này so với kế hoạch: **N/A** — `COMMITMENT_BASELINE.md` vẫn chưa ký nên chưa có mốc cam kết định lượng để đối chiếu.
- Lệch kế hoạch (nếu có) & lý do: Đợt vá P0 hoàn tất đúng kế hoạch nhưng **chưa push/mở PR** trong tuần; Wave 3 (phần Student & Teacher + EduZ export) chưa bắt đầu vì ưu tiên đóng P0 trước.

## Vướng mắc / rủi ro phát sinh
- **Cảnh báo bảo mật của `Next.js 16.4.3`:** khi chạy `next build` xuất hiện cảnh báo lỗ hổng bảo mật đã biết (lần đầu dừng bằng `SecurityFatalError`, lần chạy lại build pass 34/34 trang). Chờ quyết định có nâng cấp `next` ở PR riêng để tránh lỗi CI hay không.
- **Gate còn đỏ:** `G1` (cam kết Bước 3 chưa ký), `G4` (AI Usage Log còn mâu thuẫn lịch sử Git), `G7` (chưa có thực nghiệm người dùng thật) vẫn chưa gỡ.
- **Phần chờ Phương phối hợp:** `Q-04` (gia hạn/thu hồi phiên), 7 hạng mục Admin của `Q-06`, và `Q-07` (hồ sơ `G1`, thực nghiệm `G7`, nguồn log của Phương) chưa có quyết định nên chưa thể triển khai.

## Thay đổi thiết kế (nếu có) & lý do
> Bắt buộc điền nếu có đổi kiến trúc/thuật toán/schema so với SRS — đây là điều kiện Mức 5 của TC2.1.

- **`Q-01` = PA-B (`2026-12-10`):** Xóa hẳn endpoint `GET /api/v1/explanations/items/:itemId` và bỏ cơ chế gọi AI viết lời giải nóng; cập nhật `contract.ts` + FE `schema.d.ts`. *Lý do:* endpoint không có consumer thật (FE đã xem lời giải qua `/sessions/:id/review`), sinh lời giải lazy trái SRS 9b.11 và tạo bề mặt lộ đáp án. Module `ai-explainer` được giữ ở mức "provider LLM" để không gãy `ItemBankModule`.
- **`Q-02` = PA-A (`2026-12-10`):** Giữ cổng chờ EduZ, xóa secret dự phòng, fail-closed `503` (chưa cấu hình) / `401` (sai key) tại runtime. *Lý do:* loại bỏ secret công khai trong mã (`TC2.4`) mà vẫn cho web thi cử khởi động bình thường khi chưa có tích hợp EduZ thật; hỏng phải rõ ràng, không âm thầm mở cửa.
- **`Q-03` = PA-A (`2026-12-10`):** Thêm `sessionStatus?: 'IN_PROGRESS' | 'COMPLETED' | 'ABANDONED'` vào hợp đồng API và BE chấm phiên `ABANDONED` khi `TIMEOUT` với `< cat.boundaryMinItems` câu. *Lý do:* trạng thái phiên là sự thật nghiệp vụ của BE, FE không phải suy đoán lại từ `itemCount < 8` (tránh hardcode ngưỡng lần thứ tư); field optional không phá client cũ.

## Nợ đồng bộ tài liệu
- Cập nhật đề xuất vào `SRS_TLCN_v3.0.docx` và `20261016_MoHinhHoaYeuCau.docx`: xóa mô tả endpoint `/explanations/items/:itemId`, bổ sung field `sessionStatus` — **hoãn sang Wave 4** (chỉ cập nhật `.docx` khi có xác nhận, không tự sửa bản Final).
- Bổ sung 3 test case hồi quy thủ công vào `0.docs/testing/` — **hoãn sang Wave 3/4**: (1) `STU_010` nhánh `< 8` câu bỏ dở, (2) ca bảo mật Item Protection (không lộ đáp án/lời giải khi đang thi), (3) ca Auth vào thẳng URL khi `mustChangePassword = true`.

## Cập nhật AI Usage Log tuần này?
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` cho mọi phần có AI hỗ trợ tuần này
- Tóm tắt phạm vi AI hỗ trợ tuần này: Lập Feature Plan `p0-critical-fixes-hardening.md` và ghi quyết định `2026-12-10` vào `DECISIONS_LOG.md`; triển khai 5 commit BE (P0-1..P0-4 + sửa sau audit) và 5 commit FE (đồng bộ OpenAPI, P0-3, P0-6, chống bounce 60s grace, `.gitattributes`); viết unit test BE/FE và chạy Deep Audit.

## Kế hoạch tuần tiếp theo / cuối tuần
- Đẩy PR và review chéo đợt vá P0 vào `develop` (3 nhánh `0.docs`, `backend`, `frontend`), chạy lại CI trên `develop` sau merge.
- Xử lý Wave 3 phần **Student & Teacher** (`T-W3-04`, `T-W3-05`) và EduZ export (`Q-05`, `T-W3-02`).
- Hoàn thiện các Gate `G1`, `G4`, `G7`; chốt với Phương các mục còn treo ở Mục 3.9 (`Q-04`, phần Admin `Q-06`, `Q-07`).
- Quyết định có nâng cấp `Next.js` ở PR riêng hay không.

## Xác nhận
- Sinh viên: _____________ Ngày: _______
- GVHD (chữ ký/email xác nhận): _____________ Ngày: _______
