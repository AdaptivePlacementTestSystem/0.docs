# Bằng chứng kiểm thử local `AUTH_013`, `STU_028` bước 1 và `TCH_025` bước 4 (`2026-12-13`)

- **Môi trường local:**
  - Backend: `AdaptivePlacementTestSystem/backend` (`develop@0cd2966`, `node dist/main` trên `http://localhost:3001/api/v1`)
  - Frontend: `AdaptivePlacementTestSystem/frontend` (`develop@f63d4f9`, `next dev` / `next start` trên `http://localhost:3000`)
  - Database: PostgreSQL 18 local (`localhost:5432/placement_test_db`, 19/19 migrations up to date)

## 1. `AUTH_013` bước 3–4 (đổi mật khẩu lần đầu và mở khóa trang nội bộ)

- **Tài khoản test tạm (đã xóa sạch sau kiểm thử):** `auth013.local.test@example.test` (`SV-AUTH013-TMP`, `role = STUDENT`, `mustChangePassword = true`).
- **Kết quả chạy Playwright thật qua đầy đủ 4 bước:**
  1. Bước 1: Đăng nhập bằng mật khẩu tạm tại `/login` → chuyển hướng ngay sang `/change-password?first=1`, hiển thị thông báo lần đăng nhập đầu tiên.
  2. Bước 2: Truy cập trực tiếp `/student/dashboard` khi chưa đổi mật khẩu → bị chặn chuyển hướng về `/change-password?first=1`; gọi `/api/proxy/placement-profiles/me` trả HTTP `403` (`PASSWORD_CHANGE_REQUIRED`).
  3. Bước 3: Nhập mật khẩu tạm + mật khẩu mới hợp lệ (`NewLocal@2026!`) và nhấn lưu → `POST /api/auth/change-password` trả HTTP `204`, DB cập nhật `mustChangePassword = false`, hiển thị toast `"Đã đổi mật khẩu."` và chuyển hướng vào `/student/dashboard` (`AUTH_013_step3_change_password_success.png`).
  4. Bước 4: Truy cập trực tiếp `/student/history` và `/student/dashboard` → hiển thị bình thường, không còn bị ép chuyển về `/change-password?first=1`; các API nội bộ (`/api/proxy/placement-profiles/me`, `/api/proxy/exam-rounds/mine`, `/api/proxy/sessions/active`, `/api/proxy/placement-profiles/SV-AUTH013-TMP/history`) trả HTTP `200 OK` (`AUTH_013_step4_internal_access_ok.png`).
- **Dọn dẹp:** Đã xóa tài khoản test tạm (`remainingTestUsers = 0`) và dừng tiến trình server BE/FE trên các cổng `3001`, `3000`.

## 2. `STU_028` bước 1 và `TCH_025` bước 4 (sinh viên chỉ có phiên thi bỏ dở, chưa có bài hoàn thành)

- **Dữ liệu test tạm (đã xóa sạch sau kiểm thử):**
  - Tài khoản SV tạm: `stu028.local.test@example.test` (`SV-ABANDON-TMP`, `role = STUDENT`, 0 `LanguageProfile`), chỉ có duy nhất 1 phiên thi ở trạng thái bỏ dở do hết giờ khi làm 3 câu (`< 8` câu theo luật K5) thuộc kỳ thi tạm `[Local Verify 13/12] Kỳ thi kiểm thử phiên bỏ dở`.
  - Tài khoản GV tạm: `tch025.local.test@example.test` (`GV-ABANDON-TMP`, `role = TEACHER`).
- **Kết quả chạy Playwright thật:**
  1. **`STU_028` bước 1 (`/student/history`):** Đăng nhập SV `SV-ABANDON-TMP` và mở `/student/history` → `GET /api/proxy/placement-profiles/SV-ABANDON-TMP/history` trả HTTP `200 OK` gồm 1 phiên bỏ dở (3 câu, không có CEFR/theta/SE). Giao diện hiển thị `"Tổng số đợt thi: 1"`, `"Cấp độ hiện tại: Chưa xác định"`, bảng lịch sử vẫn hiển thị đầy đủ (không hiện trạng thái rỗng) với nhãn `"Hết giờ (hủy)"` (`STU_028_step1_history_abandoned_only.png`).
  2. **`TCH_025` bước 4 (`/teacher/students/SV-ABANDON-TMP`):** Đăng nhập GV `GV-ABANDON-TMP` và mở `/teacher/students/SV-ABANDON-TMP` → `GET /api/proxy/placement-profiles/SV-ABANDON-TMP` trả HTTP `200 OK` với `latest: null` và mảng `history` gồm 1 phiên bỏ dở. Giao diện hiển thị `"Trình độ CEFR gần nhất: Chưa có"`, thông báo `"Sinh viên chưa có hồ sơ năng lực."`, đồng thời vẫn hiển thị đầy đủ bảng `"Lịch sử các lần khảo thí CAT"` (1 phiên thi, 3 câu) với trạng thái `"Đã bỏ dở"` (`TCH_025_step4_teacher_profile_abandoned_only.png`).
- **Dọn dẹp:** Đã xóa toàn bộ phiên thi, kỳ thi và 2 tài khoản tạm (`remainingUsers = 0`, `remainingRounds = 0`), dừng tiến trình server BE/FE trên các cổng `3001`, `3000`.
