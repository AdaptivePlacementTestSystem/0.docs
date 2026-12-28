# Bằng chứng đo phi chức năng trực tiếp trên Production (28/12/2026)

- **Môi trường:** `https://adaptiveplacementtest.id.vn` (`backend@251ef59`, `frontend@c7d9d25`, Cloudflare Tunnel HTTPS + Docker Compose 5 container — bản phát hành `main` ngày `26/12/2026`, `uptime ~43,4 giờ` tại thời điểm đo)
- **Bảo toàn dữ liệu thực nghiệm:** Kết quả `M1` (`/take`) và `M2` được đo trong kỳ thi đo hiệu năng riêng (`a0561dd6-f66c-4ca7-9c19-59035114eeeb`, đã đóng `CLOSED` ngay sau khi đo xong), giữ nguyên vẹn `35` phiên thật của `Kỳ thi thử lần 1–3` và `587` câu `FINAL_APPROVED`.
- **An toàn thông tin:** Toàn bộ 18 tệp Lighthouse JSON trong `testing/evidence/m1-prod-20261228/` đã loại bỏ hoàn toàn `extraHeaders` và cookie xác thực, ảnh chụp nhúng (`fullPageScreenshot`, `final-screenshot`, `screenshot-thumbnails`), mã sinh viên (`[REDACTED_STUDENT_CODE]`) và nội dung câu hỏi thi (`[REDACTED_ITEM_CONTENT]`); không lưu mật khẩu, email, MSSV hay JWT token. Các chỉ số hiệu năng định lượng (`largest-contentful-paint`, `first-contentful-paint`, `server-response-time`, `categories.performance.score`, `finalDisplayedUrl`) giữ nguyên 100%; p75 LCP tính lại từ 18 tệp đã làm sạch vẫn khớp `401,62` / `1.024,99` / `811,34 ms`.

## Tóm tắt kết quả (đo lại `28/12/2026`, đối chiếu nền `19/12/2026`)

| Chỉ số | Đối tượng đo | Ngưỡng | Kết quả Production (`28/12/2026`) | Nền trước đó (`19/12/2026`) | Tệp bằng chứng |
|---|---|---|---|---|---|
| **C1** | `/api/v1/health` & `/api/v1/ready` | HTTP 200 (`db up`, `redis up`) | `/health` 200 (`0,26 s`); `/ready` 200 (`0,34 s`) | `/health` 200 (`0,30 s`); `/ready` 200 (`0,25 s`) | `c1_prod_health_ready.txt` |
| **C3** | Số câu `FINAL_APPROVED` qua API | `≥ 250` câu | **`587`** câu `FINAL_APPROVED` (không đổi) | `587` câu | `m2_m11_prod_latency.json` |
| **M1** | LCP p75 trên 3 trang (Desktop, 1 warm-up + 5 lần, `0` retry) | `< 2.500 ms` | `/login`: **`401,62 ms`** (Score 100); `/student/dashboard`: **`1.024,99 ms`** (Score 98–99); `/take`: **`811,34 ms`** (Score 99–100) | `550,97` / `1.038,64` / `787,54 ms` | `m1_prod_summary.json`, `../m1-prod-20261228/*.json` |
| **M2** | Độ trễ API CAT (phiên 18 câu) & EAP benchmark (`1.000 × 25`) | API `p95 < 300 ms`; EAP `< 50 ms` | `GET /next-item` p95 **`126,12 ms`** (avg `99,42 ms`); `POST /responses` p95 **`141,78 ms`** (avg `111,39 ms`); EAP `p95 = 0,163 ms` (avg `0,105 ms`) | `147,23` / `193,97` / `0,148 ms` | `m2_m11_prod_latency.json` |
| **M5** | UptimeRobot Production (`805044300`, 5 phút/lần) | `≥ 99%` trong `≥ 72 h` | Giữ bằng chứng cửa sổ liên tục **`73,60 giờ`**, **`100% Up`**, `0` sự cố, TB `902 ms` | `73,60 giờ`, `100% Up` | `../20261219-prod-perf/m5_uptimerobot_prod_72h_20261219.png` |
| **M11** | Độ trễ API hồ sơ & kết quả (`50` lượt/API) | `p95 < 500 ms` | `placement-profiles/me` p95 **`107,48 ms`** (avg `92,71 ms`); `sessions/:id/result` p95 **`98,33 ms`** (avg `86,59 ms`) | `139,19` / `139,66 ms` | `m2_m11_prod_latency.json` |

## Lịch sử các lần chạy kỹ thuật & lý do chọn lần cuối (`a0561dd6`)

Trong quá trình đo lại Production ngày `28/12/2026`, kịch bản đã tạo **6 kỳ thi kỹ thuật `Perf Check 2026-12-28 (M1/M2)`** (tất cả đều đã đóng `CLOSED`, hoàn toàn tách biệt với `Kỳ thi thử lần 1–3` và `35` phiên thật của sinh viên). Chỉ **lần chạy thứ 6 (`a0561dd6-f66c-4ca7-9c19-59035114eeeb`)** được chọn làm bộ số đo chính thức:

1. **`9c4c383d-eabd-4f4e-900c-78b7d04b7eba`:** tạo lúc `16:56:06`, dừng do gọi `POST /publish` trước khi ghi danh thí sinh (`HTTP 409`, `0` thí sinh, `0` phiên; không hiển thị trên dashboard SV), đã đóng `CLOSED` ngay.
2. **`ebac2edd-ee45-4de7-809e-c05a49402b46`:** ghi danh tài khoản thử nghiệm, mở phiên `5a1e719b-444f-40a3-8a27-6271af4b3ca2`, dừng khi gọi `npx.cmd` trên Node Windows (`EINVAL`), đã đóng `CLOSED` ngay; phiên dở dang được hoàn tất tự động ở bước dọn `SESSION_IN_PROGRESS` trước lần chạy sau (không dùng để tính số đo).
3. **`3e3ffa1f-7fd3-4ef7-839f-555b92c442fd`** & 4. **`b354e895-d172-4b8f-a594-bf030f04e641`:** tạo & ghi danh tài khoản thử nghiệm (hiển thị trên dashboard SV), gặp `HTTP 409 SESSION_IN_PROGRESS` từ phiên lần 2 nên chưa tạo phiên mới (`0` phiên), cả hai đã đóng `CLOSED` ngay.
5. **`59a485ff-2306-4289-a342-54bf3f285f7f`:** dọn xong phiên lần 2, mở phiên `ec49c503-ae86-4d23-8e2b-0ea65283a2b0`, chạy xong `login-warmup` thì dừng ở `login-1` do lỗi Windows `EPERM` khi Lighthouse dọn thư mục profile tạm của Chrome; đã đóng `CLOSED` ngay; phiên dở dang được hoàn tất tự động trước lần chạy cuối (không dùng để tính số đo).
6. **`a0561dd6-f66c-4ca7-9c19-59035114eeeb` (lần chạy cuối — được chọn làm bộ số đo chính thức):** cô lập `--user-data-dir` cho từng lượt Chrome, chạy trọn vẹn không lỗi từ đầu đến cuối (`18/18` lượt Lighthouse `M1` với `0` retry, `18` câu `M2` trên phiên `c5b6517b-bfd6-4ef6-bc42-9d2f3d2098c2`, đóng `CLOSED` ngay sau đó và đo `50+50` lượt `M11`).

**Vì sao dashboard sinh viên thử nghiệm hiển thị 5 kỳ `"Perf Check 2026-12-28 (M1/M2)"`:** lần 1 (`9c4c383d`) không ghi danh thí sinh nên không hiển thị; các lần 2–6 đều có ghi danh tài khoản thử nghiệm nên hiển thị đủ 5 kỳ trên dashboard SV. Trong đó lần 2 và lần 5 có phiên dở dang được bước dọn tự động hoàn tất trước lần chạy kế tiếp (không dùng để tính số đo). Tất cả 6 kỳ đều đã đóng `CLOSED`.

**Lý do chọn lần 6 (`a0561dd6`):** đây là lần chạy **duy nhất** diễn ra liên tục từ đầu đến cuối không lỗi, đáp ứng đầy đủ giao thức **R-01** (`1` warm-up + `5` lần đo cho mỗi trang, `0` retry) và **R-02** (phiên `M2` trọn vẹn `18` câu, tách biệt `35` phiên thật); các lần 1–5 đều dừng trước khi hoàn tất chu trình nên không dùng để tính số đo.
