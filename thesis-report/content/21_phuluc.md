# PHỤ LỤC A. ĐỀ CƯƠNG VÀ BẢN CAM KẾT CÓ CHỮ KÝ
Đề cương chi tiết của đề tài đã nộp đầu học kỳ và Bản cam kết sản phẩm cuối cùng cùng bộ chỉ số đánh giá phiên bản v2.1 (`tracking/COMMITMENT_BASELINE.md`, bản đầy đủ kèm quy trình đo tái lập tại `tracking/20261212_CAM_KET_SAN_PHAM_VA_METRIC.md`) gồm 5 hạng mục cam kết C1–C5 và 11 chỉ số M1–M11 đã đối chiếu tại Chương 1, Chương 6 và Chương 9. Đến ngày 12/12/2026, bản cam kết v2.1 đã được hai thành viên đồng thuận nhưng **chưa có chữ ký hoặc xác nhận của giảng viên hướng dẫn** (cổng G1). Các phiên bản trước được lưu tại `_ARCHIVE_20261212/`.

PLACEHOLDER: CẦN BỔ SUNG MINH CHỨNG THẬT – bản scan Đề cương chi tiết và Bản cam kết v2.1 có chữ ký của GVHD và hai sinh viên (hoặc email xác nhận của GVHD)

# PHỤ LỤC B. NHẬT KÝ SỬ DỤNG AI
Nhóm có sử dụng công cụ AI nên không áp dụng "Bản cam kết không sử dụng AI"; thay vào đó, toàn bộ việc dùng AI được ghi tại `tracking/AI_USAGE_LOG.md`. Mỗi dòng nhật ký có tám trường: ngày, thành viên, công cụ/mô hình, phạm vi, prompt chính, phần AI sinh, phần thành viên sửa và kiểm chứng, commit liên quan. Bảng B.1 tổng hợp nhật ký; Bảng B.2 trích hai dòng nguyên văn (rút gọn độ dài).

TABLE: Bảng B.1. Tổng hợp nhật ký sử dụng AI (09/09 – 12/12/2026) {w=5.5/10.5}
| Chỉ số | Giá trị |
| Số dòng nhật ký | 388 |
| Số lỗi, ảo giác AI được ghi nhận kèm cách phát hiện | 31 |
| Công cụ dùng nhiều nhất | Codex 146 dòng; Claude Code 141 dòng (Sonnet 5.5: 105; Sonnet 5: 28; Opus 5.5: 8); Antigravity 80 dòng (nhiều mô hình Gemini và Claude); còn lại là các dòng dùng công cụ khác hoặc chưa ghi rõ công cụ |
| Công cụ là thành phần sản phẩm | Gemini `gemini-3.5-flash-lite`, `gemini-embedding-001`; Groq `openai/gpt-oss-20b` |
NOTE: Nguồn: đếm trực tiếp trên `tracking/AI_USAGE_LOG.md` ngày 12/12/2026 (trước khi ghi thêm các dòng phục vụ việc soạn và chỉnh sửa báo cáo tổng kết này).

TABLE: Bảng B.2. Trích hai dòng nhật ký sử dụng AI {w=2.0/1.7/3.3/3.6/3.4/2.0, font=11}
| Ngày | Công cụ | Phạm vi | Phần AI sinh | Phần thành viên kiểm chứng | Commit |
| 22/11/2026 | Codex | Backend `exam-round`; giao diện quản lý kỳ thi; kế hoạch F-19 | Thêm GET/POST cho Admin, kiểm tra khung giờ, lưu `DRAFT` qua Prisma, nối giao diện và lọc theo trạng thái | Typecheck, lint và 4 test đạt; chưa kiểm thử E2E với PostgreSQL vì dịch vụ không chạy | Chưa commit |
| 23/11/2026 | Codex | OpenAPI Auth/Test Session; `schema.d.ts`, BFF đăng nhập | Bổ sung schema route và lỗi, test hợp đồng, lọc trường nhạy cảm khi khôi phục phiên | Nhóm cần kiểm thử DB/Redis và CI thật, ghim SHA sau hợp nhất | Chưa commit |
NOTE: Hai dòng trên minh họa cả hạn chế đã nêu ở Mục 5.6: cột commit và cột thành viên chưa được cập nhật sau khi hợp nhất.

# PHỤ LỤC C. SỔ THEO DÕI TIẾN ĐỘ HẰNG TUẦN
Nhóm có 13 nhật ký tuần (`tracking/weekly-log/Tuan-01.md` … `Tuan-13.md`) và báo cáo tình trạng dự án dạng Word sinh từ các nhật ký này. Nội dung chính từng tuần được tóm tắt ở Bảng 1.7. Hạn chế cần nêu rõ: tiêu đề Tuần 1 và Tuần 2 chưa điền ngày thực tế, và **chưa nhật ký tuần nào có chữ ký hoặc email xác nhận của GVHD**, nên tần suất báo cáo được xác nhận theo cổng G2 hiện là 0/13.

PLACEHOLDER: CẦN BỔ SUNG MINH CHỨNG THẬT – bản xác nhận của GVHD (chữ ký, email hoặc bình luận) cho từng báo cáo tiến độ tuần

# PHỤ LỤC D. BIÊN BẢN KHẢO SÁT VÀ PHỎNG VẤN
Khảo sát được thực hiện bằng Google Form phân nhánh với 36 sinh viên cao đẳng, đại học; mã tạo biểu mẫu lưu tại `tracking/survey/KHAO_SAT_TaoGoogleForm.gs`. Biểu mẫu gồm phần thông tin chung, nhánh "đã từng thi trên phần mềm" (23 phiếu) và nhánh "chưa từng thi" (13 phiếu). Kết quả tổng hợp ở Bảng 1.2. Khảo sát chỉ bao gồm nhóm sinh viên; chưa có khảo sát hay phỏng vấn giảng viên và bộ phận khảo thí.

PLACEHOLDER: CẦN BỔ SUNG MINH CHỨNG THẬT – tệp xuất phản hồi gốc 36 phiếu (đã ẩn danh) và ảnh chụp biểu mẫu khảo sát

# PHỤ LỤC E. BÁO CÁO CHẤT LƯỢNG MÃ NGUỒN
## E.1. CHẤT LƯỢNG MÃ NGUỒN
Kết quả phân tích tĩnh, trùng lặp mã và quét secret ở lần build cuối được trình bày ở Bảng 5.2; độ phủ kiểm thử ở Bảng 6.4; nợ kỹ thuật ở Bảng 5.5. Báo cáo coverage đầy đủ theo từng tệp là artifact `coverage-backend` của run `48930929521`, bản tóm tắt lưu tại `testing/evidence/20261212-final-acceptance/m4_coverage_develop_44bd3d3.txt`. SonarCloud chưa có số liệu vì pipeline chưa được cấp token.

## E.2. DANH MỤC BẢNG DỮ LIỆU
Bảng E.1 liệt kê 17 bảng trong `prisma/schema.prisma` tại `backend@44bd3d3` (trùng khớp với bản tham chiếu `design/class/schema.prisma`). Từ điển chi tiết của bảng trung tâm `items` đã trình bày ở Bảng 3.5; kiểu dữ liệu, ràng buộc và chỉ mục của các bảng còn lại xem trực tiếp trong tệp lược đồ.

TABLE: Bảng E.1. Danh mục bảng dữ liệu {w=4.2/1.3/5.0/5.5, font=10}
| Bảng | Số trường | Vai trò | Trường tiêu biểu |
| `users` | 25 | Tài khoản ba vai trò | `email`, `passwordHash`, `role`, `mustChangePassword`, `isActive` |
| `student_profiles` | 3 | Thông tin riêng của sinh viên | `studentCode` |
| `teacher_profiles` | 3 | Thông tin riêng của giảng viên | `teacherCode` |
| `items` | 38 | Câu hỏi trong ngân hàng | `skill`, `cefrTarget`, `irtB`, `status`, `reviewerId`, `firstReview`, `secondReview` |
| `explanations` | 5 | Lời giải dùng chung, một lời giải mỗi câu | `itemId`, `content`, `generatedAt` |
| `item_batches` | 24 | Lô câu hỏi AI sinh hoặc import | `source`, `requestedCount`, `aiCallCount`, `aiCallLimit`, `confirmerId` |
| `item_batch_jobs` | 12 | Hàng đợi sinh, kiểm định có lease | `kind`, `status`, `attempts`, `leaseUntil`, `lastError` |
| `review_notice_outbox` | 14 | Outbox email thông báo đổi GV B | `recipientId`, `status`, `attempts`, `sentAt` |
| `item_embeddings` | 6 | Vector embedding cho kiểm tra trùng ngữ nghĩa | `vector`, `model`, `contentHash` |
| `item_check_results` | 10 | Kết quả kiểm định C1/C2/C3 | `checkpoint`, `level`, `reasonCodes`, `suspectedDuplicateId` |
| `item_review_events` | 10 | Nhật ký kiểm toán duyệt câu | `actorId`, `action`, `details`, `createdAt` |
| `exam_rounds` | 13 | Kỳ thi | `opensAt`, `closesAt`, `durationMinutes`, `status` |
| `exam_round_participants` | 7 | Danh sách thi | `roundId`, `studentId`, `addedAt` |
| `roster_import_events` | 7 | Chống lưu trùng khi import danh sách thi | `operationId`, `addedCount` |
| `test_sessions` | 15 | Phiên thi | `status`, `thetaFinal`, `seFinal`, `stoppingReason`, `expiresAt` |
| `session_responses` | 11 | Đáp án từng câu và ước lượng sau câu | `isCorrect`, `thetaAfter`, `seAfter`, `responseTimeMs` |
| `language_profiles` | 17 | Hồ sơ năng lực sau phiên thi | `theta`, `standardError`, `cefrLevel`, `cefrConfidence`, `skillProfiles`, `errorPatterns` |
NOTE: Số trường tính cả trường quan hệ của Prisma. Nguồn: `prisma/schema.prisma` tại `backend@44bd3d3`.

## E.3. SƠ ĐỒ LỚP
Sơ đồ lớp của hệ thống gồm ba trang: tổng thể mô hình miền của toàn hệ thống; mô hình hướng đối tượng cho định danh, kỳ thi, phiên thi CAT và hồ sơ năng lực; chi tiết thực thể ngân hàng câu hỏi, lô câu hỏi và quy trình bình duyệt hai vòng. Mô tả chi tiết từng lớp, thuộc tính và phương thức nằm tại `design/class/Mo_ta_So_do_Lop_ClassDiagram.md`. Ba trang sơ đồ lớp được đặt trên khổ giấy ngang để bảo đảm rõ nét toàn bộ thuộc tính, phương thức và bội số quan hệ khi in.

LANDSCAPE_START

FIG: design/class/TLCN-Trang-1.png | Hình E.1. Sơ đồ lớp – trang 1 (Tổng thể mô hình miền hệ thống) | 23.0 | 14.2

FIG: design/class/TLCN-Trang-2.png | Hình E.2. Sơ đồ lớp – trang 2 (Định danh, kỳ thi, phiên thi CAT và hồ sơ năng lực) | 23.0 | 14.2

FIG: design/class/TLCN-Trang-3.png | Hình E.3. Sơ đồ lớp – trang 3 (Chi tiết câu hỏi, lô câu hỏi và kiểm toán duyệt hai vòng) | 23.0 | 14.2

LANDSCAPE_END

## E.4. SƠ ĐỒ TUẦN TỰ BỔ SUNG
Ngoài SD_02 và SD_09 ở Chương 4, bộ thiết kế có 15 sơ đồ tuần tự (`design/sequence/SD_01…SD_15`). Phụ lục trích bốn sơ đồ của các luồng có ràng buộc nghiệp vụ quan trọng; ảnh được dựng từ tệp XMI bằng script `render_sd.py`.

FIG: design/sequence/SD_01_DangNhapHeThong.png | Hình E.4. Sơ đồ tuần tự đăng nhập hệ thống (SD_01) | 15.8 | 17.2

FIG: design/sequence/SD_03_ThemVaDuyetCauHoi.png | Hình E.5. Sơ đồ tuần tự duyệt câu hỏi hai vòng (SD_03) | 15.8 | 21.5

FIG: design/sequence/SD_08_QuenVaDatLaiMatKhau.png | Hình E.6. Sơ đồ tuần tự quên và đặt lại mật khẩu (SD_08) | 15.8 | 21.5

FIG: design/sequence/SD_12_KiemTraVaImportCuoi.png | Hình E.7. Sơ đồ tuần tự kiểm tra cuối và import vào ngân hàng (SD_12) | 15.8 | 21.5

# PHỤ LỤC F. HỒ SƠ KIỂM THỬ
Hồ sơ kiểm thử gồm: kế hoạch `testing/KE_HOACH_KIEM_THU_TLCN.md`; 101 ca UAT dạng YAML trong `testing/cases/`, xuất ra `testing/output/TLCN_TestCases.xlsx`; nhật ký lỗi `testing/DEFECT_LOG.md` xuất từ issue GitHub; báo cáo nghiệm thu `testing/BAO_CAO_NGHIEM_THU_CAM_KET.md` v2.0; thư mục minh chứng `testing/evidence/` (ảnh chụp, JSON phản hồi API, kết quả truy vấn chỉ đọc). Bảng F.1 tổng hợp ca UAT theo nhóm.

TABLE: Bảng F.1. Kết quả UAT theo nhóm ca kiểm thử {w=3.0/2.0/2.0/2.4/6.6, font=11}
| Nhóm | Số ca | Pass | Suspended | Người viết / người rà soát |
| Admin (`ADM`) | 35 | 35 | 0 | Phương / Đăng |
| Xác thực (`AUTH`) | 13 | 13 | 0 | Hai thành viên cùng viết |
| Sinh viên (`STU`) | 28 | 27 | 1 (STU_028) | Đăng / Phương |
| Giảng viên (`TCH`) | 25 | 24 | 1 (TCH_025) | Đăng / Phương |
| **Tổng** | **101** | **99** | **2** | |
NOTE: Nguồn: trường `qa_log.status`, `created_by`, `reviewed_by` trong `testing/cases/*.yaml` ngày 12/12/2026.

# PHỤ LỤC G. HỒ SƠ CI/CD VÀ TRIỂN KHAI
Cấu hình pipeline nằm trong `.github/workflows/` của từng repo: `pipeline.yml`, `codeql.yml`, `devkit-checks.yml` và (riêng máy chủ) `rollback.yml`; script triển khai trong `deploy/` (`deploy.sh`, `docker-compose.yml`, `staging-ctl.sh`, `backup-postgres.sh`). Các run dùng làm minh chứng nghiệm thu ngày 12/12/2026:
- Máy chủ `backend@44bd3d3`: pipeline `48930929521`, CodeQL `48930929553`, triển khai Staging `48935275284`.
- Giao diện `frontend@855b4e8`: pipeline `48931041064`, CodeQL `48931041096`, triển khai Staging `48935278751`.
- Nhật ký triển khai: `testing/evidence/20261212-final-acceptance/c1_deploy_staging.txt`.

Thống kê toàn bộ lịch sử chạy ở Bảng 7.2. Phụ lục không đính kèm địa chỉ máy chủ, khóa SSH hay giá trị secret.

# PHỤ LỤC H. HỒ SƠ THỰC NGHIỆM NGƯỜI DÙNG
Phiếu SUS dùng nguyên bản 10 câu của Brooke [4], thang Likert 5 mức, kèm phần câu hỏi mở về điểm khó dùng; cách tính điểm theo đúng hướng dẫn gốc (câu lẻ lấy điểm trừ 1, câu chẵn lấy 5 trừ điểm, tổng nhân 2,5). Đến ngày 12/12/2026 chưa có phiếu SUS nào được thu từ người dùng thật (Chương 8).

PLACEHOLDER: CẦN BỔ SUNG MINH CHỨNG THẬT – phiếu SUS đã điền, bảng tính điểm SUS và danh sách người tham gia (ẩn danh) của vòng 1 và vòng 2

# PHỤ LỤC I. BÁO CÁO KIỂM TRA TRÙNG LẶP
PLACEHOLDER: CẦN BỔ SUNG MINH CHỨNG THẬT – báo cáo kiểm tra trùng lặp của báo cáo này bằng công cụ do Khoa quy định

# PHỤ LỤC J. MINH CHỨNG KẾT QUẢ NỔI BẬT
- Phân tích định lượng cho thấy ngưỡng SE 0,35 không đạt được với Rasch 1PL trong 25 câu (cận dưới khoảng 0,37), dẫn tới quyết định `DC-46` được kiểm chứng bằng mô phỏng N = 200.
- Ước lượng EAP trên lưới đều 41 điểm với prior N(0, 1), không phân kỳ ở các ca toàn đúng, toàn sai; EAP p95 0,148 ms.
- Quy trình sinh câu hỏi bằng AI có kiểm định ba tầng, kiểm đáp án độc lập bằng mô hình thứ hai, hai vòng duyệt của giảng viên và trần 250 lượt gọi AI mỗi lô; 91,67% câu sinh đạt kiểm định tự động.
- Phiên thi chịu lỗi: ghi PostgreSQL trước Redis, khôi phục khi mất bộ đệm, khóa phân tán chống cấp trùng câu.
- Quy trình phát triển có kiểm soát: 80/80 PR có review chéo, pipeline chặn lint, trùng lặp mã, secret và thay đổi phá vỡ API; 771 kiểm thử đơn vị và 59 kiểm thử E2E phía máy chủ.

# PHỤ LỤC K. HƯỚNG DẪN CÀI ĐẶT VÀ SỬ DỤNG
## K.1. YÊU CẦU MÔI TRƯỜNG
Node.js 24, Docker và Docker Compose, PostgreSQL 16, Redis 7 (có thể chạy bằng Docker). Gói `@apt/shared-types` được tải từ GitHub theo thẻ `v3.1.0` khi chạy `npm install`.

## K.2. CHẠY MÁY CHỦ TRÊN MÁY CÁ NHÂN
- Sao chép `.env.example` thành `.env`, điền giá trị cho các biến cần thiết (chỉ liệt kê tên ở Mục K.4).
- `npm install`, sau đó `npm run db:generate` và `npx prisma migrate deploy` để tạo lược đồ.
- `npm run db:seed:admin` tạo Admin đầu tiên từ `ROOT_ADMIN_EMAIL`, `SEED_ADMIN_PASSWORD`; `npm run db:seed` nạp các lô câu hỏi seed.
- `npm run start:dev` để chạy; kiểm tra `GET /api/v1/health` và `GET /api/v1/ready`.
- Kiểm tra chất lượng: `npm run lint`, `npm run typecheck`, `npm run format:check`, `npm run dup`, `npm run test:cov`, `npm run test:e2e`.

## K.3. TRIỂN KHAI STAGING
Triển khai bằng workflow `pipeline.yml` (chạy tay trên `develop`). Trên máy chủ, cấu hình nằm trong thư mục môi trường gồm `.env`, `docker-compose.yml` và `.env.images`; `deploy.sh` kéo image theo thẻ `sha-<commit>`, chạy migrate, chờ container `healthy` và tự quay về image cũ khi lỗi. `staging-ctl.sh start|stop|status` bật, tắt stack Staging để tiết kiệm RAM. Quay lui thủ công bằng workflow `rollback.yml`.

## K.4. BIẾN MÔI TRƯỜNG
Bảng K.1 chỉ liệt kê tên biến theo nhóm; giá trị thật được lưu ngoài repo (tệp `.env` trên máy chủ, GitHub Environments) và không xuất hiện trong báo cáo.

TABLE: Bảng K.1. Nhóm biến môi trường triển khai {w=3.6/12.4, font=10.5}
| Nhóm | Tên biến |
| Cơ sở dữ liệu | `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` |
| Mạng, bảo mật | `CLOUDFLARE_TUNNEL_TOKEN`, `CORS_ORIGINS`, `TRUST_PROXY_HOPS`, `JWT_SECRET`, `JWT_EXPIRES_IN`, `EDUZ_API_KEY` |
| AI | `GEMINI_API_KEY`, `GEMINI_MODEL`, `LITELLM_EMBED_MODEL`, `GROQ_API_KEY`, `GROQ_MODEL`, `AI_GENERATION_MAX_ITEMS`, `AI_GENERATION_CHUNK_SIZE`, `AI_CHECK_BATCH_SIZE` |
| Email | `SMTP_HOST`, `SMTP_PORT`, `SMTP_SECURE`, `SMTP_USER`, `SMTP_PASS`, `SMTP_FROM` |
| Khởi tạo | `ROOT_ADMIN_EMAIL`, `ROOT_ADMIN_FULL_NAME`, `SEED_ADMIN_PASSWORD` |
| Giao diện, import | `NEXT_PUBLIC_APP_NAME`, `NEXT_PUBLIC_PASSWORD_MIN_LENGTH`, `IMPORT_MAX_FILE_BYTES` |
| Giới hạn tài nguyên | `PG_MEM_LIMIT`, `REDIS_MEM_LIMIT`, `REDIS_MAXMEMORY`, `BE_MEM_LIMIT`, `FE_MEM_LIMIT`, `CF_MEM_LIMIT` |
NOTE: Nguồn: `deploy/.env.example` tại `backend@44bd3d3`. Các tham số thuật toán CAT và ngưỡng kiểm định có giá trị mặc định trong mã và có thể ghi đè bằng biến môi trường cùng tên khóa cấu hình.
