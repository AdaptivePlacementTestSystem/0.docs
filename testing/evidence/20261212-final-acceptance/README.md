# Bằng chứng nghiệm thu cuối trên Staging (12/12/2026)

- **Môi trường:** `https://staging.adaptiveplacementtest.id.vn`, image `backend:sha-44bd3d3`, `frontend:sha-855b4e8` (deploy bằng `workflow_dispatch`: backend run `48935275284`, frontend run `48935278751`). Postgres và Redis không khởi động lại, không có migration mới.
- **Người thực hiện:** Huỳnh Hoài Phương, có Claude Code (Opus 5.5) hỗ trợ chạy API/Playwright và truy vấn.
- **Tài khoản dùng:** Admin, 2 GV (vai A và B), 1 SV (MSSV 23110289). Không ghi mật khẩu, token, cookie, API key hay IP máy chủ vào thư mục này. Email trong file CSV đã che.
- **An toàn DB:** mọi truy vấn trên DB Staging chạy qua `docker exec ... psql` và được bọc trong `BEGIN TRANSACTION READ ONLY; ... ROLLBACK;` (xem các file `.sql`). Không chạy migration, seed, `TRUNCATE` hay `DELETE`. Dữ liệu chỉ được tạo qua API và giao diện thông thường: lô AI, duyệt, import, kỳ thi `[UAT 12/12] ...` và các phiên thi.

## Kết quả chính

| Hạng mục | Kết quả | File |
|---|---|---|
| C1: deploy SHA cuối | `/health` 200, `/ready` 200 (db up, redis up) | `c1_deploy_staging.txt` |
| M4: coverage (artifact CI `48930929521`, `44bd3d3`) | Tổng Lines 80,11%; 7/7 module lõi ≥ 70% | `m4_coverage_develop_44bd3d3.txt` |
| M9 (R-07) | 4 lô `attempts=1`, trung vị GENERATE **7,39 s** (4,65–21,97 s); CHECK trung vị 15,83 s trên 6 lô | `r07_r08_final_readonly.sql/.out.txt` |
| M10 (R-08, Cách 3) | 6 lô, 60 câu, 55 câu đạt → **91,67%**, `missing_g5 = 0` | như trên |
| M11/C3 (R-03) | 601 câu `FINAL_APPROVED` trước đợt, 0 câu thiếu/rỗng lời giải; sau khi import lô M9 Final 1 còn 611 câu | `r03_r08_readonly.sql/.out.txt` |
| M6/M7 (R-10, phiên thật) | 5 phiên hoàn thành: trung bình 13,80 câu, tối đa 17; 4/5 = 80% dừng `SE_THRESHOLD`. Phiên còn lại là phiên `TIMEOUT` cố ý tạo cho DEF-022; các phiên dừng tự nhiên 4/4 | `r10_readonly.sql/.out.txt` |
| C4 (R-11) | 401 không token; 403 sai vai trò; 403 IDOR; 403 GV xem kết quả phiên; 404 đồng nhất khi tra MSSV; EduZ không key/sai key 401; endpoint lời giải rời 404; đăng nhập sai lần thứ 6 → 429 | `r11_c4_security_44bd3d3.json` |
| C2: luồng đầu–cuối | Lô AI M9 Final 1 → giao A/B → GV A duyệt 10/10 → GV B xác nhận tất cả → C3 → import (Hoàn tất) → kỳ thi Đang mở → SV thi 15 câu (C1+) → S05/S06 → báo cáo S12 | `C2_*.png`, `TCH_023_*` |

## Defect đã verify (8/8)

DEF-001, DEF-002, DEF-003, DEF-021, DEF-022, DEF-026, DEF-028, DEF-029: chi tiết trong `testing/DEFECT_LOG.md`, ảnh `DEF_*.png`. Riêng DEF-026: đã kiểm trên Staging rằng hệ thống không dừng sớm sai và ngưỡng mặc định là 0,45 (`DEF_026_all_wrong_trajectory_readonly.out.txt`). Nhánh dừng sớm khi `ΔSE < 0.01` chưa tái hiện được trên ngân hàng Staging, nên chỉ có bằng chứng unit test CI.

## Test case đã chạy

| TC | Kết quả | Ghi chú |
|---|---|---|
| TCH_024 | Pass | `DEF_021_TCH_024_api_results.json`, `TCH_024_*.png` |
| STU_026 | Pass (kèm OBS-04) | `STU_026_*.png` |
| STU_027 | Pass | `STU_027_*.png` |
| STU_028 | Suspended | Bước 2–4 Pass; bước 1 chưa chạy được vì không có SV chỉ có phiên bỏ dở |
| TCH_023 | Pass | `TCH_023_*.png`, `TCH_023_reports_api.json` |
| TCH_025 | Suspended | Bước 1–3 Pass; bước 4 thiếu SV chỉ có phiên bỏ dở (đã có bằng chứng gần nhất) |

## Quan sát mới (OBS-01…05)

Xem `testing/DEFECT_LOG.md` Mục 4: nhãn G5 PASS nằm dưới "Cảnh báo mềm"; lô Pilot Batch 1 treo `GENERATING` sau khi job `FAILED`; 34 câu dữ liệu giả có phương án lộ đáp án; trang Lịch sử hiện "Đang làm dở" trong vài giây trước khi chốt lười; trang báo cáo của GV gọi `/exam-rounds` bị 403.

## Bổ sung cho bình luận GitHub Issues (12/12)

| File | Nội dung |
|---|---|
| `DEF_026_theta_se_trajectory.png` | Biểu đồ dựng từ `DEF_026_all_wrong_trajectory_readonly.out.txt`: θ và SE sau từng câu của phiên `7d514574` (trả lời sai hết); |ΔSE| luôn ≥ 0,023 nên Outlier Early Stop không kích hoạt; dừng `SE_THRESHOLD` ở câu 15 (SE 0,4488). |
| `DEF_026_teacher_history_row.png` | Lịch sử thi của SV 23110289 trên trang GV: kỳ DEF-026 hoàn thành 15 câu, Pre-A1, θ −3,31 (±0,45). |
