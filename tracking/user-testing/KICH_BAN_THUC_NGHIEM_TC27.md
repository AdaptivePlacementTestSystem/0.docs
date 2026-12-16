# Kế hoạch & Kịch bản Thực nghiệm Người dùng Thực tế (TC2.7 — PA-1, 3 ngày)

> **Phục vụ:** Rubric TC2.7 (5 điểm — Mức 5) & Gate G7; đồng thời bổ sung minh chứng người dùng thật trên Production cho TC2.2.
> **Chiến lược đã chốt (`2026-12-14`):** **PA-1** (đo lại Vòng 2 trên chính nhóm Vòng 1, ghi nhận rõ hạn chế *learning effect* vào Mục 9.3 báo cáo theo đúng mẫu Khoa), khung thời gian **3 ngày (`14/12 – 16/12/2026`)**, chạy trực tiếp trên **môi trường Production**, tập trung vào nhóm người dùng cuối chính là **Sinh viên (`STUDENT`)**.

---

## 1. Thông số & Mục tiêu thực nghiệm (khớp Mục 1.8 & Chương 8)

| Hạng mục | Thiết kế / Ngưỡng mục tiêu |
|---|---|
| **Môi trường chạy** | Production HTTPS (`https://adaptiveplacementtest.id.vn/`, bản `main` deploy ngày `13/12/2026`, không có 34 câu seed giả `OBS-03`) |
| **Biểu mẫu đánh giá** | Form Vòng 1: `https://docs.google.com/forms/d/e/1FAIpQLSetlBbcipOrw7GeKWnl08YYEyIUeONgZNYSk3TKuLFsgGj6eg/viewform`<br>Form Vòng 2: `https://docs.google.com/forms/d/e/1FAIpQLSfYaGft0-2sAfF1CuE0FbAgNfJtLs9xiORwLfvbRHyuTpyB-A/viewform` |
| **Đối tượng mục tiêu** | **≥ 10 sinh viên thực** ngoài nhóm thực hiện (không chỉ bạn cùng lớp — ưu tiên SV từ danh sách khảo sát 36 SV ở Tuần 2 và SV khác lớp/ngành). Mời dự phòng **14–16 bạn** để bảo đảm ≥ 10 bạn hoàn tất đủ cả 2 vòng. |
| **Phạm vi vai trò** | Tập trung vào vai trò `STUDENT`. Giới hạn chưa thực nghiệm vai trò `TEACHER` được nêu rõ trong Mục 8.1 và Mục 9.3. |
| **Tác vụ kiểm thử** | Vòng 1: 5 tác vụ (`T1–T5`); Vòng 2: 4 tác vụ (`T2–T5`, không lặp lại bước đổi mật khẩu lần đầu). |
| **Chỉ số đo lường** | 1. Tỉ lệ hoàn thành tác vụ (*Task Success Rate*, mục tiêu `≥ 90%`)<br>2. Điểm khả năng sử dụng **SUS** 10 câu (Brooke, 1996, mục tiêu `≥ 80` sau Vòng 2)<br>3. Dữ liệu phiên thi khách quan từ PostgreSQL Production (`COMPLETED`, số câu, thời gian, lý do dừng)<br>4. Phản hồi mở để dẫn xuất PR cải tiến thật giữa Vòng 1 và Vòng 2 |
| **Cơ chế ẩn danh** | Mỗi người tham gia được cấp 1 mã ẩn danh cố định **`SV-01` .. `SV-16`** dùng xuyên suốt cả Vòng 1 và Vòng 2. Họ tên thật và email **không** đưa vào báo cáo hoặc commit lên Git. |

---

## 2. Lộ trình thực thi 3 ngày (`14/12 – 16/12/2026`)

### Ngày 1 (`14/12`): Kiểm tra Production + Mở Vòng 1
- [ ] **14:30 – 16:30 (Chuẩn bị Production & công cụ):**
  1. Chạy câu SQL kiểm tra ở **Mục 5.1** để xác nhận Production có `≥ 250` câu `FINAL_APPROVED` đủ 6 bậc CEFR và `0` câu thuộc lô seed dev/test (`OBS-03`).
  2. Test tạo 1 tài khoản thử bằng Gmail cá nhân để xác nhận SMTP gửi email mật khẩu tạm thành công (kiểm cả Spam).
  3. Chạy `TAO_FORM_SUS_TC27.gs` trên Google Apps Script để tạo sẵn 2 Google Form (Vòng 1 và Vòng 2).
  4. Điền URL thật vào khối `CONFIG` trong file `D:\DaiHoc\TLCN\workspace_docs\HUONG_DAN_THUC_NGHIEM_SINH_VIEN_TC27.html`.
  5. Mời 14–16 sinh viên (nêu rõ trước có 2 đợt ngắn: tối `14/12` ~15 phút và ngày `16/12` ~10 phút), chốt danh sách email và gán mã `SV-01..SV-16` (lưu bảng ánh xạ email ngoài Git).
- [ ] **18:00 – 23:00 (Mở Vòng 1):**
  1. Import danh sách tài khoản qua `/admin/users/import`.
  2. Tạo kỳ thi **`Kỳ thi thực nghiệm Vòng 1`** (thời lượng `30 phút`, mở ngay đến `12:00` ngày `15/12`), thêm toàn bộ thí sinh và công bố.
  3. Gửi bản hướng dẫn HTML (hoặc bản xuất PDF) + mã ẩn danh `SV-XX` + link Production + link Form Vòng 1 cho từng sinh viên.
  4. Theo dõi sát 2–3 bạn làm sớm nhất để ghi nhận biên bản quan sát và xử lý nhanh nếu có trục trặc email/đăng nhập.

### Ngày 2 (`15/12`): Chốt Vòng 1 + Triển khai PR cải tiến UX + Deploy Production
- [ ] **08:00 – 12:00 (Chốt dữ liệu Vòng 1):**
  1. Nhắc nhẹ các bạn còn lại hoàn tất trước `12:00` (đủ `≥ 10` phiên `COMPLETED` và `≥ 10` phiếu Form Vòng 1).
  2. Xuất CSV từ Google Form Vòng 1 → lưu thành `round1_responses.csv` (đã bỏ cột email/thông tin định danh nếu có).
  3. Chạy `python tinh_ket_qua_tc27.py --round1 round1_responses.csv --out ket_qua_vong1.md` để tính SUS Vòng 1, tỉ lệ hoàn thành và tổng hợp phản hồi mở.
- [ ] **13:30 – 21:00 (PR cải tiến nhỏ & Deploy):**
  1. Chọn **2–4 điểm khó dùng có tần suất cao nhất** từ phản hồi thật Vòng 1 (ưu tiên sửa gọn FE/UX/copywriting, không phá schema hay 101 TC UAT).
  2. Lập Feature Plan ngắn (`tracking/feature-plans/tc27-ux-improvements.md`), mở PR vào `develop` → review chéo → CI xanh → merge `develop → main` để `deploy-production` tự chạy.
  3. Ghi nhận vào `tracking/AI_USAGE_LOG.md` (nếu có AI hỗ trợ) và tạo sẵn **`Kỳ thi thực nghiệm Vòng 2`** (thời lượng `30 phút`, thêm đúng danh sách thí sinh Vòng 1, mở từ `08:00` đến `18:00` ngày `16/12`).

### Ngày 3 (`16/12`): Chạy Vòng 2 + Đóng gói hồ sơ minh chứng
- [ ] **08:00 – 18:00 (Chạy Vòng 2):**
  1. Gửi tin nhắn cảm ơn + tóm tắt 2–3 điểm nhóm vừa cải tiến theo góp ý của các bạn + link Production + link Form Vòng 2 (nhắc nhập đúng mã `SV-XX` đã dùng ở Vòng 1).
  2. Nhắc nhẹ lúc `15:00`, chốt dữ liệu Vòng 2 lúc `18:00` (`≥ 10` phiếu hợp lệ).
- [ ] **19:00 – 22:00 (Tổng hợp & cập nhật báo cáo):**
  1. Xuất `round2_responses.csv` và chạy `python tinh_ket_qua_tc27.py --round1 round1_responses.csv --round2 round2_responses.csv --out BAO_CAO_THUC_NGHIEM_TC27.md`.
  2. Chạy SQL chỉ đọc **Mục 5.2** trên PostgreSQL Production để đính kèm bảng số liệu phiên thi thật.
  3. Cập nhật Mục 1.8, Chương 8, Chương 9 (nêu rõ hạn chế *learning effect* do PA-1 ở Mục 9.3), Phụ lục H trên báo cáo và đồng bộ `COMMITMENT_BASELINE.md`, `TRACKING.md`, `evidence-checklist.md`.

---

## 3. Kịch bản tác vụ chuẩn (không hướng dẫn thao tác từng nút)

> **Nguyên tắc thực nghiệm:** Chỉ nêu **mục tiêu tác vụ**, tuyệt đối không chỉ dẫn chi tiết "bấm nút nào ở góc nào" để đo đúng khả năng tự khám phá của giao diện.

| Mã | Tên tác vụ | Mô tả mục tiêu gửi người tham gia | Tuyến đích thực tế | Tiêu chí đạt (Hoàn thành) | Vòng áp dụng |
|---|---|---|---|---|---|
| **T1** | Đăng nhập & đổi mật khẩu lần đầu | Đăng nhập bằng email và mật khẩu tạm nhận được, sau đó hoàn tất đổi sang mật khẩu mới theo yêu cầu hệ thống. | `/login` → `/change-password?first=1` | Đổi mật khẩu thành công và vào được `/student/dashboard`. | Vòng 1 |
| **T2** | Tìm kỳ thi & bắt đầu làm bài | Tìm kỳ thi thực nghiệm đang mở, đọc thông tin giới thiệu kỳ thi và bắt đầu phiên làm bài. | `/student/dashboard` → `/student/exams/[roundId]` | Tạo phiên thi thành công và hiển thị câu hỏi đầu tiên. | Vòng 1, Vòng 2 |
| **T3** | Hoàn thành bài thi thích ứng CAT | Trả lời lần lượt các câu hỏi Từ vựng và Ngữ pháp cho đến khi hệ thống tự kết thúc bài thi (8–25 câu). | `/student/exams/[roundId]/take` | Phiên thi đạt trạng thái `COMPLETED` trong CSDL và chuyển sang trang kết quả. | Vòng 1, Vòng 2 |
| **T4** | Đọc kết quả CEFR & lịch sử thi | Xem kết quả xếp loại CEFR, mức độ tin cậy, điểm kỹ năng/chủ điểm cần ôn tập, rồi kiểm tra lại bài thi vừa làm trong mục Lịch sử. | `/student/results/[sessionId]` & `/student/history` | Người dùng đọc hiểu được bậc CEFR và tìm thấy phiên vừa thi trong Lịch sử. | Vòng 1, Vòng 2 |
| **T5** | Xem lại bài làm & lời giải AI | Mở trang xem lại chi tiết bài làm, lọc riêng các câu trả lời sai (nếu có) và đọc lời giải chi tiết. | `/student/results/[sessionId]/review` | Mở được trang review, thao tác lọc tab và đọc được lời giải. | Vòng 1, Vòng 2 |

**Quy ước tính Tỉ lệ hoàn thành tác vụ (*Task Success Rate*):**
- Mỗi phiếu trả lời `Hoàn thành dễ dàng` hoặc `Hoàn thành nhưng hơi lúng túng` được tính là **Hoàn thành (1)**; `Không hoàn thành` tính là **0**.
- Riêng tác vụ `T3` được đối chiếu chéo với trạng thái `status = 'COMPLETED'` trong PostgreSQL Production để bảo đảm tính khách quan.
- `Task Success Rate (%) = (Tổng số lượt tác vụ hoàn thành / Tổng số lượt tác vụ thực hiện) × 100%`.

---

## 4. Mẫu tin nhắn mời & nhắc lịch cho sinh viên

### 4.1. Tin nhắn mời ban đầu (gửi chiều Ngày 1)

> Chào bạn, nhóm mình đang hoàn thiện Tiểu luận chuyên ngành về **hệ thống kiểm tra xếp lớp tiếng Anh thích ứng (CAT)** và cần khoảng 12–15 bạn sinh viên dùng thử thực tế để đánh giá độ dễ dùng (chạy trực tiếp trên trình duyệt, không cần cài đặt).
> - **Gồm 2 đợt rất ngắn:**
>   - **Đợt 1 (tối nay 14/12 hoặc sáng mai 15/12, ~15 phút):** đăng nhập, làm 1 bài test ngắn 8–25 câu, xem kết quả & điền form góp ý.
>   - **Đợt 2 (ngày 16/12, ~10 phút):** thử lại bản nhóm vừa sửa theo góp ý của bạn và chấm lại form ngắn.
> - Toàn bộ thông tin cá nhân và kết quả đều được **ẩn danh bằng mã `SV-XX`** khi đưa vào báo cáo.
> - Nếu bạn tham gia được, gửi giúp mình **địa chỉ email** để mình tạo tài khoản và gửi link hướng dẫn nhé. Cảm ơn bạn rất nhiều!

### 4.2. Tin nhắn mời Vòng 2 (gửi sáng Ngày 3 — sau khi deploy PR cải tiến)

> Chào bạn (mã **`[SV-XX]`**), cảm ơn bạn đã tham gia Đợt 1! Dựa trên góp ý thực tế của các bạn, nhóm vừa cập nhật bản cải tiến mới trên hệ thống gồm:
> 1. `[Cải tiến 1 từ phản hồi Vòng 1]`
> 2. `[Cải tiến 2 từ phản hồi Vòng 1]`
>
> Nhờ bạn dành khoảng **8–10 phút trong hôm nay (trước 18:00)** đăng nhập lại bằng mật khẩu bạn đã đổi ở Đợt 1, làm **`Kỳ thi thực nghiệm Vòng 2`** và điền Form Đợt 2 giúp nhóm nhé (nhớ nhập đúng mã **`[SV-XX]`**):
> - Link hệ thống: `https://adaptiveplacementtest.id.vn/`
> - Link Form Đợt 2: `https://docs.google.com/forms/d/e/1FAIpQLSfYaGft0-2sAfF1CuE0FbAgNfJtLs9xiORwLfvbRHyuTpyB-A/viewform`

---

## 5. Câu SQL chỉ đọc trên PostgreSQL Production

### 5.1. Kiểm tra an toàn dữ liệu trước Vòng 1 (xác nhận đủ câu & sạch `OBS-03`)

```sql
BEGIN READ ONLY;

-- 1. Kiểm tra phân bố câu FINAL_APPROVED theo 6 bậc CEFR (yêu cầu >= 250 câu, đủ 6 bậc)
SELECT i.cefr_target, i.skill, COUNT(*) AS total_items
FROM items i
WHERE i.status = 'FINAL_APPROVED'
GROUP BY i.cefr_target, i.skill
ORDER BY i.cefr_target, i.skill;

-- 2. Kiểm tra danh sách lô có câu FINAL_APPROVED (đảm bảo KHÔNG có lô dev/test lộ đáp án OBS-03)
SELECT b.id, b.name, b.source, COUNT(i.id) AS final_approved_count
FROM item_batches b
JOIN items i ON i.batch_id = b.id
WHERE i.status = 'FINAL_APPROVED'
GROUP BY b.id, b.name, b.source
ORDER BY final_approved_count DESC;

-- 3. Kiểm tra 100% câu FINAL_APPROVED đều có lời giải
SELECT
  COUNT(*) AS total_final_approved,
  COUNT(e.id) AS with_explanation
FROM items i
LEFT JOIN explanations e ON e.item_id = i.id
WHERE i.status = 'FINAL_APPROVED';

ROLLBACK;
```

### 5.2. Xuất số liệu khách quan cho Kỳ thi Vòng 1 & Vòng 2 (ẩn danh)

```sql
BEGIN READ ONLY;

SELECT
  r.name AS exam_round,
  ROW_NUMBER() OVER (PARTITION BY r.id ORDER BY s.started_at) AS participant_no,
  s.status,
  s.stopping_reason,
  COUNT(sr.id) AS items_administered,
  ROUND(EXTRACT(EPOCH FROM (s.completed_at - s.started_at))::numeric, 1) AS duration_sec,
  ROUND(s.theta_final::numeric, 3) AS theta_final,
  ROUND(s.se_final::numeric, 3) AS se_final,
  lp.cefr_level,
  lp.cefr_confidence
FROM test_sessions s
JOIN exam_rounds r ON r.id = s.exam_round_id
LEFT JOIN session_responses sr ON sr.session_id = s.id
LEFT JOIN language_profiles lp ON lp.test_session_id = s.id
WHERE r.name IN ('Kỳ thi thực nghiệm Vòng 1', 'Kỳ thi thực nghiệm Vòng 2')
GROUP BY r.id, r.name, s.id, lp.cefr_level, lp.cefr_confidence
ORDER BY r.name, s.started_at;

-- Tổng hợp nhanh theo từng vòng
SELECT
  r.name AS exam_round,
  COUNT(DISTINCT s.id) AS total_sessions,
  COUNT(DISTINCT s.id) FILTER (WHERE s.status = 'COMPLETED') AS completed_sessions,
  COUNT(DISTINCT s.id) FILTER (WHERE s.stopping_reason = 'SE_THRESHOLD') AS stopped_by_se,
  ROUND(AVG(sub.item_cnt)::numeric, 2) AS avg_items,
  ROUND(AVG(EXTRACT(EPOCH FROM (s.completed_at - s.started_at)) / 60.0)::numeric, 2) AS avg_minutes
FROM test_sessions s
JOIN exam_rounds r ON r.id = s.exam_round_id
JOIN (
  SELECT session_id, COUNT(*) AS item_cnt
  FROM session_responses
  GROUP BY session_id
) sub ON sub.session_id = s.id
WHERE r.name IN ('Kỳ thi thực nghiệm Vòng 1', 'Kỳ thi thực nghiệm Vòng 2')
GROUP BY r.name
ORDER BY r.name;

ROLLBACK;
```

---

## 6. Biểu mẫu hồ sơ minh chứng (đã điền số liệu thật 14–16/12/2026)

### 6.1. Bảng danh sách người tham gia ẩn danh (Phụ lục H)

> Không điền họ tên thật hay email vào bảng này. Bảng ánh xạ `Mã ẩn danh ↔ Email` giữ cục bộ ngoài Git.

| Mã ẩn danh | Năm học | Ngành / Nhóm đối tượng | Nguồn tuyển | Thiết bị (V1 → V2) | Hoàn tất Vòng 1 | Hoàn tất Vòng 2 |
|---|---|---|---|---|---|---|
| `SV-01` | Năm 4 trở lên | Giao thông và Năng lượng | Sinh viên ngoài nhóm | Laptop / PC → Laptop / PC | ✅ | ✅ |
| `SV-02` | Năm 3 | Kinh tế | Sinh viên ngoài nhóm | Laptop / PC → Laptop / PC | ✅ | ✅ |
| `SV-03` | Năm 3 | CNTT | Sinh viên ngoài nhóm | Laptop / PC → Laptop / PC | ✅ | ✅ |
| `SV-04` | Năm 4 trở lên | Y dược | Sinh viên ngoài nhóm | Laptop / PC → Máy tính bảng | ✅ | ✅ |
| `SV-05` | Năm 4 trở lên | Điện – Điện tử | Sinh viên ngoài nhóm | Laptop / PC → Laptop / PC | ✅ | ✅ |
| `SV-06` | Năm 1 | Công nghệ thực phẩm | Sinh viên ngoài nhóm | Laptop / PC → Laptop / PC | ✅ | ✅ |
| `SV-07` | Năm 1 | Xã hội học | Sinh viên ngoài nhóm | Laptop / PC → Điện thoại | ✅ | ✅ |
| `SV-08` | Năm 4 trở lên | Kinh doanh quốc tế | Sinh viên ngoài nhóm | Điện thoại → Điện thoại | ✅ | ✅ |
| `SV-09` | Năm 4 trở lên | CNTT | Sinh viên ngoài nhóm | Laptop / PC → Laptop / PC | ✅ | ✅ |
| `SV-10` | Năm 4 trở lên | Kinh tế | Sinh viên ngoài nhóm | Laptop / PC → Laptop / PC | ✅ | ✅ |

### 6.2. Biên bản quan sát & Tổng hợp phản hồi Vòng 1 → Cải tiến

| Mã phản hồi | Tác vụ liên quan | Số người gặp / góp ý | Mô tả vướng mắc thực tế | Hành động cải tiến đã triển khai | PR / Commit SHA |
|---|---|---:|---|---|---|
| `FB-01` | `T5` (Xem lại bài & Lịch sử) | 5/10 lúng túng (`SV-02,03,04,06,07`) | Nút sang Xem lại bài làm và Lịch sử thi khó thấy; tab lọc "Chỉ câu sai" dễ bị bỏ qua | **`I1`**: bổ sung bộ lọc phân đoạn nổi bật và CTA xem lại/lịch sử rõ hơn trên trang kết quả | `frontend#29`, `frontend#30` (`a8640d5`, `906c062`) |
| `FB-02` | `T4` (Đọc kết quả CEFR) | 4/10 lúng túng (`SV-02,04,06,07`) | Thông số kỹ thuật (`θ`, `SE`, "độ tin cậy") khó hiểu với sinh viên ngoài CNTT | **`I2`**: thêm chú giải tiếng Việt cho mức độ tin cậy, `θ`, `SE` và khoảng tin cậy 95% | `frontend#29`, `frontend#30` (`a8640d5`, `906c062`) |
| `FB-03` | `T1` (Đổi mật khẩu lần đầu) | 2/10 góp ý (`SV-01, SV-09`) | Chưa thấy ngay quy tắc mật khẩu mạnh nào đã đạt khi đang nhập | **`I3`**: tích hợp `PasswordChecklist` kiểm tra thời gian thực | `frontend#29` (`a8640d5`) |
| `FB-04` | `T3` (Làm bài thi CAT) | 1/10 lúng túng (`SV-05`) | Thiếu cảnh báo nổi bật khi sắp hết giờ; thiếu trạng thái tải khi chuyển câu làm bấm đúp | **`I4`**: thêm nhãn cảnh báo `≤ 60 giây`, overlay chờ chuyển câu và khóa `useRef` chống gửi đúp | `frontend#29` (`a8640d5`) |
| `FB-05` | `T2` (Chọn kỳ thi mở) | 2/10 lúng túng (`SV-01, SV-03`) | Thẻ kỳ thi hơi mờ, chưa nhận biết nhanh kỳ đang mở | **`I5`**: chuẩn hóa nhãn trạng thái kỳ thi trực quan hơn | `frontend#29` (`a8640d5`) |

### 6.3. Bảng so sánh định lượng Trước – Sau (chép sang Mục 8.3 báo cáo)

| Chỉ số | Vòng 1 (`14–15/12`) | Vòng 2 (`16/12`) | Thay đổi (`Δ`) | Ngưỡng cam kết (M12/M13) |
|---|---|---|---|---|
| Số người dùng thực hoàn tất | `10` | `10` (`N_paired = 10`) | — | `≥ 10` |
| Tỉ lệ hoàn thành tác vụ (*Task Success Rate*) | `100,0%` (`50/50`) | `100,0%` (`40/40`) | `0,0%` | `≥ 90%` |
| Tỉ lệ hoàn thành dễ dàng (không lúng túng) | `74,0%` (`37/50`; riêng `T2–T5`: `70,0%`) | **`97,5%` (`39/40`)** | **`+23,5%`** (`+27,5%` trên `T2–T5`) | Tham khảo |
| Điểm SUS trung bình (`± SD`) | `83,75 ± 6,26` | **`85,00 ± 5,00`** | **`+1,25`** (`7/10` tăng điểm) | `≥ 80` |
| Mức cảm nhận cải tiến (`[R2-DELTA]`, 1–5) | — | **`4,50 / 5,00`** | — | Tham khảo |
| Số phiên thi Production `COMPLETED` (CSDL) | `10 / 10` (`Kỳ thi thử lần 1`) | `10 / 10` (`Kỳ thi thử lần 2`) | Tổng `20 / 20` (`100%`) | Đối chiếu khách quan |
| Số câu hỏi trung bình / phiên (từ CSDL) | `17,80` (`15–21`) | `18,40` (`17–20`) | TB chung **`18,10`** câu | `≤ 20` |
| Thời gian làm bài trung bình (phút, từ CSDL) | `3,81` (trung vị `3,07`) | `1,85` (trung vị `1,22`) | `−1,96` phút | Tham khảo |
| Tỉ lệ phiên dừng do `SE < 0,45` (từ CSDL) | `80,0%` (`8/10`; `2/10` `ITEM_BANK_BOUNDARY`) | `80,0%` (`8/10`; `2/10` `ITEM_BANK_BOUNDARY`) | `80,0%` (`16/20` phiên thật) | Mô phỏng `≥ 85%` (đạt `98,5%`) |

*(Ghi chú minh bạch cho Mục 9.3: Do Vòng 2 thực hiện theo PA-1 trên cùng nhóm người tham gia Vòng 1 trong khung 3 ngày, kết quả Vòng 2 có chịu ảnh hưởng một phần bởi hiệu ứng quen giao diện (*learning effect*), đồng thời thực nghiệm chưa bao phủ vai trò Giảng viên).*
