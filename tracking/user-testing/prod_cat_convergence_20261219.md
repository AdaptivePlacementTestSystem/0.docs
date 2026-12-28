# Minh chứng Truy vấn Chỉ đọc CSDL PostgreSQL Production — Kiểm chứng Hội tụ `M7` (`19/12/2026`)

## Thông tin hồ sơ

| Thuộc tính | Nội dung |
|---|---|
| **Đề tài / Nhóm thực hiện** | Hệ thống Kiểm tra Xếp lớp Tiếng Anh Thích ứng (CAT–Rasch) — Nhóm 06 TLCN |
| **Chỉ số phục vụ** | `M6` (Số câu TB `≤ 20`), `M7` (Tỉ lệ hội tụ `SE_THRESHOLD ≥ 85%`), `C3` & `M11` (Ngân hàng `FINAL_APPROVED`, `100%` lời giải, `0` `OBS-03`) |
| **Nguồn dữ liệu** | PostgreSQL Production (`apt-production-postgres-1`, CSDL `placement_test_db`) |
| **Thời điểm trích xuất** | `19/12/2026 00:15:25 (UTC+7)` |
| **Chế độ truy vấn** | Giao dịch chỉ đọc `BEGIN READ ONLY; ... ROLLBACK;` — bảo toàn nguyên vẹn 100% dữ liệu Production |
| **Phạm vi & Tách biệt `TC2.7`** | Hồ sơ này ghi nhận snapshot **35 phiên `COMPLETED`** trên cả 3 kỳ (`Kỳ thi thử lần 1`, `Kỳ thi thử lần 2`, `Kỳ thi thử lần 3`) sau khi bổ sung 10 câu biên sạch `PRE_A1`/`C1_PLUS` (`4 PRE_A1`, `6 C1_PLUS`). **`Kỳ thi thử lần 3` (`15` phiên, `18–19/12/2026`, `14/15 = 93,33%` `SE_THRESHOLD`) do `15` sinh viên ngoài nhóm (sinh viên ngoài nhóm phát triển) thực hiện**, tách biệt với `20` phiên ghép cặp thực nghiệm người dùng thật `TC2.7` (`N = 10`, Vòng 1–2 và khảo sát SUS V1–V2) vẫn giữ nguyên tại [tc27_prod_query_20261217.md](tc27_prod_query_20261217.md). |
| **Bảo vệ PII** | Chỉ ghi nhận số liệu tổng hợp cấp lô/kỳ thi và phân bố CEFR, không lưu chi tiết từng phiên hay thông tin cá nhân thí sinh. |

---

## 1. Trạng thái Ngân hàng câu hỏi Production (`587 / 587` câu sạch)

### 1.1. Tổng hợp theo lô câu hỏi (`item_batches`)

| Tên lô (`name`) | Nguồn (`source`) | Trạng thái lô | Số câu `FINAL_APPROVED` | Có lời giải (`explanations`) | Dữ liệu giả `OBS-03` |
|---|---|---|---:|---:|---:|
| `CLOTH Gold Pool (Seed)` | `IMPORTED` | `DONE` | `567` | `567` | `0` |
| `M9 Final 1 (Vocab A2)` | `AI_GENERATED` | `DONE` | `10` | `10` | `0` |
| `Seed bổ sung PRE_A1 & C1_PLUS (từ Staging)` | `IMPORTED` | `DONE` | `10` | `10` | `0` |
| **Tổng cộng Production** | — | — | **`587`** | **`587` (`100%`)** | **`0`** |

### 1.2. Phân bố `FINAL_APPROVED` theo bậc CEFR & Kỹ năng

| Bậc CEFR | Từ vựng (`VOCABULARY`) | Ngữ pháp (`GRAMMAR`) | Tổng cộng | Độ khó `irt_b` (`min` → `max`) |
|---|---:|---:|---:|---|
| `PRE_A1` | 2 | 2 | **4** | `-2,40` → `-2,20` |
| `A1` | 80 | 80 | **160** | `-4,00` → `-2,70` |
| `A2` | 90 | 80 | **170** | `-2,67` → `-0,19` |
| `B1` | 80 | 80 | **160** | `0,00` → `2,62` |
| `B2` | 80 | 7 | **87** | `2,67` → `3,91` |
| `C1_PLUS` | 3 | 3 | **6** | `1,70` → `2,10` |
| **Tổng cộng** | **335** | **252** | **587** | `-4,00` → `3,91` |

---

## 2. Tổng hợp 35 phiên thi Production qua 3 kỳ (`M6`, `M7`)

| Kỳ thi (`exam_rounds.name`) | Trạng thái DB | Mở → Đóng (`UTC+7`) | Phiên `COMPLETED` | `SE_THRESHOLD` | `ITEM_BANK_BOUNDARY` | Tỉ lệ `SE_THRESHOLD` | Số câu TB (`min–max`) | Thời gian TB (trung vị) | `SE` cuối TB |
|---|---|---|---:|---:|---:|---:|---|---|---:|
| `Kỳ thi thử lần 1` | `SCHEDULED` | `14/12 18:00` → `23/12 09:00` | `10 / 10` | 8 | 2 | `80,00%` | `17,80` (`15–21`) | `5,68` phút (`6,08`p) | `0,4529` |
| `Kỳ thi thử lần 2` | `SCHEDULED` | `16/12 13:00` → `23/12 12:24` | `10 / 10` | 8 | 2 | `80,00%` | `18,40` (`17–20`) | `4,23` phút (`4,40`p) | `0,4514` |
| `Kỳ thi thử lần 3` | `SCHEDULED` | `18/12 23:35` → `22/12 23:30` | `15 / 15` | 14 | 1 | **`93,33%`** | `18,53` (`17–21`) | `3,36` phút (`1,87`p) | `0,4466` |
| **Tổng cộng Production** | — | — | **`35 / 35` (`100%`)** | **`30`** | **`5`** | **`85,71%`** ✅ | **`18,29` (`15–21`)** | `4,27` phút (`3,61`p) | **`0,4498`** |

- Toàn bộ `35/35` phiên đều đạt `COMPLETED` (`0 ABANDONED`, `0 TIMEOUT`, `0 MAX_ITEMS_REACHED`), với `30` phiên độ tin cậy `HIGH` và `5` phiên độ tin cậy `MEDIUM`.
- **Ghi chú về `Kỳ thi thử lần 3` (`15` phiên, `18–19/12/2026`, `14/15 = 93,33%` `SE_THRESHOLD`):** do **`15` sinh viên ngoài nhóm** (`sinh viên ngoài nhóm phát triển`) thực hiện sau khi bổ sung 10 câu biên sạch `PRE_A1`/`C1_PLUS` (`4 PRE_A1`, `6 C1_PLUS`), **tách biệt** với `20` phiên ghép cặp `TC2.7` UX (`N = 10`, Vòng 1–2).

---

## 3. Phân bố bậc CEFR trên toàn bộ `35` phiên Production

| Kỳ thi | `PRE_A1` | `A1` | `A2` | `B1` | `B2` | `C1_PLUS` | Tổng phiên |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Kỳ thi thử lần 1` | 1 | 3 | 1 | 3 | 2 | 0 | 10 |
| `Kỳ thi thử lần 2` | 3 | 2 | 0 | 3 | 1 | 1 | 10 |
| `Kỳ thi thử lần 3` | 1 | 4 | 4 | 3 | 2 | 1 | 15 |
| **Tổng cộng** | **5** | **9** | **5** | **9** | **5** | **2** | **35** |
