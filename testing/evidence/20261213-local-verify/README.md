# Bằng chứng kiểm thử local `AUTH_013` bước 3–4 (`2026-12-13`)

- **Môi trường local:**
  - Backend: `AdaptivePlacementTestSystem/backend` (`node dist/main` trên `http://localhost:3001/api/v1`)
  - Frontend: `AdaptivePlacementTestSystem/frontend` (`next dev` trên `http://localhost:3000`)
  - Database: PostgreSQL 18 local (`localhost:5432/placement_test_db`, 19/19 migrations up to date)
- **Tài khoản test tạm (đã xóa sạch sau kiểm thử):** `auth013.local.test@example.test` (`SV-AUTH013-TMP`, `role = STUDENT`, `mustChangePassword = true`).
- **Kết quả chạy Playwright thật qua đầy đủ 4 bước:**
  1. Bước 1: Đăng nhập bằng mật khẩu tạm tại `/login` → chuyển hướng ngay sang `/change-password?first=1`, hiển thị thông báo lần đăng nhập đầu tiên.
  2. Bước 2: Truy cập trực tiếp `/student/dashboard` khi chưa đổi mật khẩu → bị chặn chuyển hướng về `/change-password?first=1`; gọi `/api/proxy/placement-profiles/me` trả HTTP `403` (`PASSWORD_CHANGE_REQUIRED`).
  3. Bước 3: Nhập mật khẩu tạm + mật khẩu mới hợp lệ (`NewLocal@2026!`) và nhấn lưu → `POST /api/auth/change-password` trả HTTP `204`, DB cập nhật `mustChangePassword = false`, hiển thị toast `"Đã đổi mật khẩu."` và chuyển hướng vào `/student/dashboard` (`AUTH_013_step3_change_password_success.png`).
  4. Bước 4: Truy cập trực tiếp `/student/history` và `/student/dashboard` → hiển thị bình thường, không còn bị ép chuyển về `/change-password?first=1`; các API nội bộ (`/api/proxy/placement-profiles/me`, `/api/proxy/exam-rounds/mine`, `/api/proxy/sessions/active`, `/api/proxy/placement-profiles/SV-AUTH013-TMP/history`) trả HTTP `200 OK` (`AUTH_013_step4_internal_access_ok.png`).
- **Dọn dẹp:** Đã xóa tài khoản test tạm (`remainingTestUsers = 0`) và dừng tiến trình server BE/FE trên các cổng `3001`, `3000`.
