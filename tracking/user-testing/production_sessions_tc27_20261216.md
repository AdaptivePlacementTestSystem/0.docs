# Dữ liệu Đối chiếu PostgreSQL Production — Thực nghiệm TC2.7 (`16/12/2026`)

> **Nguồn:** Truy vấn trực tiếp trên container `apt-production-postgres-1` (CSDL `placement_test_db`, máy chủ Production) trong giao dịch `BEGIN READ ONLY; ... ROLLBACK;` lúc `15:33` ngày `16/12/2026`. Không trích xuất email, họ tên, token hay thông tin định danh cá nhân.

---

## 1. Danh sách kỳ thi trên Production tại thời điểm chốt số liệu

| STT | Tên kỳ thi | Trạng thái | Thời lượng | Khung giờ mở (`Asia/Ho_Chi_Minh`) | Tổng phiên | Phiên `COMPLETED` |
|---:|---|---|---:|---|---:|---:|
| 1 | `Kỳ thi xếp lớp mẫu (dữ liệu giả)` | `OPEN` | 45 phút | `2026-12-14 16:32` → `2026-12-15 17:32` | `0` | `0` |
| 2 | `Kỳ thi thử lần 1` | `SCHEDULED` | 45 phút | `2026-12-14 18:00` → `2026-12-23 09:00` | `10` | `10` |
| 3 | `Kỳ thi thử lần 2` | `SCHEDULED` | 45 phút | `2026-12-16 13:00` → `2026-12-23 12:24` | `10` | `10` |

*(Ghi chú: trạng thái `SCHEDULED` trong bảng `exam_rounds` phản ánh trạng thái lưu tĩnh do hệ thống chuyển trạng thái lười (lazy transition) khi đọc/vào thi hoặc thời điểm mở hiển thị theo cấu hình kỳ).*

---

## 2. Kiểm tra ngân hàng câu hỏi Production (`OBS-03` & Lời giải)

### 2.1. Tổng quan nguồn lô
| Tên lô (`item_batches.name`) | Nguồn (`source`) | Số câu `FINAL_APPROVED` | Tỉ lệ có lời giải (`explanations`) | Dữ liệu giả `OBS-03` |
|---|---|---:|---:|---:|
| `CLOTH Gold Pool (Seed)` | `IMPORTED` | `567` | `567 / 567` (`100%`) | `0` |
| `M9 Final 1 (Vocab A2)` | `AI_GENERATED` | `10` | `10 / 10` (`100%`) | `0` |
| **Tổng cộng Production** | — | **`577`** | **`577 / 577` (`100%`)** | **`0`** |

### 2.2. Phân bố theo bậc CEFR & Kỹ năng (`FINAL_APPROVED`)
| Bậc CEFR | `VOCABULARY` | `GRAMMAR` | Tổng cộng |
|---|---:|---:|---:|
| `A1` | 80 | 80 | 160 |
| `A2` | 90 | 80 | 170 |
| `B1` | 80 | 80 | 160 |
| `B2` | 80 | 7 | 87 |
| **Tổng cộng** | **330** | **247** | **577** |

---

## 3. Chi tiết 20 phiên thi ẩn danh trên Production

| Kỳ thi | STT phiên | Trạng thái | Lý do dừng | Số câu đã làm | Thời gian (giây) | `θ` cuối | `SE` cuối | Bậc CEFR | Độ tin cậy | Giờ bắt đầu (VN) |
|---|---:|---|---|---:|---:|---:|---:|---|---|---|
| `Kỳ thi thử lần 1` | 1 | `COMPLETED` | `ITEM_BANK_BOUNDARY` | 19 | 389.9 | 1.619 | 0.457 | `B2` | `MEDIUM` | `2026-12-14 21:41` |
| `Kỳ thi thử lần 1` | 2 | `COMPLETED` | `SE_THRESHOLD` | 18 | 477.1 | -0.241 | 0.445 | `A2` | `HIGH` | `2026-12-14 22:22` |
| `Kỳ thi thử lần 1` | 3 | `COMPLETED` | `SE_THRESHOLD` | 17 | 275.1 | 0.166 | 0.449 | `B1` | `HIGH` | `2026-12-14 22:42` |
| `Kỳ thi thử lần 1` | 4 | `COMPLETED` | `ITEM_BANK_BOUNDARY` | 15 | 536.5 | 1.685 | 0.509 | `B2` | `MEDIUM` | `2026-12-14 22:49` |
| `Kỳ thi thử lần 1` | 5 | `COMPLETED` | `SE_THRESHOLD` | 17 | 213.2 | 0.588 | 0.450 | `B1` | `HIGH` | `2026-12-15 11:52` |
| `Kỳ thi thử lần 1` | 6 | `COMPLETED` | `SE_THRESHOLD` | 17 | 155.6 | 0.048 | 0.449 | `B1` | `HIGH` | `2026-12-15 12:07` |
| `Kỳ thi thử lần 1` | 7 | `COMPLETED` | `SE_THRESHOLD` | 19 | 85.1 | -1.512 | 0.439 | `A1` | `HIGH` | `2026-12-16 00:10` |
| `Kỳ thi thử lần 1` | 8 | `COMPLETED` | `SE_THRESHOLD` | 17 | 61.8 | -3.287 | 0.437 | `PRE_A1` | `HIGH` | `2026-12-16 00:14` |
| `Kỳ thi thử lần 1` | 9 | `COMPLETED` | `SE_THRESHOLD` | 21 | 50.2 | -1.494 | 0.446 | `A1` | `HIGH` | `2026-12-16 00:16` |
| `Kỳ thi thử lần 1` | 10 | `COMPLETED` | `SE_THRESHOLD` | 18 | 43.3 | -1.015 | 0.448 | `A1` | `HIGH` | `2026-12-16 00:17` |
| `Kỳ thi thử lần 2` | 1 | `COMPLETED` | `SE_THRESHOLD` | 18 | 66.3 | -1.383 | 0.444 | `A1` | `HIGH` | `2026-12-16 13:28` |
| `Kỳ thi thử lần 2` | 2 | `COMPLETED` | `SE_THRESHOLD` | 19 | 35.2 | -2.420 | 0.446 | `PRE_A1` | `HIGH` | `2026-12-16 13:29` |
| `Kỳ thi thử lần 2` | 3 | `COMPLETED` | `ITEM_BANK_BOUNDARY` | 18 | 25.4 | -2.578 | 0.494 | `PRE_A1` | `MEDIUM` | `2026-12-16 13:30` |
| `Kỳ thi thử lần 2` | 4 | `COMPLETED` | `SE_THRESHOLD` | 18 | 25.2 | -1.217 | 0.449 | `A1` | `HIGH` | `2026-12-16 13:31` |
| `Kỳ thi thử lần 2` | 5 | `COMPLETED` | `ITEM_BANK_BOUNDARY` | 20 | 26.9 | -2.511 | 0.465 | `PRE_A1` | `MEDIUM` | `2026-12-16 13:32` |
| `Kỳ thi thử lần 2` | 6 | `COMPLETED` | `SE_THRESHOLD` | 18 | 316.7 | 0.850 | 0.442 | `B1` | `HIGH` | `2026-12-16 13:54` |
| `Kỳ thi thử lần 2` | 7 | `COMPLETED` | `SE_THRESHOLD` | 20 | 192.0 | 3.143 | 0.437 | `C1_PLUS` | `HIGH` | `2026-12-16 14:41` |
| `Kỳ thi thử lần 2` | 8 | `COMPLETED` | `SE_THRESHOLD` | 18 | 169.8 | 1.041 | 0.449 | `B2` | `HIGH` | `2026-12-16 14:50` |
| `Kỳ thi thử lần 2` | 9 | `COMPLETED` | `SE_THRESHOLD` | 18 | 175.1 | 0.515 | 0.443 | `B1` | `HIGH` | `2026-12-16 14:57` |
| `Kỳ thi thử lần 2` | 10 | `COMPLETED` | `SE_THRESHOLD` | 17 | 79.9 | 0.009 | 0.447 | `B1` | `HIGH` | `2026-12-16 15:03` |

---

## 4. Tổng hợp chỉ số phiên thi theo từng đợt và ghép cặp

| Chỉ số | Kỳ thi thử lần 1 | Kỳ thi thử lần 2 | Tổng cộng (2 đợt) |
|---|---:|---:|---:|
| Số sinh viên duy nhất hoàn tất | 10 | 10 | 10 (10/10 tham gia cả 2 vòng) |
| Số phiên `COMPLETED` | 10 / 10 (`100%`) | 10 / 10 (`100%`) | **20 / 20 (`100%`)** |
| Số phiên dừng `SE_THRESHOLD` | 8 / 10 (`80,0%`) | 8 / 10 (`80,0%`) | **16 / 20 (`80,0%`)** |
| Số phiên dừng `ITEM_BANK_BOUNDARY` | 2 / 10 (`20,0%`) | 2 / 10 (`20,0%`) | **4 / 20 (`20,0%`)** |
| Số phiên `ABANDONED` / `TIMEOUT` / `MAX_ITEMS_REACHED` | 0 | 0 | **0** |
| Số câu hỏi trung bình (`min–max`) | 17,80 (`15–21`) | 18,40 (`17–20`) | **18,10 (`15–21`)** |
| Thời gian trung bình (phút) | 3,81 (trung vị 3,07) | 1,85 (trung vị 1,22) | **2,83** |
| `SE` trung bình cuối phiên | 0,453 | 0,451 | **0,452** |
| Số phiên `HIGH` / `MEDIUM` confidence | 8 / 2 | 8 / 2 | **16 / 4** |
