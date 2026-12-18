# Minh chứng Truy vấn Chỉ đọc CSDL PostgreSQL Production — Thực nghiệm Người dùng (TC2.7)

## Thông tin hồ sơ

| Thuộc tính | Nội dung |
|---|---|
| **Đề tài / Nhóm thực hiện** | Hệ thống Kiểm tra Xếp lớp Tiếng Anh Thích ứng (CAT–Rasch) — Nhóm 06 TLCN |
| **Tiêu chí phục vụ** | Rubric `TC2.7` (Thực nghiệm người dùng thực tế — Mức 5) & Gate `G7`; đối chiếu `TC2.2` (sản phẩm chạy thật trên Production) |
| **Nguồn dữ liệu** | PostgreSQL Production (container `apt-production-postgres-1`, CSDL `placement_test_db`) |
| **Thời điểm trích xuất** | `17/12/2026 15:10:00 (UTC+7)` (sau khi hoàn tất cả 2 đợt thực nghiệm Vòng 1 và Vòng 2) |
| **Chế độ truy vấn** | Giao dịch chỉ đọc `BEGIN READ ONLY; ... ROLLBACK;` — bảo toàn nguyên vẹn 100% dữ liệu Production |
| **Quy ước ngày giờ & số liệu** | Mốc thời gian chính theo giờ Việt Nam `dd/mm/yyyy hh:mm:ss (UTC+7)` kèm cột đối chiếu `UTC gốc` làm tròn tới giây; thập phân dùng dấu phẩy `,` |
| **Cơ chế bảo vệ PII & ghép cặp** | Dữ liệu phiên thi được ẩn danh bằng **`P-01`..`P-10`** (sinh từ `student_id` theo thứ tự `MIN(started_at)`). Mã `P-01`..`P-10` bảo đảm ghép cặp chính xác cùng một tài khoản thí sinh giữa Đợt 1 và Đợt 2, **độc lập với thứ tự mã `SV-01`..`SV-10`** trên Google Forms |
| **Tên kỳ thi trên Production** | Hai kỳ thi thực nghiệm trên Production được cấu hình tên là **`Kỳ thi thử lần 1`** (Đợt 1) và **`Kỳ thi thử lần 2`** (Đợt 2) |
| **Hồ sơ liên quan cùng thư mục** | [README.md](README.md) \| [BAO_CAO_THUC_NGHIEM_TC27.md](BAO_CAO_THUC_NGHIEM_TC27.md) \| [KICH_BAN_THUC_NGHIEM_TC27.md](KICH_BAN_THUC_NGHIEM_TC27.md) |

> **Ghi chú đối chiếu tên kỳ thi:** Kịch bản mẫu ban đầu dự kiến lọc theo `WHERE name ILIKE '%thực nghiệm%'` (trả về `0` dòng khi đối chiếu thực tế), do khi vận hành trên Production hai kỳ thi được đặt tên là **`Kỳ thi thử lần 1`** và **`Kỳ thi thử lần 2`**. Vì vậy toàn bộ các truy vấn thống kê thực nghiệm bên dưới lọc tường minh theo `r.name IN ('Kỳ thi thử lần 1', 'Kỳ thi thử lần 2')`.

---

## 1. Danh sách kỳ thi trên hệ thống Production (`exam_rounds`)

| ID kỳ thi (`id`) | Tên kỳ thi (`name`) | Trạng thái DB (`status`) | Thời điểm tạo (`UTC+7`) | Thời điểm tạo (`UTC gốc`) | Tổng phiên | Phiên `COMPLETED` |
|---|---|---|---|---|---:|---:|
| `18ff3a41-953d-4d2d-8ae6-a0261967d0cb` | `Kỳ thi xếp lớp mẫu (dữ liệu giả)` | `OPEN` | `14/12/2026 17:32:09` | `2026-12-14 10:32:09+00` | `0` | `0` |
| `84732c2c-a67a-4aa6-8b5d-63ff656a479f` | `Kỳ thi thử lần 1` | `SCHEDULED` | `14/12/2026 17:40:11` | `2026-12-14 10:40:11+00` | `10` | `10` |
| `e6432981-6690-4448-8e12-cdc8a71d9b6a` | `Kỳ thi thử lần 2` | `SCHEDULED` | `16/12/2026 12:24:13` | `2026-12-16 05:24:13+00` | `10` | `10` |

> **Giải thích kỹ thuật cột `status = 'SCHEDULED'`:** Hệ thống áp dụng chuyển trạng thái lười (*lazy transition*) dựa trên khung giờ mở/đóng thực tế:
> - **`Kỳ thi thử lần 1`:** mở từ `14/12/2026 18:00:00` đến `23/12/2026 09:00:00 (UTC+7)` (`2026-12-14 11:00:00+00` – `2026-12-23 02:00:00+00`).
> - **`Kỳ thi thử lần 2`:** mở từ `16/12/2026 13:00:00` đến `23/12/2026 12:24:00 (UTC+7)` (`2026-12-16 06:00:00+00` – `2026-12-23 05:24:00+00`).

---

## 2. Trạng thái Ngân hàng câu hỏi Production (`OBS-03` & Lời giải)

### 2.1. Tổng quan nguồn lô câu hỏi `FINAL_APPROVED`

| Tên lô (`item_batches.name`) | Nguồn (`source`) | Số câu `FINAL_APPROVED` | Tỉ lệ có lời giải (`explanations`) | Dữ liệu giả `OBS-03` |
|---|---|---:|---:|---:|
| `CLOTH Gold Pool (Seed)` | `IMPORTED` | `567` | `567 / 567` (`100,0%`) | `0` |
| `M9 Final 1 (Vocab A2)` | `AI_GENERATED` | `10` | `10 / 10` (`100,0%`) | `0` |
| **Tổng cộng Production** | — | **`577`** | **`577 / 577` (`100,0%`)** | **`0`** |

### 2.2. Phân bố câu hỏi `FINAL_APPROVED` theo bậc CEFR & Kỹ năng

| Bậc CEFR | Từ vựng (`VOCABULARY`) | Ngữ pháp (`GRAMMAR`) | Tổng cộng | Tỉ lệ (%) |
|---|---:|---:|---:|---:|
| `A1` | 80 | 80 | 160 | `27,7%` |
| `A2` | 90 | 80 | 170 | `29,5%` |
| `B1` | 80 | 80 | 160 | `27,7%` |
| `B2` | 80 | 7 | 87 | `15,1%` |
| **Tổng cộng** | **330** | **247** | **577** | **`100,0%`** |

---

## 3. Chi tiết 20 phiên thi thực nghiệm trên Production (ẩn danh `P-01`..`P-10`)

> Toàn bộ 20/20 phiên đạt trạng thái `COMPLETED`, không có phiên bỏ dở (`ABANDONED`) hay quá giờ (`TIMEOUT`).

| Kỳ thi | Mã ẩn danh (DB) | Trạng thái | Lý do dừng CAT | Số câu | Thời lượng (giây) | TB mỗi câu (giây) | `θ` cuối | `SE` cuối | Bậc CEFR | Độ tin cậy | Bắt đầu (`UTC+7`) | Bắt đầu (`UTC gốc`) |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|---|---|
| `Kỳ thi thử lần 1` | `P-01` | `COMPLETED` | `ITEM_BANK_BOUNDARY` | 19 | 390 | 19,5 | 1,619 | 0,457 | `B2` | `MEDIUM` | `14/12/2026 21:41:28` | `2026-12-14 14:41:28+00` |
| `Kỳ thi thử lần 1` | `P-02` | `COMPLETED` | `SE_THRESHOLD` | 18 | 477 | 25,2 | -0,241 | 0,445 | `A2` | `HIGH` | `14/12/2026 22:22:42` | `2026-12-14 15:22:42+00` |
| `Kỳ thi thử lần 1` | `P-03` | `COMPLETED` | `SE_THRESHOLD` | 17 | 275 | 15,9 | 0,166 | 0,449 | `B1` | `HIGH` | `14/12/2026 22:42:15` | `2026-12-14 15:42:15+00` |
| `Kỳ thi thử lần 1` | `P-04` | `COMPLETED` | `ITEM_BANK_BOUNDARY` | 15 | 537 | 35,0 | 1,685 | 0,509 | `B2` | `MEDIUM` | `14/12/2026 22:49:50` | `2026-12-14 15:49:50+00` |
| `Kỳ thi thử lần 1` | `P-05` | `COMPLETED` | `SE_THRESHOLD` | 17 | 213 | 12,2 | 0,588 | 0,450 | `B1` | `HIGH` | `15/12/2026 11:52:13` | `2026-12-15 04:52:13+00` |
| `Kỳ thi thử lần 1` | `P-06` | `COMPLETED` | `SE_THRESHOLD` | 17 | 156 | 8,8 | 0,048 | 0,449 | `B1` | `HIGH` | `15/12/2026 12:07:25` | `2026-12-15 05:07:25+00` |
| `Kỳ thi thử lần 1` | `P-07` | `COMPLETED` | `SE_THRESHOLD` | 19 | 380 | 20,0 | -1,512 | 0,439 | `A1` | `HIGH` | `15/12/2026 16:10:23` | `2026-12-15 09:10:23+00` |
| `Kỳ thi thử lần 1` | `P-08` | `COMPLETED` | `SE_THRESHOLD` | 17 | 217 | 12,8 | -3,287 | 0,437 | `PRE_A1` | `HIGH` | `15/12/2026 16:14:10` | `2026-12-15 09:14:10+00` |
| `Kỳ thi thử lần 1` | `P-09` | `COMPLETED` | `SE_THRESHOLD` | 21 | 412 | 19,6 | -1,494 | 0,446 | `A1` | `HIGH` | `15/12/2026 16:16:11` | `2026-12-15 09:16:11+00` |
| `Kỳ thi thử lần 1` | `P-10` | `COMPLETED` | `SE_THRESHOLD` | 18 | 350 | 19,4 | -1,015 | 0,448 | `A1` | `HIGH` | `15/12/2026 16:17:53` | `2026-12-15 09:17:53+00` |
| `Kỳ thi thử lần 2` | `P-07` | `COMPLETED` | `SE_THRESHOLD` | 18 | 246 | 13,7 | -1,383 | 0,444 | `A1` | `HIGH` | `16/12/2026 13:28:05` | `2026-12-16 06:28:05+00` |
| `Kỳ thi thử lần 2` | `P-08` | `COMPLETED` | `SE_THRESHOLD` | 19 | 335 | 17,6 | -2,420 | 0,446 | `PRE_A1` | `HIGH` | `16/12/2026 13:29:32` | `2026-12-16 06:29:32+00` |
| `Kỳ thi thử lần 2` | `P-09` | `COMPLETED` | `ITEM_BANK_BOUNDARY` | 18 | 250 | 13,9 | -2,578 | 0,494 | `PRE_A1` | `MEDIUM` | `16/12/2026 13:30:23` | `2026-12-16 06:30:23+00` |
| `Kỳ thi thử lần 2` | `P-10` | `COMPLETED` | `SE_THRESHOLD` | 18 | 291 | 16,2 | -1,217 | 0,449 | `A1` | `HIGH` | `16/12/2026 13:31:14` | `2026-12-16 06:31:14+00` |
| `Kỳ thi thử lần 2` | `P-06` | `COMPLETED` | `ITEM_BANK_BOUNDARY` | 20 | 278 | 13,9 | -2,511 | 0,465 | `PRE_A1` | `MEDIUM` | `16/12/2026 13:32:05` | `2026-12-16 06:32:05+00` |
| `Kỳ thi thử lần 2` | `P-04` | `COMPLETED` | `SE_THRESHOLD` | 18 | 317 | 17,1 | 0,850 | 0,442 | `B1` | `HIGH` | `16/12/2026 13:54:58` | `2026-12-16 06:54:58+00` |
| `Kỳ thi thử lần 2` | `P-03` | `COMPLETED` | `SE_THRESHOLD` | 20 | 192 | 9,0 | 3,143 | 0,437 | `C1_PLUS` | `HIGH` | `16/12/2026 14:41:01` | `2026-12-16 07:41:01+00` |
| `Kỳ thi thử lần 2` | `P-01` | `COMPLETED` | `SE_THRESHOLD` | 18 | 170 | 9,0 | 1,041 | 0,449 | `B2` | `HIGH` | `16/12/2026 14:50:41` | `2026-12-16 07:50:41+00` |
| `Kỳ thi thử lần 2` | `P-05` | `COMPLETED` | `SE_THRESHOLD` | 18 | 175 | 9,3 | 0,515 | 0,443 | `B1` | `HIGH` | `16/12/2026 14:57:18` | `2026-12-16 07:57:18+00` |
| `Kỳ thi thử lần 2` | `P-02` | `COMPLETED` | `SE_THRESHOLD` | 17 | 284 | 16,7 | 0,009 | 0,447 | `B1` | `HIGH` | `16/12/2026 15:03:18` | `2026-12-16 08:03:18+00` |

---

## 4. Tổng hợp chỉ số theo kỳ thi & ghép cặp 2 đợt

### 4.1. Kết quả tổng hợp chuẩn theo từng kỳ thi (SQL)

| Kỳ thi | Tổng phiên | Phiên `COMPLETED` | Số câu TB | Số câu nhỏ nhất | Số câu lớn nhất | Thời gian TB (phút) | Dừng `SE_THRESHOLD` | Dừng `MAX_ITEMS_REACHED` | Dừng `ITEM_BANK_BOUNDARY` | Dừng `TIMEOUT` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Kỳ thi thử lần 1` | 10 | 10 | 17,80 | 15 | 21 | 5,7 | 8 | 0 | 2 | 0 |
| `Kỳ thi thử lần 2` | 10 | 10 | 18,40 | 17 | 20 | 4,2 | 8 | 0 | 2 | 0 |

### 4.2. Tổng hợp chỉ số ghép cặp 2 đợt (đối chiếu báo cáo trước – sau)

| Chỉ số | Kỳ thi thử lần 1 (`14–15/12`) | Kỳ thi thử lần 2 (`16/12`) | Tổng hợp 2 đợt |
|---|---:|---:|---:|
| Số sinh viên duy nhất hoàn tất | `10` | `10` | **`10`** (`10/10` tham gia cả 2 vòng) |
| Số phiên `COMPLETED` | `10 / 10` (`100,0%`) | `10 / 10` (`100,0%`) | **`20 / 20` (`100,0%`)** |
| Số phiên dừng `SE_THRESHOLD` | `8 / 10` (`80,0%`) | `8 / 10` (`80,0%`) | **`16 / 20` (`80,0%`)** |
| Số phiên dừng `ITEM_BANK_BOUNDARY` | `2 / 10` (`20,0%`) | `2 / 10` (`20,0%`) | **`4 / 20` (`20,0%`)** |
| Số phiên `ABANDONED` / `TIMEOUT` / `MAX_ITEMS_REACHED` | `0` | `0` | **`0`** |
| Số câu hỏi trung bình (`min–max`) | `17,80` (`15–21`) | `18,40` (`17–20`) | **`18,10` (`15–21`)** |
| Thời gian làm bài trung bình (trung vị) | `5,68` phút (`6,08` phút) | `4,23` phút (`4,40` phút) | **`4,95` phút (`4,68` phút)** |
| Sai số chuẩn `SE` trung bình cuối phiên | `0,453` | `0,451` | **`0,452`** |
| Phân bố độ tin cậy (`HIGH` / `MEDIUM`) | `8 / 2` | `8 / 2` | **`16 / 4`** |

---

## 5. Phân phối kết quả xếp bậc CEFR theo kỳ thi

| Kỳ thi | Bậc CEFR | Số sinh viên | Tỉ lệ (%) |
|---|---|---:|---:|
| `Kỳ thi thử lần 1` | `PRE_A1` | 1 | `10,0%` |
| `Kỳ thi thử lần 1` | `A1` | 3 | `30,0%` |
| `Kỳ thi thử lần 1` | `A2` | 1 | `10,0%` |
| `Kỳ thi thử lần 1` | `B1` | 3 | `30,0%` |
| `Kỳ thi thử lần 1` | `B2` | 2 | `20,0%` |
| **Tổng `Kỳ thi thử lần 1`** | — | **10** | **`100,0%`** |
| `Kỳ thi thử lần 2` | `PRE_A1` | 3 | `30,0%` |
| `Kỳ thi thử lần 2` | `A1` | 2 | `20,0%` |
| `Kỳ thi thử lần 2` | `B1` | 3 | `30,0%` |
| `Kỳ thi thử lần 2` | `B2` | 1 | `10,0%` |
| `Kỳ thi thử lần 2` | `C1_PLUS` | 1 | `10,0%` |
| **Tổng `Kỳ thi thử lần 2`** | — | **10** | **`100,0%`** |

---

## 6. Phụ lục — Bộ câu truy vấn SQL chỉ đọc tái lập

```sql
-- 1. Kiểm tra ngân hàng câu hỏi Production (OBS-03 & lời giải)
BEGIN READ ONLY;
SELECT b.name, b.source,
       COUNT(i.id) AS final_approved_count,
       COUNT(e.id) AS with_explanation
FROM item_batches b
JOIN items i ON i.batch_id = b.id
LEFT JOIN explanations e ON e.item_id = i.id
WHERE i.status = 'FINAL_APPROVED'
GROUP BY b.id, b.name, b.source
ORDER BY final_approved_count DESC, b.name;

SELECT i.cefr_target, i.skill, COUNT(*) AS cnt
FROM items i
WHERE i.status = 'FINAL_APPROVED'
GROUP BY i.cefr_target, i.skill
ORDER BY i.cefr_target, i.skill;
ROLLBACK;

-- 2. Kiểm tra danh sách kỳ thi trên Production
BEGIN READ ONLY;
SELECT id, name, status, created_at
FROM exam_rounds
WHERE name ILIKE '%thực nghiệm%'
ORDER BY created_at;

SELECT r.id, r.name, r.status, r.created_at,
       COUNT(s.id) AS total_sessions,
       COUNT(s.id) FILTER (WHERE s.status = 'COMPLETED') AS completed_sessions
FROM exam_rounds r
LEFT JOIN test_sessions s ON s.exam_round_id = r.id
GROUP BY r.id, r.name, r.status, r.created_at
ORDER BY r.created_at;
ROLLBACK;

-- 3. Chi tiết từng phiên thi thực nghiệm (ẩn danh P-01..P-10 theo student_id)
BEGIN READ ONLY;
WITH student_map AS (
  SELECT
    s.student_id,
    'P-' || LPAD(ROW_NUMBER() OVER (ORDER BY MIN(s.started_at))::text, 2, '0') AS ma_sv_tam
  FROM test_sessions s
  JOIN exam_rounds r ON r.id = s.exam_round_id
  WHERE r.name IN ('Kỳ thi thử lần 1', 'Kỳ thi thử lần 2')
  GROUP BY s.student_id
)
SELECT
  r.name                                              AS ky_thi,
  sm.ma_sv_tam                                        AS ma_an_danh_db,
  s.status                                            AS trang_thai,
  s.stopping_reason                                   AS ly_do_dung,
  COUNT(sr.id)                                        AS so_cau,
  ROUND(EXTRACT(EPOCH FROM (s.completed_at - s.started_at))::numeric, 0) AS thoi_gian_giay,
  ROUND(AVG(sr.response_time_ms)::numeric / 1000, 1)  AS tg_tb_moi_cau_giay,
  ROUND(s.theta_final::numeric, 3)                    AS theta,
  ROUND(s.se_final::numeric, 3)                       AS se,
  lp.cefr_level                                       AS cefr,
  lp.cefr_confidence                                  AS do_tin_cay,
  s.started_at                                        AS bat_dau
FROM test_sessions s
JOIN exam_rounds r            ON r.id = s.exam_round_id
JOIN student_map sm           ON sm.student_id = s.student_id
LEFT JOIN session_responses sr ON sr.session_id = s.id
LEFT JOIN language_profiles lp ON lp.test_session_id = s.id
WHERE r.name IN ('Kỳ thi thử lần 1', 'Kỳ thi thử lần 2')
GROUP BY r.name, sm.ma_sv_tam, s.id, lp.cefr_level, lp.cefr_confidence
ORDER BY r.name, s.started_at;
ROLLBACK;

-- 4. Tổng hợp theo từng kỳ thi
BEGIN READ ONLY;
WITH per_session AS (
  SELECT s.id, r.name AS ky_thi, s.status, s.stopping_reason,
         COUNT(sr.id) AS so_cau,
         EXTRACT(EPOCH FROM (s.completed_at - s.started_at)) AS tg
  FROM test_sessions s
  JOIN exam_rounds r ON r.id = s.exam_round_id
  LEFT JOIN session_responses sr ON sr.session_id = s.id
  WHERE r.name IN ('Kỳ thi thử lần 1', 'Kỳ thi thử lần 2')
  GROUP BY s.id, r.name
)
SELECT
  ky_thi,
  COUNT(*)                                                    AS tong_phien,
  COUNT(*) FILTER (WHERE status = 'COMPLETED')                AS phien_hoan_thanh,
  ROUND(AVG(so_cau) FILTER (WHERE status = 'COMPLETED'), 2)   AS so_cau_tb,
  MIN(so_cau) FILTER (WHERE status = 'COMPLETED')             AS so_cau_min,
  MAX(so_cau) FILTER (WHERE status = 'COMPLETED')             AS so_cau_max,
  ROUND((AVG(tg) FILTER (WHERE status = 'COMPLETED'))::numeric / 60, 1) AS tg_tb_phut,
  COUNT(*) FILTER (WHERE stopping_reason = 'SE_THRESHOLD')        AS dung_do_se,
  COUNT(*) FILTER (WHERE stopping_reason = 'MAX_ITEMS_REACHED')   AS dung_do_25_cau,
  COUNT(*) FILTER (WHERE stopping_reason = 'ITEM_BANK_BOUNDARY')  AS dung_do_bien_ngan_hang,
  COUNT(*) FILTER (WHERE stopping_reason = 'TIMEOUT')             AS dung_do_het_gio
FROM per_session
GROUP BY ky_thi
ORDER BY ky_thi;
ROLLBACK;

-- 5. Tổng hợp ghép cặp (2 chữ số thập phân, trung vị & SE trung bình)
BEGIN READ ONLY;
WITH per_session AS (
  SELECT r.name AS ky_thi,
         COUNT(sr.id) AS so_cau,
         EXTRACT(EPOCH FROM (s.completed_at - s.started_at)) AS tg_sec,
         s.se_final
  FROM test_sessions s
  JOIN exam_rounds r ON r.id = s.exam_round_id
  LEFT JOIN session_responses sr ON sr.session_id = s.id
  WHERE r.name IN ('Kỳ thi thử lần 1', 'Kỳ thi thử lần 2')
    AND s.status = 'COMPLETED'
  GROUP BY s.id, r.name, s.se_final
)
SELECT
  COALESCE(ky_thi, 'TONG_CONG') AS ky_thi,
  COUNT(*) AS n,
  ROUND(AVG(so_cau)::numeric, 2) AS avg_items,
  MIN(so_cau) AS min_items,
  MAX(so_cau) AS max_items,
  ROUND((AVG(tg_sec) / 60.0)::numeric, 2) AS avg_min_2dp,
  ROUND((PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY tg_sec) / 60.0)::numeric, 2) AS median_min_2dp,
  ROUND(AVG(se_final)::numeric, 3) AS avg_se
FROM per_session
GROUP BY ROLLUP(ky_thi)
ORDER BY ky_thi NULLS LAST;
ROLLBACK;

-- 6. Phân phối bậc CEFR theo kỳ thi
BEGIN READ ONLY;
SELECT r.name AS ky_thi, lp.cefr_level AS cefr, COUNT(*) AS so_sv
FROM language_profiles lp
JOIN test_sessions s ON s.id = lp.test_session_id
JOIN exam_rounds r   ON r.id = s.exam_round_id
WHERE r.name IN ('Kỳ thi thử lần 1', 'Kỳ thi thử lần 2')
GROUP BY r.name, lp.cefr_level
ORDER BY r.name, lp.cefr_level;
ROLLBACK;
```
