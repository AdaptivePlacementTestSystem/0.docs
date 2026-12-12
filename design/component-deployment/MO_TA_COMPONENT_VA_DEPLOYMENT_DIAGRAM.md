# Mô tả Component Diagram và Deployment Diagram (Tiểu luận v3.0)

- Ngày lập: 2026-10-21 (Tuần 5/12). Ký pháp theo `D:\UML tieng Viet.pdf` mục XII (Component) và XV (Deployment).
- Tệp: `design/component-deployment/TLCN_Component_Deployment.drawio` (2 trang, mở bằng draw.io), ảnh `TLCN_ComponentDiagram.png`, `TLCN_DeploymentDiagram.png`.
- Nhãn trên sơ đồ giữ tiếng Anh theo quy ước CLAUDE.md #4; phần chú giải/ghi chú ngắn bằng tiếng Việt.
- Nguồn: SRS v3.0 Mục III, XV; `design/structure/KE_HOACH_CAU_TRUC_DU_AN.md` (mục 3, 3b); `plans/cicd/MO_TA_CI_CD_VA_DIEM_CHAN.md`; DECISIONS_LOG #13, #48, #50, #51, #65, #70, #71, #74, #122, `DG-05`, `Q-01`..`Q-06`; `backend/src/app.module.ts`.

## 1. Quy ước ký pháp đã áp dụng
| PDF | Trong bản vẽ |
|---|---|
| Component `<<component>>` + icon góc phải trên; `<<subsystem>>` | Mọi module là component; Frontend và Backend là `<<subsystem>>` |
| Provided (ball) / Required (socket) | Ball-and-socket: MailPort, LlmProviderPort, ItemRepository, CATEngine, ExamRoundRepository, LanguageProfile, HTTPS, REST, SQL, RESP, SMTP |
| Port + delegation connector | Cổng "Web UI" và "REST /api/v1"; delegation vào 3 nhóm module |
| Node cube `<<device>>`/`<<executionEnvironment>>`, `name:type` | Server, Docker, 6 container, GitHub, GHCR… |
| `<<artifact>>`, `<<deployment spec>>`, `<<deploy>>` | image, migrations, nginx.conf, .env, compose; mũi tên `<<deploy>>` từ GitHub Actions và `<<pull image>>` |

## 2. Component Diagram — các thành phần
- **Ngoài hệ thống:** Web Browser, EduZ (M2M qua `X-Eduz-API-Key`, `EduzApiKeyGuard` fail-closed `503`/`401` theo `Q-02`), Brevo SMTP Relay (`Q-5`), Gemini (`gemini-3.5-flash-lite` + `gemini-embedding-001`), Groq (`GROQ_MODEL=openai/gpt-oss-20b` cho kiểm tra độc lập G5, fail-closed không fallback Gemini).
- **Ingress:** Staging dùng **Cloudflare Tunnel (`cloudflared`)** (HTTPS TLS 1.2+); `Nginx API Gateway` giữ làm kiến trúc tham chiếu Production/Khóa luận `[KL]`.
- **Frontend (Next.js):** UI Pages, BFF Route Handlers (cookie httpOnly, #50), API Client (kiểu sinh từ `openapi.json`, #51), `@apt/shared-types` (#122).
- **Backend (NestJS), 14 module khớp `app.module.ts` (bao gồm `HealthModule` / `health`)**, gom theo nhóm:
  - Identity & Administration: `auth`, `user-admin`, `user-import`, `mail` (`MailPort` + `SmtpMailAdapter` + `InProcessMailQueue`).
  - Question Bank & AI: `item-generation`, `llm-gateway`, `item-bank`.
  - Exam, Assessment & Results: `exam-round`, `test-session`, `cat-engine`, `language-profile`, `reporting`, `ai-explainer` (module giữ chỗ `@Module({})`, đã gỡ `GeminiFlashProvider` theo Q5 11/12/2026; lời giải sinh cùng lúc với câu hỏi trong `item-generation`; **không còn** endpoint public `GET /explanations/items/:itemId` theo `Q-01` PA-B — chỉ trả qua `GET /sessions/:id/review`).
  - Infrastructure & Health: `health` (`HealthModule` — `GET /api/v1/health`, `GET /api/v1/ready` kiểm tra PostgreSQL + Redis).
- **Infrastructure adapters (Tiểu luận, `DG-05`):** `PrismaModule` (PostgreSQL 16 — nguồn sự thật, gồm hàng đợi `item_batch_jobs` có lease và outbox `review_notice_outbox`), `Redis Client` (Redis 7 — L1 cache + lưới tạm + OTP), `InProcessMailQueue` (SMTP retry) và polling nhắc hạn 08:00 GMT+7; ghi phản hồi thi theo Dual-Write đồng bộ PostgreSQL + Redis cache. **`BullMQ` đã chuyển sang phạm vi Khóa luận `[KL]`** (`DG-05`).
- **Dữ liệu:** PostgreSQL 16, Redis 7; IRT Calibration (py-irt/catR) offline, nét đứt (thuộc KL/F-12).

## 3. Deployment Diagram — các node
- Client Device/Web Browser; EduZ Server (ngoài).
- **staging : Linux Server** (dùng chung) chứa Docker Compose với các container: `cloudflared` (Cloudflare Tunnel), `frontend`, `backend`, `postgres`, `redis`; kèm `farmnongviet` (xám, không được đụng, #71). (Sơ đồ vẽ gốc 21/10/2026 hiển thị `nginx`/`vector` cần xuất lại ảnh theo mục 8).
- Đường phát hành: Developer Workstation → GitHub Actions → GHCR → SSH `deploy.sh` → server (`<<deploy>>`, `<<pull image>>`).
- Ngoài: Gemini, Groq, Brevo SMTP Relay, Better Stack (ping health + log), DNS BKNS / Cloudflare.

## 4. Quyết định trình bày tôi đã tự chọn (đảo lại được, vui lòng xác nhận)
1. Xuất ra file draw.io riêng, **không sửa** `TLCN.drawio.xml` (đang là Class Diagram).
2. Interface lấy tên có sẵn trong tài liệu/mã; kết nối DB/Redis/queue vẽ gộp theo nhóm module (3 mũi tên) thay vì vẽ 14 đường riêng lẻ.
3. Ai-explainer xếp ở nhóm "Exam, Assessment & Results" (phục vụ trang kết quả); đây là cách gom của tôi, SRS không quy định nhóm.
4. Deployment vẽ **staging** (môi trường duy nhất theo #65), không vẽ production.

## 5. Điểm chưa khớp / chưa xác minh (nợ đồng bộ) (lịch sử 21/10/2026 — đã cập nhật tại Mục 7–8)
- Topology staging là **thiết kế**: theo CI-CD ngày 10/10, container chưa khởi động, mã chưa đẩy GitHub; chưa thấy compose/nginx/deploy.sh trong thư mục dự án để đối chiếu (chỉ có `frontend/Dockerfile`).
- `ai-explainer` trong mã có `gemini-flash.provider` riêng, thiết kế đích gọi qua llm-gateway.
- `bullmq`, `nodemailer` chưa có trong `package.json` backend.
- Luật định tuyến Nginx (đường nào vào frontend/backend) chưa được tài liệu chốt.
- SRS 15.1 nhắm 2 instance NestJS; staging chạy 1.
- Mailpit chỉ ở môi trường dev, không vẽ trên staging.
- Chưa đưa vào `docs-repo/design/`, SRS (mục III có ghi "sơ đồ thành phần/triển khai để bổ sung sau"), `DECISIONS_LOG`, weekly-log. Cần khi bạn xác nhận.

## 6. Cập nhật 24/10/2026 (nhận xét của Đăng đã đối chiếu; chốt #123)
| Điểm | Kết luận | Việc còn lại |
|---|---|---|
| Worker BullMQ chạy cùng tiến trình backend | **Chốt: giữ chung tiến trình** (staging 1 container, server 2 GB). Rủi ro: tác vụ nặng (sinh đề AI, kiểm C1–C3) chiếm CPU và có thể làm trễ API làm bài (NFR < 300 ms). Giảm thiểu: giới hạn số job đồng thời của queue, tác vụ AI chủ yếu chờ I/O; theo dõi độ trễ bằng Better Stack | Sau khi có dữ liệu đo, xét tách container worker |
| Số instance backend | **Chốt:** SRS 15.1 ghi 2 instance là mục tiêu **production**; staging chạy 1 | Sơ đồ Deployment đã đúng (staging); thêm chú thích |
| Thiếu khối Health Probe | *(Lịch sử 24/10)* Đề xuất `HealthController` nhóm Infrastructure; endpoint `/api/v1/health` và `/api/v1/ready`. Hiện tại backend **đã triển khai đủ 14 module (bao gồm `HealthModule` / `health`)** trong `app.module.ts`. | Đã hoàn thành; đã bổ sung khối `health` vào `TLCN_Component_Deployment.drawio` |
| Đường kiểm tra uptime | Better Stack ping **cả** `/api/health` (BFF frontend) **và** `/api/v1/health`, `/api/v1/ready` (backend); Nginx phải chuyển tiếp `/api/v1/*` tới backend | Ghi vào cấu hình Nginx khi có; vẽ mũi tên thứ hai trên sơ đồ |
| `prisma/migrations` trống | Đúng; artifact "migrations" trong sơ đồ là **kế hoạch**, chưa có migration đầu (điểm chặn Q1 của CI/CD) | Sinh migration đầu bằng `prisma migrate` sau khi chốt schema |
| `ai-explainer` gọi thẳng Gemini; `bullmq`, `nodemailer`, `@nestjs/terminus` chưa cài | Nợ đã ghi ở mục 5 | Sửa mã theo thiết kế |

## 7. Cập nhật đồng bộ 27–28/11/2026 (Q1–Q8 & Chốt nhóm)
- **Deployment Diagram:** Topology không thay đổi (worker tiếp tục chạy chung tiến trình backend trên staging theo chốt #123; SMTP thử nghiệm staging chọn Brevo Relay, giữ `MailPort` trung lập).
- **Component Diagram ([TLCN_Component_Deployment.drawio](file:///D:/DaiHoc/TLCN/AdaptivePlacementTestSystem/0.docs/design/component-deployment/TLCN_Component_Deployment.drawio)):**
  - `llm-gateway`: Cập nhật theo `DECISIONS_LOG.md:207–215`: môi trường thử nghiệm hiện gọi **Gemini trực tiếp qua endpoint tương thích OpenAI** (không có LiteLLM dự phòng ở chế độ thử) và `gemini-embedding-001@768` (**trạng thái pilot / chưa kiểm chứng runtime**).
  - Hàng đợi & Outbox trong PostgreSQL (`item_batch_jobs` và `review_notice_outbox` trong `schema.prisma`, đồng bộ với 19 migrations hiện hành): sinh/kiểm lô AI chạy trên hàng đợi PostgreSQL có lease (`item_batch_jobs`); thông báo đổi GV B chung (`reassign-confirmer`) dùng transactional outbox **`review_notice_outbox`** (có `lease_token`, `lease_until`, `last_error`, `sent_at`, trạng thái `DEAD`), tách riêng khỏi việc chuyển sweep nhắc hạn 08:00 và `InProcessMailQueue` (thuộc hạng mục Mail/BullMQ riêng). `batchRevision` tính SHA-256 động theo canonical JSON, không thêm cột DB.
  - `item-generation` vs `item-bank`: Route thực tế phía Admin là `POST /item-batches/generate`, `/item-batches/import/*`, `GET /item-batches/rejected-stats`, `retry-generation`/`retry-checks`/`refresh-status`; luồng Teacher Review (`UCGV14–15`) thống nhất trên `/teacher/tasks/...` và `/teacher/items/:id/...` do một controller ở `item-bank` (`@Roles(TEACHER)` only) phụ trách.
  - Ảnh PNG (`TLCN_ComponentDiagram.png`, `TLCN_DeploymentDiagram.png`) cần xuất lại từ GUI draw.io khi rà soát trình bày cuối.

## 8. Cập nhật đồng bộ Wave 4 (`11/12/2026` — `DG-05`, `Q-01`..`Q-06`)
- **Hạ tầng & Hàng đợi (`DG-05`):**
  - Bỏ **`BullMQ`** khỏi phạm vi Tiểu luận (chuyển sang `[KL]`); thay bằng `InProcessMailQueue` (gửi email mật khẩu tạm/nhắc hạn qua Brevo SMTP Relay), hàng đợi PostgreSQL **`item_batch_jobs`** (có lease) cho sinh/kiểm lô, outbox **`review_notice_outbox`** cho thông báo đổi GV B, polling nhắc hạn 08:00 GMT+7 và Dual-Write đồng bộ PostgreSQL + Redis cache.
  - Staging dùng **Cloudflare Tunnel (`cloudflared`)** thay cho container `nginx`; `Nginx` giữ làm kiến trúc tham chiếu Production / Khóa luận `[KL]`.
- **AI & Bảo mật (`Q-01`, `Q-02`, `DG-02`, `04/12`):**
  - `ai-explainer` là module giữ chỗ (`@Module({})`, đã gỡ `GeminiFlashProvider` theo Q5 11/12/2026); lời giải sinh cùng lúc với câu hỏi trong `item-generation` qua `llm-gateway`. Đã bỏ endpoint public `GET /api/v1/explanations/items/:itemId` (`Q-01` PA-B); sinh viên chỉ xem lời giải qua `GET /api/v1/sessions/:id/review`.
  - `llm-gateway` dùng kiến trúc lai Gemini (`gemini-3.5-flash-lite` + `gemini-embedding-001`) + Groq (`GROQ_MODEL=openai/gpt-oss-20b` cho G5, fail-closed không fallback Gemini).
  - `EduzApiKeyGuard` xóa fallback secret, fail-closed `503` (chưa cấu hình `EDUZ_API_KEY`) / `401` (thiếu hoặc sai key) theo `Q-02` PA-A.
- **Database migrations (`11/12/2026`):** `backend/prisma/migrations/` hiện có **`19` migrations** (từ `20261024000000_init` đến `20261128030000_roster_import_events`, khớp `backend/TECH_DEBT.md`), đã triển khai đầy đủ trên `develop`.
- **Đồng bộ sơ đồ vẽ (`draw.io`/PNG):** `TLCN_Component_Deployment.drawio` đã cập nhật `Cloudflare Tunnel (cloudflared)`, bỏ `BullMQ` (thay `InProcessMailQueue`), cập nhật `Groq API (G5 — openai/gpt-oss-20b)`, bổ sung khối `health` (đủ 14 module khớp `app.module.ts`) và đánh dấu `ai-explainer (placeholder)`; xuất lại `TLCN_ComponentDiagram.png` và `TLCN_DeploymentDiagram.png` bằng `draw.io.exe`. Nhãn `Nginx` còn lại là có chủ đích: host `farmnongviet` (dự án khác) và ghi chú NFR Production `[KL]`. Sơ đồ không có đường `/explanations/items/:itemId`.
