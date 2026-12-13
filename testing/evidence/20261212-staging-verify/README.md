# Bằng chứng kiểm định sống trên Staging (`2026-12-12`)

- **Môi trường:** `https://staging.adaptiveplacementtest.id.vn` (`BE@50eebc2`, `FE@b836cd8`)
- **Tài khoản sử dụng:** `teacher.demo@example.test`, `student1@example.test`, `student2@example.test`, `student3@example.test` (dữ liệu giả; không có quyền `ADMIN`).
- **Tóm tắt API & Playwright:** xem [verification-summary.json](./verification-summary.json).

| File bằng chứng | Hạng mục kiểm chứng | Kết quả quan sát thực tế |
|---|---|---|
| `AUTH_013_step1_redirect.png` | `AUTH_013` bước 1 | Đăng nhập `student3@example.test` (`mustChangePassword=true`) tự chuyển ngay sang `/change-password?first=1`. |
| `AUTH_013_step2_blocked_internal.png` | `AUTH_013` bước 2 | Truy cập trực tiếp `/student/dashboard`, `/student/history` bị chặn quay về `/change-password?first=1`; API nội bộ trả `403 PASSWORD_CHANGE_REQUIRED`. |
| `DEF_023_STU_016_not_in_round.png` | `DEF-023` (`STU_016`) | SV1 mở kỳ không thuộc danh sách (`087b756c...`) → API trả `403 NOT_IN_ROUND`, UI hiển thị đúng `"Bạn không thuộc danh sách thi của kỳ này."` (**Verified**). |
| `DEF_024_S05_result.png` | `DEF-024` (`STU_002`) | S05 hiển thị đúng `"Đạt SE < 0.45 (Hiện tại)"`, không còn `"SE < 0.35"`, nhãn chủ đề `Sustainable Vocab` hiển thị `Từ vựng` (**Verified**). |
| `DEF_025_S06_review.png` | `DEF-025` (`STU_013`) | Nhấn `"Xem giải thích chi tiết đáp án"` điều hướng sang `/student/results/76515888-a89c-4428-9b6f-21166a24ef45/review`, đủ 4 tab lọc (`14/14` câu) và giải thích AI (**Verified**). |
| `S1_dashboard_STU_028.png` | `STU_028` bước 2 (kỳ đã thi) | Kỳ đã hoàn thành hiển thị badge `"Đã thi • CEFR B1"` và nút `"Chi tiết"` *(ghi chú: cờ regex `dashboardHasCompletedState` trong JSON báo `false` do tìm chuỗi `"Đã hoàn thành"` thay vì `"Đã thi"` — xác nhận đạt bằng ảnh chụp)*. |
| `S2_dashboard_closed_round.png` | `STU_028` bước 2 (kỳ đã đóng) | Kỳ đã đóng hiển thị badge `"Đã đóng"` và nút khóa `"Đã kết thúc"` *(ghi chú: cờ regex `closedRoundNoStartBtn` trong JSON báo `false` do regex không khớp chuỗi `"Đã kết thúc"` — xác nhận đạt bằng ảnh chụp)*. |
| `TCH_023_search_notfound.png` | `TCH_023` bước 1–2 | Tra cứu `KHONGTONTAI999` và `@@@` đều trả đồng nhất `404` và thông báo `"Không tìm thấy sinh viên hoặc bạn không có quyền xem."`. |
| `TCH_023_teacher_reports.png` | `TCH_023` bước 3–4 (hiện có) | `/teacher/reports` hiển thị `2` thí sinh (`A2`: 1, `B1`: 1), nhãn `Pre-A1`/`C1+` chuẩn. |
| `TCH_025_student_no_completed_history.png` | `TCH_025` bước 4 (hiện có) | Hồ sơ `SV-DEMO-002` (`latest: null`) hiển thị `"Chưa có"` và vẫn giữ khối `"Lịch sử các lần khảo thí CAT"`; CSV `distribution`/`profiles` xuất nhãn chuẩn `Pre-A1`, `C1+`. |
| `Teacher_items_bank.png` | `/teacher/items` (phân quyền) | `teacher.demo` thấy `0` câu do chưa được Admin giao lô nào (đúng thiết kế `TeacherItemAccess`). |
