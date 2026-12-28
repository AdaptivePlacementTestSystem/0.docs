# Bằng chứng đo phi chức năng trực tiếp trên Production (28/12/2026)

- **Môi trường:** `https://adaptiveplacementtest.id.vn` (`backend@251ef59`, `frontend@c7d9d25`, Cloudflare Tunnel HTTPS + Docker Compose 5 container — bản phát hành `main` ngày `26/12/2026`, `uptime ~43,4 giờ` tại thời điểm đo)
- **Bảo toàn dữ liệu thực nghiệm:** Kết quả `M1` (`/take`) và `M2` được đo trong kỳ thi đo hiệu năng riêng (`a0561dd6-f66c-4ca7-9c19-59035114eeeb`, đã đóng `CLOSED` ngay sau khi đo xong), giữ nguyên vẹn `35` phiên thật của `Kỳ thi thử lần 1–3` và `587` câu `FINAL_APPROVED`.
- **An toàn thông tin:** Toàn bộ 18 tệp Lighthouse JSON trong `testing/evidence/m1-prod-20261228/` đã loại bỏ hoàn toàn `extraHeaders` và cookie xác thực; không lưu mật khẩu, email, MSSV hay JWT token.

## Tóm tắt kết quả (đo lại `28/12/2026`, đối chiếu nền `19/12/2026`)

| Chỉ số | Đối tượng đo | Ngưỡng | Kết quả Production (`28/12/2026`) | Nền trước đó (`19/12/2026`) | Tệp bằng chứng |
|---|---|---|---|---|---|
| **C1** | `/api/v1/health` & `/api/v1/ready` | HTTP 200 (`db up`, `redis up`) | `/health` 200 (`0,26 s`); `/ready` 200 (`0,34 s`) | `/health` 200 (`0,30 s`); `/ready` 200 (`0,25 s`) | `c1_prod_health_ready.txt` |
| **C3** | Số câu `FINAL_APPROVED` qua API | `≥ 250` câu | **`587`** câu `FINAL_APPROVED` (không đổi) | `587` câu | `m2_m11_prod_latency.json` |
| **M1** | LCP p75 trên 3 trang (Desktop, 1 warm-up + 5 lần, `0` retry) | `< 2.500 ms` | `/login`: **`401,62 ms`** (Score 100); `/student/dashboard`: **`1.024,99 ms`** (Score 98–99); `/take`: **`811,34 ms`** (Score 99–100) | `550,97` / `1.038,64` / `787,54 ms` | `m1_prod_summary.json`, `../m1-prod-20261228/*.json` |
| **M2** | Độ trễ API CAT (phiên 18 câu) & EAP benchmark (`1.000 × 25`) | API `p95 < 300 ms`; EAP `< 50 ms` | `GET /next-item` p95 **`126,12 ms`** (avg `99,42 ms`); `POST /responses` p95 **`141,78 ms`** (avg `111,39 ms`); EAP `p95 = 0,163 ms` (avg `0,105 ms`) | `147,23` / `193,97` / `0,148 ms` | `m2_m11_prod_latency.json` |
| **M5** | UptimeRobot Production (`805044300`, 5 phút/lần) | `≥ 99%` trong `≥ 72 h` | Giữ bằng chứng cửa sổ liên tục **`73,60 giờ`**, **`100% Up`**, `0` sự cố, TB `902 ms` | `73,60 giờ`, `100% Up` | `../20261219-prod-perf/m5_uptimerobot_prod_72h_20261219.png` |
| **M11** | Độ trễ API hồ sơ & kết quả (`50` lượt/API) | `p95 < 500 ms` | `placement-profiles/me` p95 **`107,48 ms`** (avg `92,71 ms`); `sessions/:id/result` p95 **`98,33 ms`** (avg `86,59 ms`) | `139,19` / `139,66 ms` | `m2_m11_prod_latency.json` |
