# Bằng chứng đo phi chức năng trực tiếp trên Production (19/12/2026)

- **Môi trường:** `https://adaptiveplacementtest.id.vn` (`backend@e8c8b53`, `frontend@e928112`, Cloudflare Tunnel HTTPS + Docker Compose 5 container)
- **Bảo toàn dữ liệu thực nghiệm:** Kết quả `M1` (`/take`) và `M2` được đo trong kỳ thi đo hiệu năng riêng (`41041445-29ee-4f43-8178-e63f53dee135`, đã đóng `CLOSED` ngay sau khi đo xong), giữ nguyên vẹn `35` phiên thật của `Kỳ thi thử lần 1–3`.
- **An toàn thông tin:** Toàn bộ tệp Lighthouse JSON trong `testing/evidence/m1-prod/` đã loại bỏ hoàn toàn `extraHeaders` và cookie xác thực; không lưu mật khẩu, email hay JWT token.

## Tóm tắt kết quả

| Chỉ số | Đối tượng đo | Ngưỡng | Kết quả Production | Tệp bằng chứng |
|---|---|---|---|---|
| **C1** | `/api/v1/health` & `/api/v1/ready` | HTTP 200 (`db up`, `redis up`) | `/health` 200 (`0,30 s`); `/ready` 200 (`0,25 s`) | `c1_prod_health_ready.txt` |
| **M1** | LCP p75 trên 3 trang (Desktop, 1 warm-up + 5 lần) | `< 2.500 ms` | `/login`: **`550,97 ms`**; `/student/dashboard`: **`1.038,64 ms`**; `/take`: **`787,54 ms`** | `m1_prod_summary.json`, `../m1-prod/*.json` |
| **M2** | Độ trễ API CAT (phiên 20 câu `SE_THRESHOLD`) | `p95 < 300 ms` | `GET /next-item` p95 **`147,23 ms`** (avg `138,68 ms`); `POST /responses` p95 **`193,97 ms`** (avg `147,94 ms`) | `m2_m11_prod_latency.json` |
| **M5** | UptimeRobot Production (`805044300`, 5 phút/lần) | `≥ 99%` trong `≥ 72 h` | **`73,60 giờ`** (`3 ngày 1 giờ 36 phút`), **`100% Up`**, `0` sự cố, phản hồi TB `902 ms` | `m5_uptimerobot_prod_72h_20261219.png` |
| **M11** | Độ trễ API hồ sơ & kết quả (50 lượt/API) | `p95 < 500 ms` | `placement-profiles/me` p95 **`139,19 ms`** (avg `110,05 ms`); `sessions/:id/result` p95 **`139,66 ms`** (avg `96,76 ms`) | `m2_m11_prod_latency.json` |
