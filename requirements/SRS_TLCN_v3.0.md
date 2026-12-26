# BẢN ĐẶC TẢ KỸ THUẬT & THIẾT KẾ HỆ THỐNG (SRS v3.0)

> **Ghi nhận bổ sung 27/11/2026 — đồng bộ tài liệu trên nhánh `docs/complete-q1-q8-sync`:** [Quyết định bổ sung Q1–Q8/vòng đời lô/API](../decisions/20261127_BO_SUNG_Q1_Q8_VONG_DOI_LO_VA_API.md) ghi nhận chỉ thị mới về thay GV B, hủy câu tồn đọng, xử lý lô rỗng do lỗi, C3 stale, `batchRevision`, quyền xem của B cũ và outbox. Các tài liệu SRS (MD/DOCX), đặc tả Use Case (DOCX), sơ đồ lớp/schema, sequence diagram (+ PNG) và mô tả UI đã được đối chiếu đồng bộ theo bản ghi này; phần mã nguồn BE/FE, migration, kiểm thử runtime và xác nhận độc lập của nhóm vẫn là phạm vi cần hoàn tất tiếp.

> **Bổ sung Q1–Q8, cập nhật 27/11/2026:** Mỗi lô có một GV B chung tại `ItemBatch.confirmerId` và B không trùng bất kỳ GV A nào được phân công. B thấy câu ngay sau khi A duyệt câu đó; xác nhận tất cả chỉ áp dụng câu `FIRST_APPROVED` đủ điều kiện trong lô. Admin có thể giao lại GV A cho câu `DRAFT` (kèm `reason`), hoặc đổi GV B chung bằng thao tác riêng có `reason` và audit cấp lô; đổi hạn cũng bắt buộc `reason` và audit `UPDATE_DUE_DATE` cấp lô. Quá hạn chỉ cảnh báo để Admin xử lý thủ công (hoặc chủ động gọi `cancel-pending`), không tự loại, import hoặc giao lại. Email nhắc lúc 08:00 giờ Việt Nam ngày trước hạn; thông báo đổi B dùng transactional outbox. Được import một phần (`PARTIALLY_IMPORTED` sau khi đã import ≥ 1 câu và còn `SECOND_APPROVED`), lô chỉ `DONE` khi có ≥ 1 câu và mọi câu đã kết thúc (lô rỗng do lỗi sinh/import là `FAILED`). C3 stale phải chạy lại trên các câu `SECOND_APPROVED` còn lại và Admin quyết lại mọi cờ mềm. T3 hoặc G5 lỗi/chưa cấu hình thì dừng kiểm tra, thông báo và cho thử lại. Tạm dùng ngưỡng cấu hình T2 mềm 0,65/cứng 0,85, T3 mềm 0,90 và LiteLLM theo cấu hình môi trường. Mô tả này không chứng minh đã triển khai production.

**Tên đề tài:** Xây dựng hệ thống chẩn đoán năng lực ngôn ngữ toàn diện cho sinh viên tích hợp trí tuệ nhân tạo tự thích ứng

**Định vị:** Microservice độc lập, tích hợp Plug-and-Play vào Hệ sinh thái Giáo dục số EduZ

**Tọa độ ALDM-L:** Toàn diện × Diagnose × AI Assessor

**Lộ trình:** Tiểu luận chuyên ngành (3 tháng) → Khóa luận tốt nghiệp (3 tháng tiếp theo)

**Nhóm:** 2 người | **Cập nhật:** 16/12/2026 (đồng bộ tài liệu tiền phát hành theo mã nguồn BE/OpenAPI/Prisma; lịch sử v3.0 từ 14/10/2026 — Hệ thống đơn trường; Admin tạo tài khoản SV và GV (từng người hoặc import); Kỳ thi; đăng nhập email + mật khẩu; đổi/quên mật khẩu qua OTP; vòng 3 (14/10/2026): Admin tạo lô câu hỏi bằng AI hoặc import file, AI check ba điểm, duyệt hai vòng GV A và GV B, Admin kiểm tra và import cuối; cập nhật 16/12: nới lỏng BR-08 công bố kỳ nháp và bổ sung thêm nhiều thí sinh bằng dấu ',')

**[NOTE]** **Changelog v2.3:** Bổ sung 4 bản vá kiến trúc theo Team Review vòng 2: (1) Tránh lộ đề với Randomized Top-5 b-matching; (2) Chuyển Async Write (BullMQ) chống nghẽn cổ chai PostgreSQL; (3) Thêm cơ chế Early-Stop chống Deadlock kịch trần; (4) Redis State Machine chống API Race Condition.

**[NOTE]** Changelog v3.0 (từ v2.6 Final): (1) Hệ thống chỉ phục vụ một trường — bỏ khái niệm đa trường (tenant) và 3 cấp quản trị cũ, còn 3 role STUDENT / TEACHER / ADMIN; (2) GV thường chỉ xem kết quả, mọi chức năng quản trị do Admin thực hiện; (3) đăng nhập chỉ bằng email + mật khẩu, tài khoản SV và GV do Admin tạo (từng người trên giao diện hoặc import file), mật khẩu tạm gửi email; (4) thêm Kỳ thi (ExamRound) — SV phải thuộc một kỳ đang mở mới được thi, hạn phiên theo kỳ; (5) import theo "lưới tạm" cho tài khoản và danh sách thi; (6) quên mật khẩu bằng OTP 6 số qua email; (7) khóa tài khoản bằng users.is_active. Chi tiết: Mục IXb và Phụ lục A cuối tài liệu.

**[NOTE]** Changelog v3.0 vòng 3 (14/10/2026, DC-27 đến DC-45, Quyết định #110 đến #113): (1) luồng câu hỏi mới: Admin tạo lô bằng AI hoặc tự import file (lưới tạm) ⇒ AI check ⇒ Admin xem kết quả và Giao việc ⇒ GV vai A sửa/duyệt/từ chối ⇒ A gửi một gói cho GV vai B ⇒ B xác nhận hoặc loại từng câu ⇒ Admin Kiểm tra (C3) ⇒ Admin Import ⇒ FINAL_APPROVED; (2) trạng thái Item mới DRAFT → FIRST_APPROVED → SECOND_APPROVED → FINAL_APPROVED, thêm AI_REJECTED, bỏ trạng thái chờ duyệt cũ và đổi tên trạng thái đã duyệt cũ thành FINAL_APPROVED (CAT chỉ chọn FINAL_APPROVED); ItemSource được lược bỏ hoàn toàn khỏi Item (nguồn gốc xác định qua Lô ItemBatch); (3) GV không import, không có form thêm từng câu, Admin không sửa nội dung câu; (4) giải thích AI được sinh cùng lúc với câu hỏi (không sinh lazy), lưu bảng explanations; (5) khoảng irt_b hợp lệ [−4, +4] (cấu hình) khác CLAUDE.md; (6) phạm vi tăng: ai-question-generator (F-11) kéo từ Khóa luận vào Tiểu luận (F-23 đến F-28). Các đề xuất mặc định của kế hoạch sinh/duyệt đề AI bản 5 (Q-1 chọn O2, Q-3, Q-4, Q-5, Q-6) được coi là đã chấp nhận; Q-7 đến Q-10 (ngưỡng, bản quyền, mô hình embedding, pg_trgm) còn chờ chốt. Mọi tên bảng, endpoint, mã UC, màn hình và ngưỡng của phần này là đề xuất. Chi tiết: Mục IXb (9b.9 đến 9b.18) và Phụ lục A.

**[NOTE]** **Changelog 10–11/12/2026 (`Q-01`..`Q-06`, `DEF-028`):** Đồng bộ các quyết định đã chốt & merge trên `develop`: (1) `Q-01` PA-B xóa hẳn endpoint `GET /api/v1/explanations/items/:itemId` để tuân thủ SRS 15.3 Item Protection — lời giải sinh sẵn trong lô theo 9b.11 và SV chỉ xem sau thi qua `GET /api/v1/sessions/:id/review`; (2) `Q-02` PA-A `EduzApiKeyGuard` xóa fallback secret, fail-closed `503` (chưa cấu hình `EDUZ_API_KEY`) / `401` (thiếu hoặc sai key); (3) `Q-03` PA-A bổ sung `sessionStatus?: 'IN_PROGRESS' | 'COMPLETED' | 'ABANDONED'` cho response nộp bài/kiểm tra kết thúc phiên, luật K5 quá hạn `< 8` câu chuyển `ABANDONED` không tạo `LanguageProfile`; (4) `Q-04` PA-A chuyển `POST /api/v1/auth/refresh` và `POST /api/v1/auth/logout` sang `[KL]`, gỡ `JWT_REFRESH_EXPIRES_IN`; (5) `Q-05` PA-A chuẩn hóa JSON EduZ v1 (`$schema`, `ability_estimate`, `skill_profiles` với `cefr_estimate: null`, `test_metadata`, `PRE_A1` → `'Pre-A1'`) khớp `ExportForEduZUseCase`; (6) `Q-06` (Student/Teacher) & `DEF-028`: `ProfileAccessGuard` chống dò MSSV trả `404` đồng nhất (QĐ #32) và giới hạn `'me'` cho `STUDENT` (role khác `403`), báo cáo lọc `distinct: ['studentId']`, T2 `BR-27` khi GV A sửa/duyệt (`≥ 0,85` trả `422 DUPLICATE_AFTER_EDIT`, `0,65..<0,85` gắn cờ `SOFT`), `POST /api/v1/exam-rounds/:id/participants` thêm lẻ thí sinh theo `studentCode`, và bổ sung bảng `roster_import_events` (`RosterImportEvent`).

**[NOTE]** **Changelog 11/12/2026 (audit sau `develop`, `D-01`..`D-05`):** (1) `D-01`: import cuối chặn tuyệt đối khi còn `DRAFT`/`FIRST_APPROVED`; (2) `D-02`: C3 bắt buộc T1 trên nội dung hiện tại; (3) `D-03`: gateway lai, G5 và T3 fail-closed, LiteLLM chỉ khi cấu hình tường minh; (4) `D-04`: `UserRole` tài khoản chỉ 3 giá trị, `EDUZ_SERVICE` là actor API Key (không migration, chặn tạo user); (5) `D-05`: lưới EAP khóa 41 điểm. Chi tiết: `tracking/DECISIONS_LOG.md` (11/12/2026).

**[NOTE]** **Changelog 09/12/2026 (C-2/`DG-05`, C-4):** Đồng thuận 2 chiều Phương & Đăng chốt 3 đồng bộ thiết kế–hiện thực: (1) chuẩn hóa ngưỡng phân loại `cefr_confidence` theo `ConfigService` (`HIGH`: $\mathrm{SE} < 0.45$, `MEDIUM`: $0.45 \le \mathrm{SE} < 0.60$, `LOW`: $\mathrm{SE} \ge 0.60$, cấu hình qua `CAT_SE_THRESHOLD` và `CAT_SE_MEDIUM_THRESHOLD`; cờ `boundary_effect` tính độc lập theo `CAT_OUTLIER_THETA_MIN/MAX`) và khôi phục đồng bộ trạng thái CAT (`lastSkillPicked`, `thetaInit`, `priorSD`, `itemsAdministered`) khi Redis cache miss; (2) `DG-05` bỏ `BullMQ` khỏi phạm vi Tiểu luận — dùng `InProcessMailQueue` (retry SMTP), hàng đợi PostgreSQL `item_batch_jobs` có lease, outbox `review_notice_outbox`, polling nhắc hạn 08:00 GMT+7 và Dual-Write đồng bộ PostgreSQL + Redis cache (giữ `BullMQ` cho Khóa luận `[KL]`); (3) hạ tầng Staging triển khai HTTPS qua **Cloudflare Tunnel (`cloudflared`)** thay cho Nginx cục bộ (Nginx giữ làm kiến trúc tham chiếu Production/Khóa luận).

**[NOTE — lịch sử, đã được Q1–Q8 cập nhật]** Họp GVHD 03/11/2026 bỏ gói duyệt và chuyển sang giao việc theo câu; khi đó mô hình còn đặt cả reviewer_id và confirmer_id trên items. Quyết định Q1–Q8 thay thế vị trí GV B: mô hình chuẩn dùng `item_batches.confirmer_id`, còn `items.reviewer_id` là GV A. Bản schema backend hiện vẫn giữ cột confirmer legacy để tương thích dữ liệu; không suy ra cột đã được xóa ở môi trường triển khai. Chi tiết lịch sử: `20261103_QUYET_DINH_THAY_DOI_THIET_KE_CLASS_DIAGRAM.md`.

---

## I. TỔNG QUAN BÀI TOÁN

### 1.1. Bối cảnh & Động lực

Sinh viên năm nhất tại các trường Cao đẳng/Đại học phải làm **Placement Test bằng bộ đề cố định**:

- Không chính xác: sinh viên mạnh tốn thời gian câu dễ, sinh viên yếu nản với câu khó.

- Output chỉ là điểm số — không biết sinh viên yếu *ở đâu cụ thể* (Past Tense? Academic Vocab?).

- Không có dữ liệu cấu trúc cho EduZ cá nhân hóa lộ trình học.

### 1.2. Giải pháp

**Adaptive Placement Microservice** ứng dụng **CAT (IRT-Rasch)** + **AI Explainer (Gemini)**:

1. Chẩn đoán chính xác trong 20–25 câu thay vì 40–50 câu cố định.

2. Xuất **Language Competency Profile (JSON)** chuẩn hóa cho EduZ consume.

3. Microservice plug-and-play vào bất kỳ LMS nào.

### 1.3. Người dùng & Quy mô

| **Nhóm** | **Mô tả** | **Quy mô** |
| --- | --- | --- |
| Sinh viên (STUDENT) | Năm nhất làm Placement Test; tài khoản do Admin tạo (từng người hoặc import; không tự đăng ký); đăng nhập email + mật khẩu | 50–500 người/đợt |
| Giảng viên (TEACHER) | GV thường (tài khoản do Admin tạo, từng người hoặc import): xem kết quả — báo cáo thống kê (lọc theo kỳ), tra cứu hồ sơ SV; đổi/quên mật khẩu. Khi Admin giao một lô câu hỏi: vai A (sửa/duyệt/từ chối câu được giao) hoặc vai B (xác nhận/loại từng câu được giao cho mình). GV không import đề, không tạo lô | 5–20 người (gộp GV + Admin, số liệu v2.6) |
| Admin (ADMIN) | Admin của trường, siêu tập của Teacher: tạo lô câu hỏi (AI sinh hoặc import file), giao việc, theo dõi, kiểm tra và import cuối (không soạn, không sửa nội dung câu); quản lý kỳ thi + danh sách thi, tạo từng người hoặc import tài khoản, quản lý tài khoản SV/GV, nâng/thu hồi Admin; tài khoản đầu tiên tạo bằng seed | Trong tổng 5–20 người nêu trên |
| EduZ System | Consume Language Profile qua API | Machine-to-machine |

- Hệ thống đơn trường (v3.0): không có bảng đơn vị/trường, không có cột khóa theo trường; đa trường là phạm vi Khóa luận (xem Mục XVI và R13).

- Đăng nhập chỉ bằng email + mật khẩu; tài khoản người dùng (bảng `users`) chỉ có 3 role STUDENT / TEACHER / ADMIN. `EDUZ_SERVICE` không phải tài khoản mà là tác nhân máy xác thực bằng API Key, không có giao diện; enum DB vẫn giữ giá trị này để tương thích (không migration), nhưng hệ thống chặn tạo/lưu user với role này (`D-04`, 11/12/2026).

---

## II. ĐỊNH VỊ TRONG MA TRẬN ALDM-L

```
Trục X (Learning Stage):   DIAGNOSE  ← Điểm neo của toàn bộ hệ thống
Trục Y (Competency):       TOÀN DIỆN (TL: Vocabulary + Grammar | KL: + Writing)
Trục Z (AI Role):          AI ASSESSOR (chẩn đoán) + AI TUTOR (giải thích)
```

Module này là **node đầu tiên** trong vòng lặp học tập. Không có dữ liệu chẩn đoán chất lượng → các module phía sau (Đề tài 3, 4, 8) không cá nhân hóa được.

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌────────────────────────────────────────────────────────────────────────────┐
│                           EduZ Ecosystem                                   │
│  [ Learning Path Engine ]  [ Teacher Dashboard ]  [ Other Modules ]       │
└───────────────┬──────────────────────┬─────────────────────────────────────┘
                │  REST Pull           │  Webhook / BullMQ Push [KL]
                ▼                      ▼
┌────────────────────────────────────────────────────────────────────────────┐
│      Cloudflare Tunnel (Staging) / Nginx API Gateway (Prod [KL])           │
└──────────┬───────────────────────────────────────────────────────┬─────────┘
           │                                                       │
    ┌──────▼──────┐                                  ┌────────────▼──────────────┐
    │  Frontend   │                                  │   Backend Microservice    │
    │  Next.js    │◄─────────────────────────────────│   NestJS (TypeScript)     │
    │  TypeScript │                                  │   Clean Architecture      │
    └─────────────┘                                  └──────┬────────────────────┘
                                                            │
              ┌─────────────────────────────────────────────┼──────────────────┐
              │                          │                   │                  │
       ┌──────▼──────┐Sync [TL] ┌────────▼──────┐   ┌───────▼──────┐  ┌───────▼──────┐
       │ PostgreSQL  │◄─────────┤     Redis     │   │ AI Services  │  │  py-irt /    │
       │ (Source of  │BullMQ[KL]│ (State Machine│   │ Gemini Flash │  │  catR API    │
       │ Truth)      │          │  & L1 Cache)  │   │ (Explainer)  │  │  (Calibrate) │
       └─────────────┘          └───────────────┘   └──────────────┘  └──────────────┘
```

### NestJS Module Breakdown

```
src/modules/
├── health/                # (v3.0) Liveness & Readiness probe: GET /api/v1/health, GET /api/v1/ready (PostgreSQL & Redis)
├── auth/                  # JWT Auth: email + mật khẩu (argon2), đổi/quên/đặt lại mật khẩu (OTP), mustChangePassword
├── user-import/           # (v3.0) Import tài khoản SV/GV theo lưới tạm, tham số kind (UCADM08)
├── user-admin/            # (v3.0) Tạo từng tài khoản SV/GV, quản lý tài khoản SV/GV, nâng/thu hồi Admin, RolesGuard (UCADM09) [tên module: đề xuất]
├── exam-round/            # (v3.0) Kỳ thi, danh sách thi, import danh sách thi theo lưới tạm (UCADM15-17)
├── mail/                  # (v3.0) MailPort + SmtpMailAdapter (SMTP) + InProcessMailQueue (retry in-process; BullMQ [KL])
├── item-bank/             # CRUD câu hỏi + IRT params
├── item-generation/       # (v3.0 vòng 3, đề xuất) Lô câu hỏi: AI sinh + import file; ItemCheckService (C1/C2/C3), ItemDuplicateChecker; giao việc từng câu cho A/B, hạn và nhắc (UCADM11-14, UCGV14-15)
├── llm-gateway/           # (v3.0 vòng 3, đề xuất) Cổng gọi LLM dùng chung: dự phòng nhà cung cấp, cache theo hash prompt, ghi mô hình/token
├── cat-engine/            # ⭐ CAT Algorithm: IRT + EAP + Item Selection
├── test-session/          # Session management: dual-write Redis + PostgreSQL
├── language-profile/      # Tổng hợp + xuất JSON Profile
├── ai-explainer/          # Giữ chỗ (@Module({})); lời giải tiếng Việt được sinh cùng lúc với câu hỏi trong item-generation (DC-31), GeminiFlashProvider đã gỡ (Q5, 11/12/2026)
├── ai-question-generator/ # (v3.0 vòng 3: phần sinh đề đã kéo vào TL, nằm trong item-generation; không tạo thư mục riêng — đề xuất)
└── reporting/             # Dashboard báo cáo GV/Admin (lọc theo kỳ thi)
```

**[NOTE]** Thay đổi kiến trúc v3.0: (1) bỏ Adapter Pattern cho đăng nhập ngoài — gói Tiểu luận chỉ có JwtAuthProvider (email + mật khẩu), việc tích hợp đăng nhập của EduZ thuộc Khóa luận; (2) Redis dùng thêm cho lưới tạm import (TTL ~30 phút) và bản băm OTP quên mật khẩu (TTL 10 phút); (3) Theo quyết định `DG-05` (09/12/2026), Tiểu luận dùng `InProcessMailQueue` (hàng đợi gửi email trong tiến trình có retry qua `MailPort`), hàng đợi PostgreSQL `item_batch_jobs` (có lease) cho sinh/kiểm lô câu hỏi, outbox `review_notice_outbox` cho thông báo đổi B và quét định kỳ nhắc hạn 08:00 GMT+7; `BullMQ` được chuyển sang phạm vi Khóa luận `[KL]`; (4) máy chủ SMTP là hệ thống ngoài (Brevo / Gmail SMTP); (5) hệ thống đơn trường nên không còn lớp phạm vi theo trường (AccessScope/resolveScope); phân quyền chỉ theo role bằng RolesGuard dùng chung; (6) Staging triển khai HTTPS qua Cloudflare Tunnel (`cloudflared`), Nginx giữ làm kiến trúc tham chiếu Production/Khóa luận. Sơ đồ ASCII phía trên chưa vẽ SMTP; sơ đồ thành phần/triển khai chính thức xem `design/component-deployment/`.

### Thành phần mới v3.0 vòng 3 — sinh và duyệt câu hỏi (đề xuất)

| **Thành phần** | **Vai trò** | **Ghi chú** |
| --- | --- | --- |
| ItemGenerationService | Điều phối lô: nhận yêu cầu (skill, CEFR, topic, N), chạy nền qua hàng đợi PostgreSQL `item_batch_jobs` (có lease; BullMQ [KL]) các bước G1 đến G7, tạo lô, ghi tên/phiên bản mô hình và token mỗi lời gọi | UCADM11, UCADM12 |
| ItemCheckService (3 checkpoint) | Một dịch vụ, ba điểm kiểm: C1 sau khi AI sinh, C2 khi import file, C3 trước FINAL_APPROVED; tầng rẻ (luật cứng, băm, pg_trgm) chạy trước, embedding và AI chỉ chạy cho câu còn sống; kết quả gắn content_hash và được tái sử dụng | Mục 9b.12 |
| ItemDuplicateChecker (+ DuplicateStrategy) | Lọc trùng ba tầng dùng chung mọi điểm kiểm: T1 băm chuẩn hóa, T2 pg_trgm, T3 embedding (cosine tính trong ứng dụng); mỗi tầng là một strategy | DC-30, DC-35 |
| ReviewDistributionService | Chia đều câu DRAFT cho nhóm A theo thứ tự (skill, cefrTarget, createdAt, id), chia vòng tròn; giao lại A chỉ DRAFT, thay B riêng có audit | Mục 9b.13 |
| DeadlineReminderService | Nhắc lúc 08:00 giờ Việt Nam ngày trước hạn; đổi hạn cập nhật lịch nhắc tương ứng. Mã hiện hành quét định kỳ, không dùng BullMQ delayed job | Mục 9b.14; cần xác minh ở môi trường triển khai |
| LLM Gateway | Cổng gọi LLM có dự phòng nhà cung cấp, cache theo hash prompt, trần lời gọi/token mỗi lô; dùng cho sinh câu, giải thích, kiểm đáp án độc lập (G5) và embedding | Mô hình embedding chờ chốt (Q-9) |
| Thực thể mới | ItemBatch, ItemCheckResult (cùng ItemReviewEvent tùy chọn); kiểu giá trị FirstReviewDetail, SecondReviewDetail của Item (cột JSON) | Mục 6.2, 6.2b |

**[NOTE]** Bảng thành phần và phần mô tả lộ trình dưới đây là đặc tả thiết kế; không khẳng định các dịch vụ đã chạy production. Q1–Q8 thay mô hình package cũ: không còn gói A→B hay `ItemPackage`/`ItemReviewAssignment` trong quy trình chuẩn. Các thuật ngữ đó còn xuất hiện ở lịch sử và quyết định cũ, được giữ làm lịch sử và đã bị thay thế.

**[NOTE]** Q1–Q8 cập nhật mô hình duyệt theo từng câu, thay nội dung thiết kế cũ về gói A→B. Các tên lớp, module và endpoint thuộc phần item-generation vẫn là đặc tả/đề xuất cho tới khi được xác nhận từ mã và hợp đồng API tích hợp.

---

## IV. ĐẶC TẢ THUẬT TOÁN CAT — RASCH MODEL (1PL)

**[IMPORTANT]** Đây là **trái tim** hệ thống. Phần này được làm chặt theo phản hồi team review (v2.1).

### 4.1. Mô hình IRT

**Tiểu luận:** Rasch Model (1PL)

$$
P(\theta,b_i) = \frac{e^{(\theta-b_i)}}{1+e^{(\theta-b_i)}}
$$

- $\theta$ = năng lực người học

- $b_i$ = độ khó câu hỏi $i$ (đơn vị logit)

**Khóa luận (nâng cấp):** 2PL Model — thêm tham số $a_i$ (độ phân biệt).

### 4.2. Khởi tạo θ₀ — Đã điều chỉnh

**[WARNING]** **v2.1 FIX:** $\theta_0 = 0.0$ theo bảng mapping chính là **ranh giới A2/B1**, không phải giữa A2. Với sinh viên cao đẳng năm nhất (thường yếu hơn mặt bằng chung), khởi tạo tại ranh giới này khiến nhiều SV yếu phải "đi xuống" nhiều bước đầu → tốn câu hỏi, giảm hiệu quả CAT.

**Điều chỉnh:** $\theta_0 = -0.5$ (giữa dải A2: −1.0 to 0.0), phù hợp hơn với phân phối kỳ vọng của dân số mục tiêu.

$\theta_0$ có thể được cập nhật thành $\text{mean}(\theta)$ thực tế sau khi có đủ dữ liệu từ các phiên thi CAT thật (không còn phụ thuộc vào một đợt Pre-test calibration riêng, xem Mục 6.1/6.4).

### 4.3. Ability Update — EAP (Expected A Posteriori)

**Đặc tả đầy đủ (v2.1):**

| **Tham số** | **Giá trị** | **Ghi chú** |
| --- | --- | --- |
| Prior distribution | $\mathcal{N}(\mu = 0,\sigma^2 = 1)$ | Standard normal; có thể cập nhật từ data thực |
| Điểm lưới (grid points) | 41 điểm | Phân bổ đều trên $[-4,+4]$, bước 0.2 |
| Integration method | Lưới đều 41 điểm trên [−4, +4], bước 0.2, prior N(0,1) (tổng đều trên lưới (Riemann), mọi điểm cùng trọng số) | Đủ chính xác cho Rasch, không cần MCMC. Sửa mô tả theo K7 (DC-26): không dùng Gaussian–Hermite; thuật toán không đổi; số điểm khóa cứng 41, mã không đọc từ cấu hình/env (`D-05`) |

[NOTE] Sửa mô tả theo K7 (DC-26, vòng 2 phiên 23): các bản trước ghi "Gaussian–Hermite quadrature" là chưa đúng với thuật toán đã triển khai. Thuật toán EAP là tổng rời rạc trên lưới đều 41 điểm θₖ ∈ [−4, +4], bước 0.2, prior N(0,1) (tổng đều trên lưới (Riemann), mọi điểm cùng trọng số); công thức EAP/SE bên dưới giữ nguyên. *(11/12/2026, P3: các bản trước ghi "tích phân số kiểu hình thang"; mã không nhân ½ trọng số ở hai đầu mút θ = ±4 nên đúng tên là tổng Riemann đều. Sai khác số học không đáng kể vì prior tại ±4 xấp xỉ 1e−4.)* Vì các điểm cách đều nên hệ số bước 0.2 triệt tiêu giữa tử số và mẫu số. Đây là sửa mô tả, không đổi thuật toán, không đổi mã.

**Công thức EAP:**

$$
\hat{\theta}_{\mathrm{EAP}} = \frac{\sum_{k = 1}^{41} \theta_k \cdot L(\mathbf{u}|\theta_k) \cdot \pi(\theta_k)}{\sum_{k = 1}^{41} L(\mathbf{u}|\theta_k) \cdot \pi(\theta_k)}
$$

Trong đó $L(\mathbf{u}|\theta_k)$ là likelihood của chuỗi phản hồi $\mathbf{u}$ cho trước $\theta_k$.

**Standard Error:**

$$
\mathrm{SE}(\hat{\theta}) = \sqrt{\frac{\sum_{k = 1}^{41} (\theta_k-\hat{\theta})^2 \cdot L(\mathbf{u}|\theta_k) \cdot \pi(\theta_k)}{\sum_{k = 1}^{41} L(\mathbf{u}|\theta_k) \cdot \pi(\theta_k)}}
$$

**[NOTE]** **Phân biệt θ₀ và Prior (hai vai trò tách biệt):**

| | θ₀ = −0.5 | Prior N(0,1) |
|---|---|---|
| **Vai trò** | Điểm khởi tạo để chọn **câu hỏi đầu tiên** | Phân phối Bayes để ước lượng θ **sau mỗi response** |
| **Ảnh hưởng** | Chỉ ảnh hưởng item selection round 1 | Ảnh hưởng EAP estimation suốt bài thi |
| **Sau câu 1** | Không còn dùng nữa, bị thay bởi EAP | Tiếp tục đóng vai trò prior |

Hiệu ứng **shrinkage** của prior N(0,1) (kéo θ về 0 trong 20-25 câu đầu) là hành vi đúng và mong muốn của Bayesian estimation — ngăn θ bị ước lượng quá cực đoan khi còn ít data. Prior N(-0.5, 1) là lựa chọn hợp lệ hơn về mặt lý thuyết nếu biết chắc dân số có mean = -0.5, nhưng N(0,1) là chuẩn học thuật được áp dụng rộng rãi (weakly informative).  **Sau khi có calibration data thực tế (Tuần 9-10):** Có thể cập nhật prior mean thành mean(θ) thực tế của cohort để giảm shrinkage bias.

**[NOTE]** **Không dùng MLE fallback trong Tiểu luận (chốt 11/12/2026, hậu kiểm audit):** runtime chỉ dùng EAP trên lưới 41 điểm. Với prior N(0,1), EAP luôn hữu hạn kể cả khi sinh viên trả lời toàn đúng hoặc toàn sai, nên không gặp vấn đề θ → ±∞ của MLE. Mã hiện hành (`compute-eap.use-case.ts`): (1) θ được clip về [−4, +4] trong mọi trường hợp; (2) SE có sàn tối thiểu **0.1** để tránh SE = 0 do sai số số học; (3) dùng log-likelihood và chặn xác suất trong [1e−12, 1 − 1e−12] để tránh underflow. *Lịch sử:* các bản trước ghi "MLE Fallback Guard (nếu EAP bị bug)" — chỉ dùng MLE khi có ≥ 1 câu đúng và ≥ 1 câu sai, nếu chưa đủ thì dùng prior N(0, 0.5); thiết kế này chưa từng được triển khai và chuyển thành hướng tham khảo cho Khóa luận.

**[NOTE]** EAP với lưới đều 41 điểm là phần **dễ bug nhất** khi tự code TypeScript — cần viết unit test riêng với các test case biết trước (ví dụ: 5 câu đúng hết → θ phải tăng đáng kể; 5 câu sai hết → θ phải giảm; xen kẽ đúng/sai → θ hội tụ về giữa).

### 4.4. Item Selection Strategy

**Chiến lược:** Randomized Top-5 b-matching (Tiểu luận) / Sympson-Hetter Exposure Control (Khóa luận)

$$
I_i(\theta) = P_i(\theta) \cdot [1-P_i(\theta)]
$$

#### Thuật toán Tiểu luận — Randomized Top-5 b-matching

Nếu chọn câu có $b_i$ gần $\hat{\theta}$ nhất theo kiểu tất định (deterministic), mọi sinh viên khởi tạo tại cùng $\theta_0 = -0.5$ sẽ nhận cùng câu hỏi đầu tiên. Bất cứ sinh viên nào thi xong đợt sáng đều có thể tuồn câu hỏi cho đợt chiều — bài thi biến thành học thuộc lòng.

**Thuật toán đã triển khai:**

1. Lọc ra **Top-N** câu chưa sử dụng (N=5 mặc định), sắp xếp theo $|b_i-\hat{\theta}|$ tăng dần.

2. Chọn **ngẫu nhiên đều 1 câu** từ pool N câu đó (uniform random sampling).

**Ước lượng hiệu quả giảm exposure (với Item Bank 280 câu, vùng A2–B1 có ~35 câu):**

| **Chiến lược** | **Xác suất chọn câu bất kỳ ở câu đầu** | **Expected max exposure sau 100 SV** |
| --- | --- | --- |
| Deterministic (b-match tuyệt đối) | 100% cùng 1 câu | Exposure = 100% |
| Randomized Top-5 | 1/5 = 20% mỗi câu | Expected max exposure ≈ 60-70% ¹ |
| Sympson-Hetter (KL) | Capped < 30% mỗi câu | Max exposure ≤ 30% (đảm bảo) |

¹ **Ước lượng sơ bộ theo lý thuyết** (dựa trên Birthday Problem approximation với N=5, pool=35 câu vùng A2-B1, 100 SV). Chưa có mô phỏng Monte Carlo đứng sau con số này. **Sẽ xác nhận bằng dữ liệu log chọn câu thực tế sau khi CAT đi vào hoạt động** (không còn đợt Pre-test riêng để thu thập trước, xem Mục 6.1).

**[NOTE]** Randomized Top-5 không giải quyết hoàn toàn bài toán exposure (vùng A2-B1 còn 20-35 câu, 500 SV vẫn sẽ thấy lại câu cũ sau 25-50 lượt). Tuy nhiên, đây là biện pháp **phòng thủ theo chiều sâu** phù hợp với quy mô Tiểu luận: không phức tạp, không tốn thêm câu hỏi, giảm đáng kể tính tất định so với b-match tuyệt đối. **Khóa luận sẽ implement Sympson-Hetter** với exposure cap cứng ≤ 0.3 như đặc tả Mục 4.8.

**[IMPORTANT]** **Guard condition bắt buộc:** Query item selection **PHẢI** filter `WHERE status = 'FINAL_APPROVED'`. Item có status khác FINAL_APPROVED (DRAFT, FIRST_APPROVED, SECOND_APPROVED, REJECTED, AI_REJECTED) tuyệt đối không được đưa vào bài thi. Đây phải được đặt ở tầng Repository, không phải business logic.

```typescript
// ItemRepository.findForCAT() — Randomized Top-5
return this.db.query(
  `WITH TopMatches AS (
    SELECT * FROM items
    WHERE status = 'FINAL_APPROVED' AND skill = $1 AND id != ALL($2)
    ORDER BY ABS(irt_b - $3) LIMIT 5
  ) SELECT * FROM TopMatches ORDER BY RANDOM() LIMIT 1;`,
  [skill, usedIds, currentTheta],
);
```

**[NOTE]** **Kỹ năng đến lượt hết câu (chốt 11/12/2026, hậu kiểm audit):** nếu `findForCAT` không trả câu nào cho kỹ năng do `pickNextSkill()` chọn (đã dùng hết hoặc không có câu `FINAL_APPROVED` hợp lệ), hệ thống thử ngay kỹ năng còn lại và ghi `lastSkillPicked` theo kỹ năng thực sự được chọn để round-robin tiếp tục đúng; chỉ khi cả hai kỹ năng đều hết câu mới kết thúc phiên với `stopping_reason = ITEM_BANK_BOUNDARY`. Không thêm giá trị `StoppingReason` mới.

**[NOTE]** Vòng 3 (DC-39): trạng thái đã duyệt cũ được đổi tên thành FINAL_APPROVED; FIRST_APPROVED và SECOND_APPROVED là hai mức duyệt trung gian (GV vai A, GV vai B) và chưa được CAT chọn. Điều kiện lọc ở tầng Repository, Partial Index (Mục 6.2) và R9 đều đổi theo; công thức và các bước chọn câu Top-5 không đổi. Mã BE (`PrismaItemRepository.findForCAT`) và seed đã dùng `FINAL_APPROVED` (đối chiếu 11/12/2026, M5).

### 4.5. Stopping Criterion

| **Điều kiện** | **Ngưỡng** | **Loại** |
| --- | --- | --- |
| Số câu tối đa | 25 câu | Hard stop |
| Standard Error | $\mathrm{SE}(\hat{\theta}) < 0.45$ | Preferred stop (dừng sớm khi đủ tin cậy — điều chỉnh ngày 03/12/2026 từ 0.35 do giới hạn tự nhiên Rasch 1PL $I_{\max}=0.25$, mức 0.35 dùng cho mô hình 2PL ở Khóa luận) |
| Timeout (hạn phiên theo kỳ thi) | durationMinutes của kỳ thi (NOT NULL, mặc định 45 phút; 5 ≤ duration ≤ 180); expires_at = min(startedAt + durationMinutes, closesAt) | Hard stop |
| Outlier Early Stop | $\theta > 1.5$ hoặc $\theta < -2.5$ VÀ $\Delta\mathrm{SE} < 0.01$ trong 3 câu liên tiếp VÀ đã làm ≥ 8 câu | Boundary stop (Chống Item Bank Deadlock) |

**Giải thích Outlier Early Stop:**

Khi năng lực sinh viên $\theta$ vượt ra ngoài dải độ khó của Item Bank ($b_{\mathrm{min}} = -2.5$, $b_{\mathrm{max}} = +1.5$), Fisher Information tại $\theta$ xấp xỉ 0:

$$
I_i(\theta) = P_i(\theta) \cdot [1-P_i(\theta)] \approx 0\text{ khi }|\theta-b_i| \gg 0
$$

Khi đó $\mathrm{SE}(\hat{\theta})$ ngừng giảm (đi ngang) qua mỗi câu hỏi, không bao giờ đạt ngưỡng < 0.45. Nếu không có cơ chế dừng sớm, sinh viên rất giỏi hoặc rất yếu bị ép làm đủ 25 câu không phù hợp — gây trải nghiệm người dùng rất tệ.

**[NOTE]** Các mốc b_min = −2.5 và b_max = +1.5 ở đây là vùng phủ thực tế hiện tại của Item Bank (CEFR A1 đến B2) và là căn cứ của Outlier Early Stop; chúng không còn là giới hạn hợp lệ của irt_b khi nhập/lọc câu hỏi (xem NOTE về khoảng irt_b ở Mục 4.7). Công thức và ngưỡng Early Stop không đổi.

**[NOTE]** **Tại sao cần ≥ 8 câu tối thiểu:** Nếu Early Stop kích hoạt sau 5-6 câu đầu, θ ước lượng còn rất chưa ổn định — SE đi ngang ở giai đoạn đó có thể chỉ là nhiễu ngẫu nhiên, không phải boundary effect thật sự. Với ≥ 8 câu, EAP đã có đủ signal để θ hội tụ về vùng đúng trước khi quyết định dừng.

**Thuật toán phát hiện:**

```
// Sau mỗi item (kiểm tra theo thứ tự ưu tiên):
if (itemCount >= 8 && (theta > 1.5 || theta < -2.5)) {
  const dSE1 = Math.abs(SE[k]   - SE[k-1]);
  const dSE2 = Math.abs(SE[k-1] - SE[k-2]);
  if (dSE1 < 0.01 && dSE2 < 0.01) {
    // SE đi ngang 3 câu liên tiếp sau ≥8 câu → dừng sớm
    stopReason = 'item_bank_boundary';
    boundaryEffect = true;
    break;
  }
}
```

**Output và thông báo — Phân biệt rõ 2 khái niệm:**

**[IMPORTANT]** **θ > 1.5 / θ < -2.5 ≠ "ngoài CEFR"** — đây là "ngoài vùng phủ của Item Bank hiện tại", không phải ngoài thang CEFR. Ví dụ: SV B2 thật (θ=1.7) vẫn được xếp loại B2 đúng ở Mục 4.6, nhưng hệ thống không có đủ câu khó để đo thêm (b_max ≈ +1.5 < 1.7). Hai khái niệm này phải được tách bạch rõ trong thông báo:

| **Trường hợp** | **cefr_level** | **boundary_effect** | **Thông báo hiển thị** |
| --- | --- | --- | --- |
| θ=1.7 (B2 thật, ngoài item bank) | B2 | true | *"Hệ thống đã xếp loại bạn ở B2. Kết quả có thể chưa phân biệt tốt B2 với C1 vì ngân hàng đề chưa có câu đủ khó ở vùng này."* |
| θ=2.3 (C1+, ngoài CEFR và item bank) | C1+ | true | *"Năng lực của bạn vượt ngoài phạm vi đánh giá hiện tại (C1+). Vui lòng liên hệ Giảng viên để được tư vấn bổ sung."* |
| θ=-2.8 (Pre-A1, ngoài CEFR và item bank) | Pre-A1 | true | *"Năng lực của bạn chưa đến mức A1. Vui lòng liên hệ Giảng viên để được hỗ trợ thêm."* |

**[NOTE]** Thứ tự ưu tiên dừng: **SE < 0.45** > **Boundary Stop (≥8 câu)** > **Hard Stop 25 câu** > **Timeout**. *(Ghi chú toán học 03/12/2026: Với Rasch 1PL $a=1.0$ và prior $N(0,1)$, thông tin Fisher tối đa $I_{\max}(\theta)=0.25$ nên sau 25 câu trên lưới EAP 41 điểm, $\mathrm{SE}_{\min} \approx 0.377 > 0.35$; nâng ngưỡng lên **0.45** giúp dừng trung bình 17–18 câu và >91% phiên đạt chuẩn dừng sớm trong trần 25 câu. Ngưỡng 0.35 sẽ được áp dụng khi nâng cấp lên mô hình 2PL ở giai đoạn Khóa luận.)*

**[IMPORTANT]** Hạn phiên theo kỳ thi (v3.0, thay Timeout cố định 45 phút của v2.6): "45 phút" nay là giá trị mặc định, có thể ghi đè theo từng kỳ (durationMinutes). Hạn của mỗi phiên expires_at = min(startedAt + durationMinutes, closesAt) được tính một lần lúc bắt đầu phiên và lưu vào test_sessions.expires_at; sửa kỳ thi sau đó không đổi hạn của phiên đang chạy. Ví dụ kỳ 10:00–11:00, durationMinutes = 60: SV vào 10:30 còn 30 phút; vào 10:05 còn 55 phút.

- Quá hạn xử lý theo luật K5 (#77): đã làm ≥ 8 câu ⇒ phiên COMPLETED với stopping_reason = TIMEOUT; dưới 8 câu ⇒ ABANDONED (SV được thi lại trong cùng kỳ nếu cửa sổ còn mở).

- Hạn phiên so với expires_at lưu ở PostgreSQL, không dựa vào TTL của Redis (TTL 7200 giây ở Mục VIII/15.2 chỉ là thời hạn cache để khôi phục phiên).

- Giới hạn 25 câu, ngưỡng SE < 0.45 và Outlier Early Stop không đổi.

### 4.6. Mapping θ → CEFR

| **Theta (θ)** | **CEFR** | **Ghi chú** |
| --- | --- | --- |
| $\theta < -2.0$ | Pre-A1 | ⚠️ Ngoài phủ sóng Item Bank — xem mục 4.7 |
| $-2.0 \leq \theta < -1.0$ | A1 | Phủ bởi Item Bank |
| $-1.0 \leq \theta < 0.0$ | A2 | Phủ bởi Item Bank |
| $0.0 \leq \theta < 1.0$ | B1 | Phủ bởi Item Bank |
| $1.0 \leq \theta < 2.0$ | B2 | Phủ bởi Item Bank |
| $\theta \geq 2.0$ | C1+ | ⚠️ Ngoài phủ sóng Item Bank — xem mục 4.7 |

### 4.7. Ceiling / Floor Effect — Giới hạn đã biết

**[WARNING]** Item Bank chỉ phủ CEFR A1–B2 (logit $b \approx -2.5$ đến $+1.5$). Sinh viên rơi vào **Pre-A1 hoặc C1+** sẽ không có item đủ dễ/khó để đo chính xác → $\mathrm{SE}(\theta)$ khó đạt < 0.45 → hầu hết bị hard-stop ở 25 câu với độ tin cậy thấp.

**[NOTE]** Khoảng irt_b (v3.0 vòng 3, DC-34, Quyết định #107): khoảng hợp lệ của irt_b khi nhập/lọc câu hỏi (luật cứng tầng 1 của AI check, Mục 9b.12) là [−4, +4] và là tham số cấu hình, thay cho [−2.5, +1.5] mà CLAUDE.md đang ghi cho "boundary Item Bank". CLAUDE.md không áp dụng trực tiếp cho phần này; việc sửa CLAUDE.md chỉ ở dạng đề xuất (Q-12). Lý do theo quyết định: kế hoạch sinh/duyệt đề AI bản 5 chốt khoảng này ở DC-34; kế hoạch không ghi thêm lý do (diễn giải của AI: để câu AI sinh hoặc import có irt_b gợi ý ngoài vùng A1 đến B2 không bị loại cứng, còn vùng phủ thực tế vẫn như mô tả ở trên). Đối chiếu công thức CAT: mô hình Rasch, EAP trên lưới 41 điểm [−4, +4], SE, chọn Top-5 theo |b − θ|, tiêu chí dừng đều không đổi. Phần còn lại là kiểm tác động lên việc chọn câu CAT bằng test (Q-12, chưa làm).

**Xử lý trong TL:**

- Report kết quả với warning flag: "boundary_effect": true trong JSON Profile.

- Hiển thị cho SV: *"Hệ thống đánh giá bạn thuộc nhóm [Pre-A1/C1+] — kết quả ở vùng biên có thể kém chính xác hơn. Vui lòng liên hệ Giảng viên."*

**Giá trị và nhãn CEFR (chốt 14/11/2026):** mã trong cơ sở dữ liệu, API và mã nguồn dùng đúng tên enum `CEFRLevel` (`PRE_A1`, `A1`, `A2`, `B1`, `B2`, `C1_PLUS`); nhãn hiển thị lấy từ một bảng ánh xạ duy nhất `CEFR_LABELS` (`PRE_A1` → "Pre-A1", `C1_PLUS` → "C1+", các mức còn lại giữ nguyên).

**Phân loại độ tin cậy `cefr_confidence` (`CEFRConfidence`, đồng thuận 09/12/2026 — C-4):**

| **Mức (`CEFRConfidence`)** | **Điều kiện $\mathrm{SE}(\hat{\theta})$** | **Ghi chú cấu hình** |
| --- | --- | --- |
| `HIGH` (`"high"`) | $\mathrm{SE} < \text{seThreshold}$ (mặc định `0.45`) | Đọc `CAT_SE_THRESHOLD = 0.45` từ `ConfigService` (cờ `boundary_effect` tính độc lập từ `CAT_OUTLIER_THETA_MIN = -2.5` và `CAT_OUTLIER_THETA_MAX = 1.5`) |
| `MEDIUM` (`"medium"`) | $\text{seThreshold} \le \mathrm{SE} < \text{seMediumThreshold}$ (mặc định `0.60`, tức `[0.45, 0.60)`) | Đọc `CAT_SE_MEDIUM_THRESHOLD = 0.60` từ `ConfigService` (giữ độ rộng dải `0.15` tương xứng sau `DC-46`) |
| `LOW` (`"low"`) | $\mathrm{SE} \ge \text{seMediumThreshold}$ (`0.60`) | Phiên thiếu `seAfter`/`seFinal` fallback về `priorSD = Math.sqrt(priorVariance)` (`1.0`, cùng `thetaInit = -0.5`), tránh báo khống độ tin cậy |

**[NOTE]** **Khôi phục trạng thái khi Redis cache miss (C-4):** Khi cache Redis không có hoặc hết hạn, `ResumeSessionUseCase`, `GetCurrentRoundSessionUseCase`, `TestSessionController.getNextItem` và `SubmitResponseUseCase` khôi phục đồng bộ `theta`, `se`, `lastSkillPicked`, `thetaInit`, `priorSD = Math.sqrt(priorVariance)` (mặc định `1.0`, `thetaInit = -0.5` fallback) và `itemsAdministered` từ PostgreSQL (`session_responses`); đồng thời đồng bộ `thetaInit` & `priorSD` tại các điểm fallback `TIMEOUT`/`GetSessionResult`.

**Hướng mở rộng (KL):** Bổ sung item Pre-A1 (b < −2.5) và B2+ (b > +1.5).

**[NOTE]** **Cập nhật ngân hàng câu hỏi trên Production (`18/12/2026`):** Bổ sung `10` câu sạch (`4 Pre-A1`, `6 C1+`) vào môi trường Production, nâng tổng số lên **`587` câu `FINAL_APPROVED`** (tập trung cốt lõi ở dải `A1–B2` theo thiết kế trên, đồng thời trải đủ 6 bậc `Pre-A1`–`C1+` nhằm đáp ứng tiêu chí `C3` của bản cam kết v2.1). Do mật độ ở hai vùng biên vẫn còn mỏng, hệ thống vẫn duy trì cơ chế `Outlier Early Stop` + cờ `boundary_effect` và tiếp tục mở rộng ngân hàng hai đầu biên ở giai đoạn Khóa luận (`[KL]`).

### 4.8. Item Exposure Control — Rủi ro cần ghi nhận

**[CAUTION]** **Rủi ro lộ đề (Item Exposure):** Item bank 250 câu với 50–500 SV/đợt. Vùng A2–B1 (xung quanh θ = 0) có mật độ item mỏng nhất. Các câu phổ biến (b ≈ 0) sẽ bị chọn lặp lại nhiều lần → SV thi sau có thể biết trước câu hỏi từ SV thi trước trong cùng đợt.

**Đây khác với F-16 (Anti-Cheating trong lúc thi).**

**Không implement trong TL** (do item bank còn nhỏ và chưa đủ dữ liệu để ước lượng exposure rate). Ghi nhận trong Risk Register.

**Hướng giải quyết sau (KL):** Randomized Item Selection với exposure constraint — chỉ chọn câu có $\text{exposure\_rate} < 0.3$ (Sympson-Hetter method hoặc đơn giản hơn là max-use cap).

---

## V. KIẾN TRÚC IRT — HAI QUY TRÌNH TÁCH BIỆT (v2.2)

**[IMPORTANT]** Phiên bản trước gộp nhầm hai bài toán hoàn toàn khác nhau vào một "lựa chọn A/B". Đây là tái cơ cấu lại đúng.

Runtime EAP (ước lượng năng lực) và Offline Calibration (hiệu chỉnh tham số item) là **hai quy trình độc lập** về mục đích, tần suất và yêu cầu kỹ thuật:

|  | **Runtime EAP** | **Offline Calibration** |
| --- | --- | --- |
| Mục đích | Ước lượng θ sau mỗi câu trả lời | Tính toán lại b_i từ dữ liệu thực |
| Tần suất | 25 lần/bài thi, realtime | 1-2 lần/kỳ thi, batch |
| Yêu cầu latency | < 50ms (trong 1 HTTP request) | Không giới hạn (chạy offline) |
| Yêu cầu accuracy | Đủ tốt để chọn item tiếp theo | Cao nhất có thể (MMLE) |

---

### Quyết định 1 (Bắt buộc): Runtime Ability Estimation = TypeScript tự implement

**Lý do bắt buộc:** Latency. Mỗi khi sinh viên submit câu trả lời, hệ thống phải tính EAP và trả về câu tiếp theo trong < 50ms. Nếu gọi sang Python REST endpoint bên ngoài (py-irt), mỗi request tốn thêm:

- Network round-trip: 10-50ms

- Python cold-start nếu container sleep: 500ms+

- Với 25 lần/bài thi và 500 SV đồng thời → không thể chấp nhận.

**Kết luận:** EAP runtime **luôn là TypeScript tự code** — không có lựa chọn nào khác về mặt kiến trúc.

| **Tiêu chí** | **Đánh giá** |
| --- | --- |
| Tính học thuật | ✅ Cao — hiểu sâu, biểu hiện tốt trong báo cáo và defense |
| Latency | ✅ In-process, < 5ms |
| Rủi ro | 🟡 EAP với lưới 41 điểm dễ bug → cần unit test kỹ (xem Mục 4.3) |
| Phù hợp khi GVHD yêu cầu "tự xây dựng mô hình" | ✅ Có source code tự viết toàn bộ |

---

### Quyết định 2 (Linh hoạt): Offline Calibration = py-irt hoặc tự code

Đây là quy trình chạy batch, offline, 1-2 lần/kỳ. Không có yêu cầu latency nên có thể linh hoạt hơn. **Không bắt buộc trong Tiểu luận** (Tiểu luận không tự chạy calibration ban đầu — xem Mục 6.1/6.4); có thể triển khai sau này khi cần tinh chỉnh lại b_i từ dữ liệu sử dụng thực tế (F-12, hướng Khóa luận).

| **Tiêu chí** | **Phương án A: py-irt (Python)** | **Phương án B: catR (R)** |
| --- | --- | --- |
| Accuracy | ✅ MMLE chuẩn, được kiểm chứng | ✅ Chuẩn học thuật, nhiều paper dùng |
| Học thuật | ✅ Dễ cite | ✅ Dễ cite hơn (R phổ biến trong Psychometrics) |
| Tích hợp | Docker Python service nhỏ | Docker R service |
| Output | JSON params | CSV/JSON params |

**Khuyến nghị:** Dùng **py-irt** vì team đã có Python environment (Gemini API). Chạy dưới dạng Docker sidecar, chỉ invoke khi chạy calibration job, không liên quan đến runtime của backend.

---

## VI. NGÂN HÀNG CÂU HỎI (ITEM BANK)

### 6.1. Kế hoạch Bootstrap — Đã điều chỉnh Timeline

**[WARNING]** v2.6 FIX (thay v2.1): Kế hoạch tự tổ chức Pre-test tuyến tính cho ≥60 sinh viên (đã đặc tả ở v2.1–v2.5) bị loại khỏi phạm vi Tiểu luận theo nhận xét GVHD — khối lượng tổ chức một đợt thi riêng cho ≥60 SV là quá lớn so với quy mô nhóm 2 người/12 tuần. Thay vào đó, b_i ban đầu được lấy từ nguồn câu hỏi/ngân hàng đề đã có độ khó chuẩn hóa từ trước (xem NOTE bên dưới và Mục 6.4).

| **Giai đoạn** | **Nội dung** | **Tuần (TL)** |
| --- | --- | --- |
| 0 — AI Generation | Gemini sinh theo lô qua module item-generation (F-23; TL sinh đúng N rồi lọc bằng AI check C1, sinh dư là `[KL]`) hoặc Admin import file (F-24); mục tiêu ~300 câu Vocab/Grammar (dự phòng 20% bị loại) | 1–2 |
| 1 — Expert Validation | Duyệt hai vòng: GV vai A sửa/duyệt, GV vai B xác nhận (F-26, F-27); Admin kiểm tra C3 và import (F-28) → giữ lại ~250 câu FINAL_APPROVED | 3–4 |
| 2 — Sourcing độ khó chuẩn | Tìm nguồn câu hỏi/ngân hàng đề đã được chuẩn hóa độ khó (CEFR-graded hoặc đã IRT-calibrated); đối chiếu và gán b_i ban đầu cho từng câu trong Item Bank dựa trên nguồn đó — thay cho việc tự tổ chức Pre-test và tự chạy calibration | 7–8 |
| 3 — Validate & Fallback | Kiểm tra tính hợp lý của b_i đã gán (đối chiếu CEFR anchor Mục 4.6, GV Ngoại ngữ review chéo); gán b_i fallback theo CEFR anchor cho item không tìm được độ khó chuẩn từ nguồn | 9–10 |
| 4 — Activate CAT | Deploy item bank đã gán độ khó chuẩn; bắt đầu CAT thật | 11 |

**[NOTE]** **Nguồn câu hỏi độ khó chuẩn:** ưu tiên tìm ngân hàng đề đã được chuẩn hóa độ khó theo CEFR hoặc đã IRT-calibrated công khai, quy đổi/đối chiếu sang thang logit của hệ thống (xem Mục 4.6). Nguồn cụ thể chưa chốt tại thời điểm v2.6 — xem tracking/DECISIONS_LOG.md. **Tiêu chí fallback** nếu một item không tìm được độ khó chuẩn từ nguồn tham chiếu: gán b_i tạm thời theo **CEFR anchor** (giá trị giữa dải logit ứng với cefr_target của item — xem bảng Mục 4.6), đánh dấu calibrated = false, và GV Ngoại ngữ review kỹ các item fallback này trước khi các câu này được Admin import thành FINAL_APPROVED.

### 6.2. PostgreSQL Schema — Items Table

```
CREATE TABLE items (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    content         TEXT NOT NULL,
    options         JSONB NOT NULL,          -- {"A": "...", "B": "...", "C": "...", "D": "..."}
    correct_answer  CHAR(1) NOT NULL,        -- 'A' | 'B' | 'C' | 'D'
    skill           VARCHAR(20) NOT NULL,    -- 'vocabulary' | 'grammar'
    topic_tag       VARCHAR(50),             -- 'past_simple' | 'academic_vocab' | ...
    cefr_target     VARCHAR(3) NOT NULL,     -- 'A1' | 'A2' | 'B1' | 'B2'
    irt_b           FLOAT NOT NULL,          -- Difficulty (logit); hợp lệ [-4, +4], cấu hình (DC-34)
    irt_a           FLOAT DEFAULT 1.0,       -- Discrimination [2PL — KL, default 1.0 = Rasch]
    -- NOTE: irt_c là field DỰ PHÒNG cho KL (3PL guessing parameter).
    -- KHÔNG được sử dụng trong thuật toán Rasch 1PL hiện tại của TL.
    irt_c           FLOAT DEFAULT 0.25,      -- [RESERVED - KL only, 3PL]

    -- Approval workflow fields (bắt buộc để CAT không chọn nhầm item DRAFT)
    status          VARCHAR(20) DEFAULT 'DRAFT',  -- 'DRAFT' | 'FIRST_APPROVED' | 'SECOND_APPROVED' | 'FINAL_APPROVED' | 'REJECTED' | 'AI_REJECTED'
    approved_by     UUID REFERENCES users(id),    -- Admin bấm Import; NULL tới khi FINAL_APPROVED
    approved_at     TIMESTAMPTZ,                  -- NULL tới khi FINAL_APPROVED
    content_hash    VARCHAR(64),                  -- v3.0 vòng 3: SHA-256 (hex) của nội dung + đáp án + giải thích đã chuẩn hóa (T1)
    generated_from_ref_ids UUID[] NOT NULL DEFAULT ARRAY[]::UUID[], -- ID các câu mẫu trong DB dùng làm few-shot khi sinh AI
    batch_id        UUID NOT NULL REFERENCES item_batches(id),   -- lô sinh/import; bắt buộc (quyết định 16/10/2026), câu seed thuộc lô seed
    reviewer_id     UUID REFERENCES users(id),     -- GV vai A được giao; NULL tới khi Admin giao việc
    first_review    JSONB,                         -- FirstReviewDetail { dueAt, action (APPROVE | REJECT | null), reviewedAt, comment, originalSnapshot }
    second_review   JSONB,                         -- SecondReviewDetail { dueAt, action (CONFIRM | REMOVE | null), confirmedAt, comment }
    first_reminder_sent  BOOLEAN NOT NULL DEFAULT false,   -- cờ kỹ thuật của job nhắc hạn vòng 1; cột riêng để job không ghi đè JSON kết quả duyệt
    second_reminder_sent BOOLEAN NOT NULL DEFAULT false,   -- tương tự cho vòng 2
    first_assignment_notice_sent BOOLEAN NOT NULL DEFAULT false, -- email báo giao việc cho A
    second_assignment_notice_sent BOOLEAN NOT NULL DEFAULT false, -- email báo giao việc cho B
    -- Audit: chỉ item có status='FINAL_APPROVED' được CAT engine dùng (xem Mục 4.4)

    calibrated      BOOLEAN DEFAULT FALSE,   -- Đã calibrate thực tế chưa?
    times_used      INT DEFAULT 0,
    exposure_rate   FLOAT DEFAULT 0.0,       -- [RESERVED / KL – chưa migrate trong schema.prisma] Tỉ lệ xuất hiện/tổng phiên thi
    p_value         FLOAT,                   -- [RESERVED / KL – chưa migrate trong schema.prisma] Tỉ lệ trả lời đúng thực tế
    item_fit_mnsq   FLOAT,                   -- [RESERVED / KL – chưa migrate trong schema.prisma] Rasch item fit (MNSQ, expected ≈ 1.0)
    created_at      TIMESTAMPTZ DEFAULT NOW(),
    updated_at      TIMESTAMPTZ DEFAULT NOW()
);

-- Index cho CAT query performance
CREATE INDEX idx_items_cat ON items(status, skill, irt_b) WHERE status = 'FINAL_APPROVED';
-- Hộp việc GV B được truy vấn theo item_batches.confirmer_id kết hợp status của Item.
-- Chỉ mục lọc trùng (v3.0 vòng 3, đề xuất)
CREATE INDEX idx_items_content_hash ON items (content_hash);                      -- T1: băm chuẩn hóa
CREATE INDEX idx_items_content_trgm ON items USING GIN (content gin_trgm_ops);    -- T2: extension được bật trong migration 20261126120400_enable_pg_trgm; quyền CREATE EXTENSION cần có ở môi trường áp dụng
```

**[NOTE]** DDL items: `approved_by` / `approved_at` ghi Admin bấm Import (chuyển câu sang FINAL_APPROVED); hai vòng duyệt được lưu trong `first_review` / `second_review`, audit ở `item_review_events`. Mô hình chuẩn Q1–Q8 dùng `item_batches.confirmer_id` làm nguồn GV B duy nhất, không có `items.confirmer_id`; backend có thể còn cột legacy để tương thích dữ liệu. Bảng audit có `batch_id NOT NULL`, `actor_id NOT NULL`, `item_id` nullable cho sự kiện cấp batch. Trạng thái lô gồm `PARTIALLY_IMPORTED`. (18 migration nền tại 28/11/2026 trên nhánh `chore/sync-prisma-schema-q1-q8`; hiện 19 migration sau `20261128030000_roster_import_events`.)

**[NOTE]** Lô seed (quyết định 16/10/2026): mọi câu thuộc một lô, kể cả câu seed. Script cài đặt phải tạo tài khoản Admin hệ thống trước (ví dụ admin@apt.edu.vn), sau đó lấy id Admin điền vào created_by của các lô seed. Mỗi lô seed ghi source = IMPORTED, status = DONE, requested_count = NULL, name = tên bộ nguồn (một lô cho mỗi bộ: CEFR-J, CLOTH, đề GV tự soạn); câu nạp vào gán batch_id đúng lô. Migration cho dữ liệu cũ: gán batch_id của các câu chưa có lô vào lô seed tương ứng rồi mới đặt NOT NULL. Lô seed không chạy C1/C2/C3 và không có giao việc.

### 6.2b. Bảng bổ sung cho lô, giao việc và kiểm tra (v3.0 vòng 3 — đề xuất)

```
CREATE EXTENSION IF NOT EXISTS pg_trgm;   -- cần quyền CREATE EXTENSION; migration đã có, kiểm tra quyền môi trường triển khai

-- Enum (mô tả): ItemStatus = DRAFT | FIRST_APPROVED | SECOND_APPROVED | FINAL_APPROVED | REJECTED | AI_REJECTED
--              (Item không còn trường source: nguồn gốc lưu tại item_batches.source, enum ItemBatchSource = AI_GENERATED | IMPORTED; quyết định 16/10/2026)

CREATE TABLE item_batches (
    id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    source              VARCHAR(20) NOT NULL,          -- ItemBatchSource: AI_GENERATED | IMPORTED
    name                VARCHAR(100),                  -- nhãn tùy chọn; lô seed ghi tên bộ nguồn (CEFR-J, CLOTH, GV tự soạn)
    created_by          UUID NOT NULL REFERENCES users(id),   -- Admin
    import_operation_id UUID UNIQUE,                   -- khóa idempotency khi lưu lô (28/11)
    import_group_id     UUID,                          -- gom nhóm các lô con tách từ 1 lần import (tối đa 50 câu/lô)
    import_part         INT,                           -- số thứ tự lô con trong import_group_id (>= 1)
    skill               VARCHAR(20),                   -- lô AI: bắt buộc; lô import: NULL (mỗi dòng có Skill/CEFR riêng)
    cefr_target         VARCHAR(3),
    topic_tag           VARCHAR(50),
    requested_count     INT,                           -- N (lô AI, tối đa 50 câu/lô)
    ai_call_count       INT NOT NULL DEFAULT 0,        -- bộ đếm nguyên tử số lượt gọi AI thực tế
    ai_call_limit       INT NOT NULL DEFAULT 250,      -- trần 250 lượt gọi AI mỗi lô
    confirmer_id        UUID REFERENCES users(id),     -- một GV B chung toàn bộ lô; NULL trước khi giao việc
    status              VARCHAR(24) NOT NULL,          -- GENERATING | IMPORTING | CHECKING | READY_TO_ASSIGN | IN_REVIEW |
                                                       -- READY_TO_FINALIZE | FINAL_CHECKED | PARTIALLY_IMPORTED | DONE | FAILED | PARTIAL
    failure_reason      VARCHAR(100),                  -- mã lý do khi lô FAILED (VD: NO_VALID_ITEMS_GENERATED, BATCH_BUDGET_EXCEEDED)
    created_at          TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at          TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE item_batch_jobs (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    batch_id        UUID NOT NULL REFERENCES item_batches(id) ON DELETE CASCADE,
    kind            VARCHAR(16) NOT NULL,              -- GENERATE | CHECK
    status          VARCHAR(16) NOT NULL DEFAULT 'PENDING', -- PENDING | RUNNING | DONE | FAILED
    attempts        INT NOT NULL DEFAULT 0,
    available_at    TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    lease_token     UUID,
    lease_until     TIMESTAMPTZ,
    last_error      VARCHAR(100),                      -- VD: AI_BUDGET_EXCEEDED
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE review_notice_outbox (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    batch_id        UUID NOT NULL REFERENCES item_batches(id) ON DELETE CASCADE,
    recipient_id    UUID NOT NULL REFERENCES users(id) ON DELETE RESTRICT,
    status          VARCHAR(16) NOT NULL DEFAULT 'PENDING', -- PENDING | PROCESSING | SENT | CANCELLED | DEAD
    attempts        INT NOT NULL DEFAULT 0,
    available_at    TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    lease_token     UUID,
    lease_until     TIMESTAMPTZ,
    last_error      VARCHAR(200),
    sent_at         TIMESTAMPTZ,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Mô hình duyệt theo từng câu (03/11/2026); package/assignment tables không thuộc schema chuẩn.
-- GV B chung lấy từ item_batches.confirmer_id; items.confirmer_id legacy (nếu có trong backend) không phải nguồn sự thật.
-- audit cấp batch: batch_id và actor_id bắt buộc; item_id nullable.
-- Trạng thái lô chuẩn có PARTIALLY_IMPORTED; PARTIAL là trạng thái sinh thiếu riêng biệt, chỉ dùng ở [KL] (Q-06 B4); TL giữ enum để không migration nhưng không đặt giá trị này.
-- Outbox Đợt 1 (review_notice_outbox) chỉ áp dụng cho thông báo đổi GV B (18 migration nền tại 28/11/2026 trên nhánh chore/sync-prisma-schema-q1-q8; hiện 19 migration sau 20261128030000_roster_import_events).

CREATE TABLE item_embeddings (
    item_id         UUID PRIMARY KEY REFERENCES items(id),
    vector          FLOAT8[] NOT NULL,              -- Float[]; cosine tính trong ứng dụng
    model           VARCHAR(100) NOT NULL,          -- mặc định pilot gemini-embedding-001@768 (chưa kiểm chứng runtime)
    content_hash    VARCHAR(64) NOT NULL,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE item_check_results (
    id                     UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    item_id                UUID NOT NULL REFERENCES items(id) ON DELETE CASCADE,
    checkpoint             VARCHAR(2) NOT NULL,            -- C1 | C2 | C3
    content_hash           VARCHAR(64) NOT NULL,           -- kết quả gắn với hash: hash không đổi thì tái sử dụng
    level                  VARCHAR(4) NOT NULL,            -- PASS | SOFT | HARD
    reason_codes           TEXT[],                         -- ItemCheckReasonCode (6 mã chuẩn hóa tại @apt/shared-types v3.1.0)
    suspected_duplicate_id UUID REFERENCES items(id) ON DELETE SET NULL, -- Nullable có chủ đích: chỉ có khi lý do là nghi trùng (T1/T2/T3)
    checked_at             TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE item_review_events (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    batch_id        UUID NOT NULL REFERENCES item_batches(id),
    item_id         UUID REFERENCES items(id),
    actor_id        UUID NOT NULL REFERENCES users(id),
    action          VARCHAR(24) NOT NULL,           -- APPROVE | REJECT | CONFIRM | REMOVE | CONFIRM_ALL | IMPORT |
                                                    -- ASSIGN | REASSIGN | REASSIGN_CONFIRMER | UPDATE_DUE_DATE | ACCEPT_FLAG | CANCEL_PENDING
                                                    -- (cấp lô item_id = NULL: CONFIRM_ALL, UPDATE_DUE_DATE, CANCEL_PENDING, REASSIGN_CONFIRMER)
    details         JSONB,                          -- audit cấp batch: itemIds/count, old/new dueAt, reason
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
```

Kiểm tra vai trò ở tầng ứng dụng: B chung của lô không được đồng thời là GV A của bất kỳ câu nào trong lô; request giao việc phải bị từ chối nếu vi phạm.

### 6.3. Phân bổ Item Bank

| **Kỹ năng** | **A1** | **A2** | **B1** | **B2** | **Tổng** |
| --- | --- | --- | --- | --- | --- |
| Vocabulary | 40 | 45 | 45 | 30 | 160 |
| Grammar | 30 | 35 | 35 | 20 | 120 |
| Tổng | 70 | 80 | 80 | 50 | 280 |

*(Sinh nhiều hơn mục tiêu để dự phòng bị loại trong quá trình validation)*

---

### 6.4. Quy trình Huấn luyện (Calibration) mô hình IRT và Nguồn dữ liệu

Trong ngữ cảnh CAT, "huấn luyện mô hình" (Training) chính là quá trình **Hiệu chỉnh (Calibration)** tham số độ khó $b_i$ của các câu hỏi dựa trên xác suất thống kê.

- **Nguồn dữ liệu lấy từ đâu?** Dữ liệu huấn luyện là một **Ma trận phản hồi nhị phân (Response Matrix)**. Mỗi dòng là một sinh viên, mỗi cột là một câu hỏi, giá trị 1 là trả lời đúng, 0 là sai.

- **Giai đoạn 1 (Lấy độ khó ban đầu - Cold Start):** Không tự tổ chức Pre-test/khảo sát riêng để thu response matrix. Thay vào đó, b_i ban đầu được lấy/quy đổi từ một nguồn câu hỏi/ngân hàng đề đã có độ khó chuẩn hóa từ trước (xem Mục 6.1) — item bank đi vào hoạt động CAT ngay, không cần chờ thu thập dữ liệu và chạy calibration trước.

- **Giai đoạn 2 (Học liên tục — tinh chỉnh, hướng Khóa luận):** Khi hệ thống CAT đi vào hoạt động thực tế, mỗi lượt sinh viên thi sẽ tiếp tục sinh ra dữ liệu. Hệ thống lưu trữ lịch sử này tại bảng session_responses; dữ liệu này có thể dùng để tinh chỉnh lại b_i sau này khi đã đủ số lượng response/item (không bắt buộc cho Tiểu luận).

- **Cách Train (Calibrate) — nếu thực hiện tinh chỉnh lại (không bắt buộc ở TL):** Xuất Ma trận phản hồi từ Database, đưa vào thư viện py-irt (sử dụng thuật toán Marginal Maximum Likelihood Estimation - MMLE). Thuật toán sẽ phân tích chéo tỷ lệ đúng/sai của tất cả sinh viên trên tất cả câu hỏi để tính toán ra b_i chính xác cho từng câu, sau đó hệ thống cập nhật lại b_i vào Item Bank.

## VII. LANGUAGE COMPETENCY PROFILE — JSON SCHEMA

### Schema v1 (Tiểu luận)

```
{
  "$schema": "https://eduz.vn/schemas/language-profile/v1",
  "student_id": "SV2026-001",
  "test_session_id": "550e8400-e29b-41d4-a716-446655440000",
  "completed_at": "2026-09-09T10:35:22+07:00",

  "ability_estimate": {
    "theta": -0.28,
    "standard_error": 0.31,
    "confidence_interval_95": [-0.89, 0.33]
  },

  "cefr_level": "A2",
  "cefr_confidence": "high",

  "boundary_effect": false,

  "skill_profiles": {
    "vocabulary": {
      "score_percent": 68,
      "cefr_estimate": null,
      "items_administered": 14,
      "correct_count": 9
    },
    "grammar": {
      "score_percent": 52,
      "cefr_estimate": null,
      "items_administered": 11,
      "correct_count": 6
    }
  },

  "error_patterns": [
    {
      "topic_tag": "past_simple",
      "skill": "grammar",
      "items_attempted": 4,
      "correct_count": 1,
      "accuracy_rate": 0.25,
      "severity": "high"
    }
  ],

  "ai_recommendations": [
    "Ưu tiên luyện Past Simple và Past Continuous trước.",
    "Mở rộng vốn từ Academic Word List (AWL) cấp độ A2-B1."
  ],

  "test_metadata": {
    "items_administered": 25,
    "test_duration_seconds": 1247,
    "algorithm": "CAT-Rasch-1PL",
    "theta_init": -0.5,
    "quadrature_points": 41,
    "prior": "N(0,1)",
    "item_bank_version": "1.0.0",
    "stopping_reason": "max_items_reached"
  }
}
```

**[NOTE]** v3.0: JSON Profile v1 không còn trường định danh trường/tenant do hệ thống đơn trường (xem Mục XVI). Nếu EduZ cần phân biệt nhiều trường thì đó là phạm vi Khóa luận. Giá trị `cefr_confidence` (`"high"` | `"medium"` | `"low"`) được xác định theo `CAT_SE_THRESHOLD` (`0.45`) và `CAT_SE_MEDIUM_THRESHOLD` (`0.60`) tại Mục 4.6. Theo `Q-05` PA-A (chốt & merge 10/12/2026), `ExportForEduZUseCase` xuất khớp 100% schema trên: `cefr_level` map qua `formatCefrLabel()` (`PRE_A1` → `'Pre-A1'`, `C1_PLUS` → `'C1+'`, các mức khác giữ nguyên), `skill_profiles.<skill>.cefr_estimate` luôn là `null` (vì Rasch 1PL chỉ ước lượng một $\theta$ chung, `Q-D`), và `item_bank_version` đọc từ `EDUZ_ITEM_BANK_VERSION` (mặc định `'1.0.0'`).

---

## VIII. CHIẾN LƯỢC LƯU TRỮ SESSION — DUAL-WRITE (v2.1)

**[CAUTION]** **v2.1 FIX:** Session state chỉ lưu Redis (TTL 3600s) là **thiếu an toàn**. Nếu Redis restart hoặc TTL hết hạn do SV bị gián đoạn mạng dài, toàn bộ phiên thi mất. F-04 ("chống reload mất data") không thể thực hiện được.

### Kiến trúc Dual-Write đề xuất

```
SV Submit câu trả lời
        │
        ├── [Sync] Ghi vào PostgreSQL: bảng session_responses
        │         (ghi ngay, không đợi bài hoàn thành)
        │
        └── [Sync] Cập nhật Redis: θ mới, SE mới, items_used[]
                  (Cache tăng tốc cho câu tiếp theo)

Nếu Redis miss (hết TTL hoặc restart):
        │
        └── Reconstruct session từ PostgreSQL:
              1. Load toàn bộ responses của session_id từ DB
              2. Chạy lại EAP estimation từ đầu
              3── Tiếp tục bài thi từ câu đã làm (không mất)
```

### PostgreSQL Schema bổ sung

```
-- Bảng session chính
CREATE TABLE test_sessions (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    student_id      UUID NOT NULL REFERENCES users(id),   -- v3.0: UUID (khớp FK users và FK kỳ thi)
    exam_round_id   UUID NOT NULL,                        -- v3.0: phiên luôn thuộc một kỳ thi
    expires_at      TIMESTAMPTZ NOT NULL,                 -- v3.0: min(started_at + duration, closes_at), tính 1 lần
    status          VARCHAR(20) DEFAULT 'in_progress',
    theta_final     FLOAT,
    se_final        FLOAT,
    started_at      TIMESTAMPTZ DEFAULT NOW(),
    completed_at    TIMESTAMPTZ,
    stopping_reason VARCHAR(50)
);

-- Ghi từng response ngay khi submit — không đợi bài hoàn thành
CREATE TABLE session_responses (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    session_id      UUID REFERENCES test_sessions(id),
    item_id         UUID REFERENCES items(id),
    response        CHAR(1) NOT NULL,        -- 'A' | 'B' | 'C' | 'D'
    is_correct      BOOLEAN NOT NULL,
    theta_after     FLOAT NOT NULL,          -- θ sau khi cập nhật EAP
    se_after        FLOAT NOT NULL,
    response_time_ms INT,
    answered_at     TIMESTAMPTZ DEFAULT NOW()
);
```

**[NOTE]** v3.0: student_id đổi từ VARCHAR(50) sang UUID để khớp FK; giá trị status của phiên theo enum SessionStatus trong schema.prisma (chữ hoa: IN_PROGRESS, COMPLETED, ABANDONED...). Ràng buộc "mỗi SV chỉ một phiên IN_PROGRESS" giữ theo Quyết định #58. Các câu lệnh dưới đây là DDL mô tả; nguồn chân lý thực thi là schema.prisma + custom_migrations.sql. Kiểm tra duration ≤ (closes_at − opens_at) thực hiện ở tầng ứng dụng.

### PostgreSQL Schema bổ sung v3.0 — Người dùng & Kỳ thi

```
-- Bảng users: bổ sung cột (bảng users đã có từ v2.2)
ALTER TABLE users ADD COLUMN must_change_password BOOLEAN NOT NULL DEFAULT false;
ALTER TABLE users ADD COLUMN password_changed_at  TIMESTAMPTZ;
ALTER TABLE users ADD COLUMN is_active            BOOLEAN NOT NULL DEFAULT true;  -- khóa tài khoản (DC-23)
-- Hệ thống đơn trường (DC-19): không có bảng đơn vị/trường, không có cột khóa theo trường ở bất kỳ bảng nào.

-- Kỳ thi
CREATE TABLE exam_rounds (
    id               UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name             VARCHAR(200) NOT NULL,
    created_by       UUID NOT NULL REFERENCES users(id),   -- Admin tạo kỳ
    opens_at         TIMESTAMPTZ NOT NULL,
    closes_at        TIMESTAMPTZ NOT NULL,
    duration_minutes INT NOT NULL DEFAULT 45,                -- phút làm bài của kỳ (DC-20, DC-25)
    status           VARCHAR(20) NOT NULL DEFAULT 'DRAFT', -- DRAFT | SCHEDULED | OPEN | CLOSED
    created_at       TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at       TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT ck_exam_round_window   CHECK (closes_at > opens_at),
    CONSTRAINT ck_exam_round_duration CHECK (duration_minutes BETWEEN 5 AND 180)
);

-- Danh sách sinh viên thi của kỳ
CREATE TABLE exam_round_participants (
    round_id   UUID NOT NULL REFERENCES exam_rounds(id) ON DELETE CASCADE,
    student_id UUID NOT NULL REFERENCES users(id) ON DELETE RESTRICT,
    note       VARCHAR(255),
    added_at   TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    PRIMARY KEY (round_id, student_id)
);

-- Nhật ký Lưu danh sách thi (idempotency & audit khi import theo lưới, chốt 28/11/2026)
CREATE TABLE roster_import_events (
    operation_id UUID PRIMARY KEY,
    round_id     UUID NOT NULL REFERENCES exam_rounds(id) ON DELETE RESTRICT,
    admin_id     UUID NOT NULL REFERENCES users(id) ON DELETE RESTRICT,
    added_count  INT NOT NULL,
    created_at   TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX idx_roster_import_events_round_created ON roster_import_events (round_id, created_at);

-- Ràng buộc DB: SV chỉ có phiên trong kỳ mà mình thuộc danh sách
ALTER TABLE test_sessions
  ADD CONSTRAINT fk_session_participant
  FOREIGN KEY (exam_round_id, student_id) REFERENCES exam_round_participants (round_id, student_id);

-- 1 phiên/kỳ/SV, trừ phiên ABANDONED (DC-08)
CREATE UNIQUE INDEX uq_session_round_student
  ON test_sessions (exam_round_id, student_id) WHERE status <> 'ABANDONED';
```

**[NOTE]** Quan hệ ExamRound ◆ TestSession là Composition (họp GVHD 03/11/2026): phiên chỉ phục vụ đúng một kỳ thi. Ở DB, quan hệ này dùng ON DELETE RESTRICT (hoặc xóa mềm): kỳ thi đã có sinh viên làm bài thì không xóa được, để bảo vệ lịch sử thi (schema.prisma: TestSession → ExamRound `onDelete: Restrict`).

**[NOTE] Tạo tài khoản (DC-24): MSSV lưu ở student_profiles.student_code (UNIQUE) và Mã GV lưu ở teacher_profiles.teacher_code (UNIQUE, VARCHAR(50)); cả hai bảng đã có trong schema.prisma nên tạo tài khoản SV/GV không cần thêm bảng hay cột. ADMIN không bắt buộc có teacher_profiles. duration_minutes là NOT NULL DEFAULT 45 nên không còn trường hợp NULL hay giá trị thay thế khi đọc.**

### Redis Key Schema (L1 Cache — không phải Source of Truth)

```
cat:session:{session_id}  →  {
  theta: float,
  se: float,
  items_administered: string[],
  status: 'in_progress' | 'completed',
  last_updated: timestamp
}
TTL: 7200 giây (2 giờ — tăng lên để dễ tiếp tục bài nếu gián đoạn mạng)
```

### Redis Key bổ sung v3.0 (lưới tạm import, OTP)

```
import:accounts:{adminId}:{kind} →  lưới tạm import tài khoản, kind = STUDENT | TEACHER (TTL ~30 phút, làm mới mỗi lần thêm file; tên khóa: đề xuất)
import:roster:{adminId}:{roundId} →  lưới tạm import danh sách thi của một kỳ (tên khóa: đề xuất)
pwreset:otp:{email}              →  { otpHash, attempts }  TTL 10 phút (tên khóa: đề xuất)
import:items:{adminId}          →  lưới tạm import đề (TTL ~30 phút; chỉ khi bấm Lưu mới tạo item_batches + items; tên khóa: đề xuất)
bull:{mail|item-generation|item-check}  →  [KL] hàng đợi BullMQ (chỉ áp dụng giai đoạn Khóa luận; Tiểu luận dùng `InProcessMailQueue` cho SMTP retry, bảng PostgreSQL `item_batch_jobs` có lease cho sinh/kiểm lô, `review_notice_outbox` cho thông báo đổi B và polling 08:00 GMT+7 — chốt `DG-05` 09/12/2026)
```

Lưới tạm và OTP chỉ nằm trong Redis, không có bảng PostgreSQL tương ứng (không thêm bảng import_batches hay bảng token). Hết TTL ⇒ lỗi IMPORT_GRID_EXPIRED (410) hoặc INVALID_RESET_OTP (400). Vòng 3: lưới tạm import đề cũng chỉ nằm trong Redis; bảng item_batches (Mục 6.2b) là bảng của lô câu hỏi và chỉ được tạo khi bấm Lưu, không phải nơi lưu lưới. Hết TTL lưới import đề ⇒ IMPORT_GRID_EXPIRED (410). Sinh/kiểm lô AI dùng hàng đợi PostgreSQL `item_batch_jobs` (có lease), thông báo đổi B dùng `review_notice_outbox`, gửi email mật khẩu tạm dùng `InProcessMailQueue` (SMTP retry), và nhắc hạn duyệt quét định kỳ mỗi phút tới mốc 08:00 giờ Việt Nam ngày trước hạn; không dùng BullMQ trong phạm vi Tiểu luận (`DG-05`).

---

## IX. ĐẶC TẢ CHỨC NĂNG

### Tiểu Luận — Scope Đã Xác Định

| **ID** | **Tính năng** | **Mô tả** | **Ưu tiên** |
| --- | --- | --- | --- |
| F-01 | Auth & Identity | JWT auth, đăng nhập email + mật khẩu (argon2); bắt buộc đổi mật khẩu lần đầu (mustChangePassword); phân quyền theo role (STUDENT/TEACHER/ADMIN) | P0 |
| F-02 | Item Bank — quản lý câu hỏi và vòng đời | Câu hỏi vào ngân hàng chỉ qua lô (F-23, F-24) và đi một chiều DRAFT → FIRST_APPROVED → SECOND_APPROVED → FINAL_APPROVED (REJECTED: người loại; AI_REJECTED: máy loại). Không có form thêm từng câu; GV không import; GV vai A được sửa nội dung/đáp án/giải thích câu được giao; Admin không sửa nội dung câu; câu FINAL_APPROVED cấm sửa (#64); chỉ FINAL_APPROVED được CAT chọn. Thay mô tả "Admin tự tạo, tự duyệt" của v3.0 vòng 1-2 (DC-29, DC-39) | P0 |
| F-03 | CAT Engine | Rasch 1PL, EAP (lưới đều 41 điểm), b-matching selection | P0 |
| F-04 | Test Session — Dual-Write | Redis cache + PostgreSQL source of truth, chống mất data | P0 |
| F-05 | AI Tutor Explainer | Gemini giải thích đúng/sai sau bài thi; giải thích được AI sinh cùng lúc sinh câu hỏi (cùng lời gọi G2), lưu bảng `explanations` gắn Item và dùng chung mọi SV (DC-31; #60, #63), không sinh lazy theo lần xem; SV chỉ xem lời giải qua `GET /api/v1/sessions/:id/review` sau khi hoàn thành phiên (`Q-01` PA-B đã xóa endpoint riêng `/explanations/items/:itemId`) | P0 |
| F-06 | Language Profile v1 | JSON output: `ability_estimate`, `skill_profiles` (`cefr_estimate: null`), `error_patterns`, `test_metadata` | P0 |
| F-07 | Profile API Endpoint | `GET /api/v1/placement-profiles/:studentCode` (`'me'` chỉ cho `STUDENT`) & `GET /api/v1/placement-profiles/:studentCode/eduz-export` (M2M `X-Eduz-API-Key`) | P0 |
| F-08 | Student Result Dashboard | Radar chart, CEFR level (`PRE_A1` → `Pre-A1`), bảng lịch sử thi, review câu hỏi | P1 |
| F-09 | Teacher Report | Phân phối CEFR & error pattern theo kỳ thi/toàn trường (`distinct: ['studentId']` lấy hồ sơ mới nhất mỗi SV), export CSV (GV thường và Admin xem) | P1 |
| F-10 | AI Question Tagging | AI gán topic_tag tự động | P2 |
| F-18 | Tạo tài khoản SV và GV (từng người hoặc import) | Admin tạo từng người bằng form (SV: MSSV, họ tên, email; GV: Mã GV, họ tên, email) hoặc tải một/nhiều file .xlsx (chọn loại SV/GV) vào lưới tạm rồi bấm Lưu; cả hai cách sinh mật khẩu tạm, mustChangePassword = true, gửi email sau khi lưu (UCADM08, UCADM09; DC-24) | P0 (đề xuất) |
| F-19 | Quản lý kỳ thi | Admin tạo/sửa/công bố/đóng kỳ; durationMinutes; trạng thái DRAFT/SCHEDULED/OPEN/CLOSED; theo dõi dự thi; thêm lẻ một hoặc nhiều thí sinh theo MSSV ngăn cách bởi dấu `,` (`DEF-028`, cập nhật 16/12) và gỡ thí sinh chưa thi (UCADM15, UCADM17) | P0 (đề xuất) |
| F-20 | Import danh sách sinh viên thi | Admin tải file .xlsx MSSV vào lưới tạm của kỳ; bấm Lưu mới ghi (UCADM16) | P0 (đề xuất) |
| F-21 | Đổi / Quên mật khẩu | POST change-password; mustChangePassword; quên mật khẩu bằng OTP 6 số qua email (UCSV08, UCSV09) | P0 (đề xuất) |
| F-22 | Quản lý tài khoản SV & GV | Admin tạo từng tài khoản SV/GV, xem/sửa/khóa/mở khóa, gửi lại mật khẩu tạm; nâng/thu hồi quyền Admin (UCADM09) | P1 (đề xuất) |
| F-23 | Tạo lô câu hỏi bằng AI | Admin nhập skill, CEFR, topic (tùy chọn), N; chạy nền qua hàng đợi PostgreSQL `item_batch_jobs` có lease (BullMQ [KL]): lấy câu mẫu few-shot, sinh đúng N câu kèm giải thích trong cùng lời gọi, AI check C1 (sinh dư và bù thiếu là `[KL]`, `Q-06` B4); qua LLM Gateway, có trần chi phí mỗi lô (UCADM11; DC-27, DC-31, DC-45) | P0 (đề xuất) |
| F-24 | Import đề từ file (lưới tạm) | Chỉ Admin; tải một hoặc nhiều file .xlsx vào lưới tạm, dòng lỗi/trùng bị loại kèm popup, bấm Lưu mới tạo lô source IMPORTED; AI check C2; file bắt buộc có lời giải, dòng thiếu bị loại với mã `EXPLANATION_REQUIRED` (AI sinh bù lời giải là `[KL]`, `Q-06` B5) (UCADM12; DC-22, DC-28, DC-32) | P0 (đề xuất) |
| F-25 | Giao việc, hạn và nhắc | Admin giao từng câu cho GV A (`reviewerId`) và chọn **một GV B chung ở `ItemBatch.confirmerId`**; A khác B; mỗi vòng có hạn riêng tính từ thời điểm giao; nhắc lúc 08:00 ngày trước hạn; đổi hạn ghi audit cấp batch `UPDATE_DUE_DATE`; câu bị loại không giao lại | P0 |
| F-26 | GV vai A: duyệt câu được giao | Hộp việc chỉ chứa câu giao cho mình; chỉ sửa khi câu còn `DRAFT`; Duyệt (`FIRST_APPROVED`) hoặc Từ chối (`REJECTED`, comment bắt buộc); B thấy ngay câu được A duyệt; không còn bước Gửi gói | P0 |
| F-27 | GV vai B: confirm câu được giao | Chỉ đọc; Xác nhận (`SECOND_APPROVED`) hoặc Loại bỏ (`REJECTED`, comment bắt buộc) từng câu, hoặc `CONFIRM_ALL` trong batch đang mở cho các câu `FIRST_APPROVED` của B; ghi một audit cấp batch cho bulk; không sửa, không trả về A | P0 |
| F-28 | Kiểm tra cuối (C3) và Import vào ngân hàng | Khi lô READY_TO_FINALIZE, Admin bấm Kiểm tra (C3 chạy theo delta), xử lý lỗi cứng/mềm, rồi Import ⇒ FINAL_APPROVED; Import bị khóa khi chưa có báo cáo C3 còn hiệu lực (UCADM14; DC-44, DC-45) | P0 (đề xuất) |
| F-29 | Tổng quan hệ thống (Admin) | Trang trang chủ Admin (S36): 4 số (SV đã thi, câu vào ngân hàng, lô cần xử lý, kỳ đang mở), phân phối CEFR, thống kê 6 trạng thái câu, bảng kỳ thi đang mở; lọc theo kỳ thi (BR-13); API `GET /reports/overview` (UCADM05) | P1 (đề xuất, số F-ID chờ xác nhận) |

**[NOTE]** F-18 đến F-22 là chức năng bổ sung của v3.0 (F-18 mở rộng ở vòng 2: tạo tài khoản cho cả SV và GV, tạo từng người gộp vào UCADM09 — đề xuất, ít UC mới nhất), đánh số tiếp sau F-17 vì F-11 đến F-17 đã thuộc phạm vi Khóa luận; mức ưu tiên ghi "đề xuất" chờ nhóm xác nhận. F-01 và F-02 được sửa theo DC-02, DC-18, DC-19. F-23 đến F-28 là chức năng bổ sung của vòng 3 (14/10/2026), kéo phần ai-question-generator (F-11) từ Khóa luận vào Tiểu luận; tên, mức ưu tiên và mã UC đều là đề xuất. Phạm vi tăng phải được ghi vào COMMITMENT_BASELINE.md trước khi ký (R15, Q-11). F-02 và F-05 được sửa theo DC-29, DC-31, DC-39.

### Khóa Luận — Scope Mở Rộng

| **ID** | **Tính năng** | **Mô tả** |
| --- | --- | --- |
| F-11 | AI Question Generator | Đã kéo vào Tiểu luận ở v3.0 vòng 3: xem F-23 đến F-28. Luồng mới là Admin tạo lô bằng AI hoặc import, AI check, duyệt hai vòng GV A và B, Admin import (không còn "GV nhập yêu cầu"). Dòng này giữ lại để truy vết |
| F-12 | IRT Calibration Pipeline | py-irt tinh chỉnh lại b_i từ dữ liệu sử dụng thực tế (session_responses) sau khi hệ thống đã hoạt động; item fit check — không phải bước Cold-Start (xem Mục 6.1/6.4) |
| F-13 | Language Profile v2 | radar, learning_path_suggestion, Writing score |
| F-14 | EduZ Webhook Integration | BullMQ async push Profile sang EduZ |
| F-15 | AI Writing Assessor | Chấm bài viết ngắn (~150 từ), rubric 4 tiêu chí |
| F-16 | Anti-Cheating (In-session) | Tab-switch detection, randomize thứ tự options |
| F-17 | Item Exposure Control | Max-use cap per item per session batch |

---

## IXb. NGHIỆP VỤ IMPORT, KỲ THI & CÂU HỎI (bổ sung v3.0)

**[NOTE]** Mục này đặc tả nghiệp vụ mới của v3.0. Đánh số "IXb" để giữ nguyên số các mục X đến XVII của v2.6 (các tham chiếu chéo không bị lệch); có thể đánh số lại khi xuất bản chính thức. Tên endpoint, module, class và khóa Redis là đề xuất theo kế hoạch Tuần 5; các điểm chưa chốt ghi "chờ chốt" ở Mục 9b.8. Từ vòng 3, mục này còn chứa nghiệp vụ sinh và duyệt câu hỏi (9b.9 đến 9b.18).

### 9b.1. Phạm vi và nguyên tắc

**[NOTE]** Các quy tắc duyệt câu từ 9b.9 trở đi đã được cập nhật theo quyết định Q1–Q8. Endpoint và module item-generation còn phụ thuộc đồng bộ API/OpenAPI; mô tả thiết kế không khẳng định đã triển khai hoàn chỉnh.

- Hệ thống đơn trường (DC-19). Tài khoản SV và GV chỉ do Admin tạo (từng người trên giao diện hoặc import file), không tự đăng ký (BR-01, DC-24). Đăng nhập chỉ bằng email + mật khẩu (DC-02).

- Sinh viên phải thuộc danh sách của một kỳ thi đang mở mới bắt đầu được phiên thi (DC-07, BR-10); mỗi SV một phiên cho mỗi kỳ, trừ phiên ABANDONED (DC-08).

- Import tài khoản và import danh sách thi đều theo cơ chế "lưới tạm": cộng dồn nhiều file, dòng lỗi bị loại kèm popup, bấm Lưu mới ghi cơ sở dữ liệu (DC-22).

- Mật khẩu tạm sinh khi Lưu và gửi qua email bằng MailPort + SMTP qua `InProcessMailQueue` có retry trong tiến trình (DC-03; BullMQ chuyển sang phạm vi Khóa luận `[KL]` theo `DG-05`). Quên mật khẩu bằng OTP 6 số (DC-21). Khóa tài khoản bằng users.is_active (DC-23).

- Ngoài phạm vi Tiểu luận: đa trường, đăng nhập qua hệ thống ngoài của EduZ (Khóa luận).

- Nghiệp vụ câu hỏi (vòng 3, 14/10/2026): xem 9b.9 đến 9b.18. Mọi tên bảng, endpoint, mã UC, màn hình (đánh số từ S26) và ngưỡng của phần này là đề xuất; Q-7 đến Q-10 còn chờ chốt.

### 9b.2. Vai trò và ma trận quyền

| **Chức năng (Use Case)** | **TEACHER (không được giao)** | **GV vai A** | **GV vai B** | **ADMIN** |
| --- | --- | --- | --- | --- |
| Tạo lô câu hỏi bằng AI; import đề từ file (UCADM11, UCADM12) | ❌ | ❌ | ❌ | ✅ |
| Giao việc, giao lại, chỉnh hạn, theo dõi lô (UCADM13) | ❌ | ❌ | ❌ | ✅ |
| Kiểm tra (C3), quyết lỗi mềm, Import cuối (UCADM14) | ❌ | ❌ | ❌ | ✅ |
| Xem "AI đã loại" và thống kê loại theo tầng/GV/lô | ❌ | ❌ | ❌ | ✅ |
| Sửa nội dung/đáp án/giải thích; Duyệt/Từ chối (UCGV14) | ❌ | ✅ câu giao cho mình | ❌ | ❌ (Admin không sửa nội dung) |
| Xác nhận / Loại bỏ từng câu; xác nhận tất cả câu còn lại (UCGV15) | ❌ | ❌ | ✅ câu giao cho mình | ❌ |
| Tạo kỳ thi, import danh sách thi, theo dõi dự thi (UCADM15–17) | ❌ | ❌ | ❌ | ✅ |
| Báo cáo thống kê (UCGV07/08), tra cứu hồ sơ SV (UCGV09) | ✅ | ✅ | ✅ | ✅ |
| Import tài khoản SV/GV (UCADM08) | ❌ | ❌ | ❌ | ✅ |
| Tạo từng tài khoản SV/GV; quản lý tài khoản SV và GV; nâng/thu hồi Admin (UCADM09) | ❌ | ❌ | ❌ | ✅ |
| Tổng quan hệ thống, cấu hình (UCADM05) | ❌ | ❌ | ❌ | ✅ |
| Đổi / quên mật khẩu (UCSV08/09) | ✅ | ✅ | ✅ | ✅ |

STUDENT chỉ truy cập dữ liệu của chính mình và là role duy nhất bắt đầu, tiếp tục hoặc thao tác phiên thi. Admin được xem báo cáo/hồ sơ theo quyền nghiệp vụ, không bypass quyền sở hữu phiên để làm bài. Với câu hỏi, Admin tạo lô, giao việc, kiểm tra và import, không sửa hay duyệt nội dung. GV A được phân công theo câu; một GV B chung toàn lô và không thuộc nhóm A. Tài khoản Admin đầu tiên tạo bằng seed; không thu hồi Admin cuối cùng (BR-18). Không đủ quyền ⇒ HTTP 403 (BR-16). UCADM11–14 mô tả tạo/import lô, giao việc và kiểm tra cuối; UCGV14–15 mô tả duyệt và xác nhận câu.

### 9b.3. Luồng nghiệp vụ chính

**L0 — Nâng/thu hồi Admin (UCADM09):** Admin mở quản lý tài khoản GV, chọn GV, bấm Nâng lên Admin hoặc Thu hồi ⇒ PATCH /api/v1/users/:id/role ⇒ BE đổi role TEACHER ↔ ADMIN và ghi nhật ký kiểm toán.

**L1 — Admin import tài khoản SV/GV (UCADM08, DC-24):** Admin chọn loại tài khoản (SV hoặc GV) và tải file .xlsx ⇒ POST /users/import/upload?kind=STUDENT|TEACHER ⇒ BE kiểm định dạng/giới hạn, đọc từng dòng, kiểm BR-03 ⇒ gộp vào lưới tạm trong Redis (khóa theo adminId + kind) ⇒ trả {grid[], rejected[{row, code, reason}], added, ignoredDuplicates} ⇒ FE hiện lưới và popup các dòng bị loại (trùng DB ⇒ "tài khoản đã tồn tại") ⇒ Admin tải thêm file hoặc xóa dòng ⇒ bấm Lưu ⇒ POST /users/import/save ⇒ BE trả ngay 202 {total} và chạy nền (băm 1000 tài khoản mất ~50 giây, vượt thời gian chờ của một request): kiểm trùng lại, sinh mật khẩu tạm, băm argon2 song song, tạo tài khoản trong MỘT transaction (tất cả hoặc không có gì; role = STUDENT hoặc TEACHER theo kind), xóa lưới, rồi xếp hàng email vào hàng đợi gửi thư (cổng `IMailQueue` / `InProcessMailQueue`, chạy trong tiến trình; BullMQ [KL] — `DG-05`). FE theo dõi bằng GET /users/import/save-status ⇒ {status, total, processed, created, queued}. Trùng phát sinh lúc Lưu ⇒ job FAILED (CONFLICT, kèm dòng trùng), không tạo tài khoản nào và giữ lưới. Hết TTL ⇒ 410 IMPORT_GRID_EXPIRED.

**L1b — Admin tạo từng tài khoản (gộp vào UCADM09, đề xuất):** Admin mở form tạo tài khoản, chọn SV hoặc GV, nhập SV: MSSV, họ tên, email; GV: Mã GV (teacherCode), họ tên, email ⇒ POST /students hoặc POST /teachers ⇒ BE kiểm trùng email/MSSV/teacherCode (trùng ⇒ 409, báo lỗi) ⇒ tạo tài khoản role STUDENT/TEACHER, sinh mật khẩu tạm 12 ký tự, băm argon2, mustChangePassword = true ⇒ đẩy job email vào `InProcessMailQueue` (BullMQ [KL]) sau khi lưu ⇒ trả tài khoản vừa tạo (không kèm mật khẩu).

**L2 — Đăng nhập lần đầu:** SV nhập email + mật khẩu tạm ⇒ POST /auth/login trả token kèm mustChangePassword = true ⇒ FE chuyển đến màn đổi mật khẩu ⇒ guard chặn mọi route khác (403 PASSWORD_CHANGE_REQUIRED) ⇒ POST /auth/change-password ⇒ cờ về false. Đăng nhập sai mật khẩu luôn trả 401 (INVALID_CREDENTIALS), kể cả khi email không tồn tại; chỉ khi mật khẩu đúng mà tài khoản bị khóa mới trả 403 (ACCOUNT_LOCKED), để người nhập bừa không dò được tài khoản nào đang bị khóa.

**L3 — Admin tạo kỳ và danh sách thi (UCADM15, UCADM16):** Admin tạo kỳ (DRAFT) ⇒ import danh sách thi bằng cùng cơ chế lưới tạm (MSSV lạ hoặc đã có trong kỳ bị loại kèm popup; bấm Lưu mới ghi) ⇒ Công bố (SCHEDULED) ⇒ tới opensAt trạng thái hiệu lực là OPEN (lazy) ⇒ tới closesAt là CLOSED.

**L4 — SV vào thi (UCSV02/03):** Trang chủ liệt kê kỳ của SV (GET /exam-rounds/mine) ⇒ chọn kỳ đang mở ⇒ POST /sessions {examRoundId} ⇒ BE kiểm BR-10 và tính expires_at ⇒ phiên bắt đầu. Sai điều kiện ⇒ 403 NOT_IN_ROUND / 409 ROUND_NOT_OPEN / 409 ROUND_ALREADY_COMPLETED / 409 SESSION_IN_PROGRESS (kèm sessionId, theo #58).

- Sinh viên (`STUDENT`) chỉ được sử dụng session của chính mình thuộc kỳ được đăng ký; ADMIN hay sinh viên khác không thể bắt đầu, tiếp tục hoặc thao tác thay chủ sở hữu. Giao diện đích dùng `/student/exams/[roundId]/take`, `/student/results/[sessionId]` và `/student/results/[sessionId]/review` (chuyển hướng tạm URL cũ theo kế hoạch FE), lấy current session qua `GET /api/v1/exam-rounds/:roundId/session/current`. **Ẩn `sessionId` trên URL làm bài không thay thế kiểm tra authorization chủ sở hữu ở server.** Backend có endpoint start chỉ STUDENT; frontend hiện còn route tương thích và luồng runner dùng sessionId, nên route đích chưa được hiện thực đồng bộ hoàn toàn.

**L5 — Quên mật khẩu (UCSV09):** SV nhập email ⇒ POST /auth/forgot-password ⇒ luôn trả 202 ⇒ nếu email tồn tại, sinh OTP 6 số (băm, lưu Redis TTL 10 phút) và đẩy email ⇒ SV nhập email + OTP + mật khẩu mới ⇒ POST /auth/reset-password ⇒ mustChangePassword = false, hủy mã; sai quá 5 lần ⇒ hủy mã. Không tự đăng nhập sau khi đặt lại.

### 9b.4. Cơ chế lưới tạm (import grid)

- Mỗi lần tải file, BE phân tích và gộp vào lưới tạm của người thao tác (Redis; khóa theo người dùng + loại import [+ loại tài khoản kind = STUDENT | TEACHER với import tài khoản] [+ kỳ thi]; TTL khoảng 30 phút, làm mới mỗi lần thêm). Chưa ghi PostgreSQL.

- Dòng lỗi bị loại khỏi lưới và hiện popup liệt kê số dòng cùng lý do. Dòng đã có trong lưới thì bỏ qua (chỉ thêm dòng chưa có).

- Admin có thể xóa từng dòng hoặc xóa cả lưới. Chỉ khi bấm Lưu mới ghi cơ sở dữ liệu (một transaction); Lưu khi lưới rỗng bị từ chối (IMPORT_GRID_EMPTY).

- Không còn bước preview/confirm, không còn cơ chế all-or-nothing hay trạng thái SKIPPED của các bản nháp trước.

| **Loại import** | **Điều kiện loại dòng khỏi lưới** | **Thông báo popup** |
| --- | --- | --- |
| Tài khoản SV/GV | Thiếu MSSV (file SV) hoặc Mã GV (file GV), Họ tên, Email; email sai định dạng; trùng ngay trong file | Số dòng + lý do cụ thể |
| Tài khoản SV/GV | Email, MSSV hoặc Mã GV đã tồn tại trong cơ sở dữ liệu | "Tài khoản đã tồn tại" |
| Danh sách thi | MSSV không tồn tại trong hệ thống (hoặc không phải STUDENT) | Số dòng + "MSSV không tồn tại" |
| Danh sách thi | MSSV đã có trong kỳ | "Đã có trong kỳ" |
| Cả hai | Dòng đã có sẵn trong lưới | Bỏ qua (không tính lỗi) |

Giới hạn file (mặc định đề xuất MD-08): chỉ .xlsx, tối đa 2 MB, tối đa 1000 dòng dữ liệu, dòng đầu là tiêu đề, chỉ đọc giá trị (bỏ công thức/macro). Cột import tài khoản: file SV: A = MSSV, B = Họ tên, C = Email; file GV: A = Mã GV (teacherCode), B = Họ tên, C = Email. Cột import danh sách thi: A = MSSV, B = Ghi chú (tùy chọn, tối đa 255 ký tự). Chuẩn hóa: cắt khoảng trắng, email về chữ thường. File mẫu chỉ chứa dữ liệu giả.

Mật khẩu tạm (MD-10, áp dụng cho SV lẫn GV, cả tạo từng người và import): 12 ký tự ngẫu nhiên từ crypto.randomInt, băm argon2, sinh lúc bấm Lưu, mustChangePassword = true; không được ghi vào log, tài liệu hay ví dụ thật.

### 9b.5. Máy trạng thái kỳ thi (ExamRoundStatus)

| **Từ** | **Sang** | **Điều kiện** |
| --- | --- | --- |
| DRAFT | SCHEDULED | Admin công bố; cần ít nhất 1 SV trong danh sách và `opensAt > now`. |
| DRAFT | OPEN | Admin công bố; cần ít nhất 1 SV trong danh sách và `opensAt <= now < closesAt` (mở ngay lập tức, cập nhật 16/12). |
| SCHEDULED | OPEN | Tới opensAt (chuyển kiểu lazy) |
| OPEN | CLOSED | Tới closesAt, hoặc Admin đóng thủ công |
| DRAFT | CLOSED | Hủy kỳ |

Không quay lui trạng thái. Hàm effectiveStatus(round, now) là nguồn duy nhất cho mọi quyết định (BR-10); cột status chỉ được ghi lại khi có truy cập (lazy, không dùng scheduler) — DC-10. closes_at là hạn cứng: phiên bị đóng tại closes_at theo luật K5 (Mục 4.5).

### 9b.6. Quy tắc nghiệp vụ (Business Rules)

| **Mã** | **Quy tắc** |
| --- | --- |
| BR-01 | Tài khoản sinh viên và giảng viên chỉ do Admin tạo (từng người trên giao diện hoặc import file); không tự đăng ký. |
| BR-02 | Email duy nhất toàn hệ thống (không phân biệt hoa thường); MSSV (student_code) và Mã GV (teacher_code) duy nhất toàn hệ thống. |
| BR-03 | Dòng import tài khoản hợp lệ khi MSSV (file SV) hoặc Mã GV (file GV), Họ tên, Email không rỗng; email đúng định dạng; không trùng trong lưới hiện có; không trùng trong cơ sở dữ liệu. Dòng không hợp lệ bị loại khỏi lưới và báo qua popup. |
| BR-04 | Lưu theo lưới: nút Lưu ghi mọi dòng đang có trong lưới trong một transaction; dòng lỗi/đã tồn tại không vào lưới nên không chặn Lưu; Lưu khi lưới rỗng bị từ chối. |
| BR-05 | Tài khoản mới: role = STUDENT (file/form SV) hoặc TEACHER (file/form GV), authProvider = LOCAL, mustChangePassword = true. Email chỉ gửi sau khi bấm Lưu (import) hoặc sau khi tạo thành công (tạo từng người); gửi thất bại sau retry ⇒ ghi log ERROR ứng dụng/Better Stack (cấm ghi mật khẩu/OTP), không rollback tài khoản; hệ thống **không lưu** trạng thái gửi thư trên tài khoản (Quyết định #120, chốt lại 14/11/2026 & 28/11/2026), Admin xử lý bằng "Gửi lại mật khẩu tạm" từng tài khoản trên S24. |
| BR-06 | Đổi mật khẩu: mật khẩu mới khác mật khẩu hiện tại; mật khẩu mới tối thiểu 8 ký tự, gồm chữ thường, chữ hoa, chữ số và ký tự đặc biệt (chốt 09/11/2026, Quyết định #134 D4; áp dụng cả khi đặt lại mật khẩu); sau thành công mustChangePassword = false và cấp lại token. |
| BR-07 | Chỉ Admin tạo/sửa/công bố/đóng kỳ và import danh sách thi; GV thường chỉ xem kết quả (và xử lý các câu hỏi được giao, BR-21 đến BR-30). |
| BR-08 | `opensAt < closesAt`; DRAFT sửa tự do. Công bố kỳ DRAFT yêu cầu `now < closesAt` (cập nhật 16/12): nếu `opensAt > now` thì chuyển `SCHEDULED`, nếu `opensAt <= now` thì chuyển thẳng sang `OPEN`. Sau công bố chỉ sửa giờ: khi hiệu lực SCHEDULED và chưa mở, được sửa giờ mở/đóng, giờ mở mới phải ở tương lai và khoảng mở–đóng đủ durationMinutes; khi OPEN, giữ opensAt và chỉ kéo dài closesAt; CLOSED không sửa. expiresAt của phiên đã bắt đầu giữ nguyên. |
| BR-09 | Danh sách thi của một kỳ chỉ gồm tài khoản role = STUDENT đã tồn tại. |
| BR-10 | Bắt đầu phiên chỉ hợp lệ khi: SV thuộc danh sách của kỳ được chọn; kỳ ở trạng thái hiệu lực OPEN tại thời điểm hiện tại; SV chưa có phiên IN_PROGRESS (409 theo #58); SV chưa có phiên COMPLETED trong kỳ đó. |
| BR-11 | expires_at tính một lần lúc bắt đầu phiên theo DC-20. Quá expires_at ⇒ luật K5/#77 (≥ 8 câu ⇒ COMPLETED + TIMEOUT, sinh LanguageProfile; ít hơn 8 câu ⇒ ABANDONED, không tạo LanguageProfile). Hợp đồng phản hồi `SubmitResponse` / `FinishedSession` trả kèm `sessionStatus?: 'IN_PROGRESS' \| 'COMPLETED' \| 'ABANDONED'` (`Q-03` PA-A). |
| BR-12 | Admin đóng thủ công kỳ khi còn phiên đang chạy: phiên đang chạy tiếp tục tới expires_at đã cấp, chỉ chặn phiên mới (người dùng chốt 27/11/2026). |
| BR-13 | Báo cáo thống kê (UCGV07/08, UCADM05) lọc được theo kỳ; mặc định hiển thị toàn hệ thống. |
| BR-14 | Quên mật khẩu: phản hồi luôn như nhau dù email có tồn tại hay không; rate limit (quên mật khẩu theo email, đặt lại mật khẩu theo IP); vẫn phản hồi 202 khi Redis hoặc SMTP lỗi; OTP dùng một lần, hiệu lực 10 phút, tối đa 5 lần nhập sai (DC-21). |
| BR-15 | Mọi import ghi nhật ký kiểm toán tối thiểu: ai, khi nào, số dòng, kết quả (không ghi mật khẩu). |
| BR-16 | Phân quyền theo role và theo phân công: TEACHER xem báo cáo thống kê và hồ sơ SV, và chỉ xử lý câu được giao cho mình (vai A hoặc B); ADMIN làm mọi chức năng quản trị (không sửa nội dung câu) và chức năng xem của Teacher; STUDENT chỉ dữ liệu của mình. Không đủ quyền ⇒ 403 (NOT_ASSIGNED với việc không được giao). |
| BR-17 | Admin quản lý tài khoản giảng viên: tạo, sửa, khóa/mở khóa; nâng TEACHER → ADMIN và thu hồi ADMIN → TEACHER. Danh sách giảng viên (`GET /teachers`) gồm cả tài khoản Admin và trả thêm `role` để giao diện hiện huy hiệu Admin và cho thu hồi quyền. Admin không tự thu hồi quyền của chính mình và không tự khóa chính mình; không khóa được tài khoản Admin khác (thu hồi quyền trước rồi mới khóa); chỉ đổi role giữa TEACHER và ADMIN, không áp dụng cho sinh viên (chốt 14/11/2026). |
| BR-18 | Nâng/thu hồi Admin: không thu hồi nếu đó là Admin cuối cùng (đã chốt 28/11); token cũ của người bị đổi quyền mất hiệu lực quyền cũ ngay vì `JwtStrategy` tra tài khoản (role, isActive) từ CSDL ở mỗi request. Giữ quyết định #136 hoãn bảng `audit_logs` DB sang Khóa luận; thao tác quản trị ghi log có cấu trúc Pino (cấm ghi mật khẩu/OTP). |
| BR-19 | Quản lý tài khoản (SV và GV): khóa tài khoản ⇒ không đăng nhập được và mọi request đang có token bị trả 401; phiên IN_PROGRESS không xử lý riêng, quá `expires_at` thì áp dụng K5, mở khóa khi phiên còn hạn thì làm tiếp được; Admin không tự khóa chính mình và không khóa tài khoản Admin; "Gửi lại mật khẩu tạm" áp dụng cho SV và GV kể cả khi đã đổi mật khẩu (mật khẩu mới thay thế, token cũ mất hiệu lực), không áp dụng cho Admin; không xóa cứng tài khoản đã có phiên/hồ sơ (chỉ khóa). Gửi lại mật khẩu tạm ⇒ sinh mật khẩu mới, mustChangePassword = true. |
| BR-20 | Tạo từng tài khoản (UCADM09, đề xuất): SV nhập MSSV, họ tên, email; GV nhập Mã GV, họ tên, email; trùng email/MSSV/Mã GV ⇒ từ chối và báo lỗi (HTTP 409; mã lỗi cụ thể chờ chốt). Sinh mật khẩu tạm 12 ký tự, argon2, mustChangePassword = true, gửi email qua MailPort/`InProcessMailQueue` (BullMQ [KL]) sau khi lưu — giống import. Import không cập nhật tài khoản có sẵn. |
| BR-21 | Câu hỏi chỉ vào ngân hàng qua lô (AI sinh hoặc Admin import file). Không có form thêm từng câu; GV không import; Admin không sửa nội dung câu (DC-28, DC-29, DC-32). |
| BR-22 | Admin giao câu DRAFT của lô READY_TO_ASSIGN cho A và một B chung tại ItemBatch.confirmerId; B khác mọi A trong lô. Giao lại A chỉ đổi A của câu DRAFT, có reason; thay B là thao tác riêng có reason và audit cấp lô. |
| BR-23 | Preview phía backend sắp DRAFT theo (skill, cefrTarget, createdAt, id), chia vòng tròn liên tục theo reviewerIds có thứ tự; Admin được chỉnh A. Preview trả batchRevision; assign kiểm revision và phủ 1-1 DRAFT trong transaction. B khác mọi A; trùng trả 409 CONFIRMER_IN_REVIEW_GROUP. |
| BR-24 | Hạn A/B xác định khi giao; B không tính lại khi A duyệt. Nhắc 08:00 giờ Việt Nam ngày trước hạn; đổi hạn bắt buộc reason, audit UPDATE_DUE_DATE cấp lô với hạn cũ/mới và phạm vi. Quá hạn chỉ cảnh báo; Admin chủ động xử lý, không tự loại/import/giao lại. |
| BR-25 | A Duyệt hoặc Từ chối từng câu được giao; A chỉ được sửa khi item đang `DRAFT` và được giao cho A. Sau `FIRST_APPROVED` hoặc `REJECTED`, A không được sửa; không có bước Gửi gói. B thấy câu ngay sau khi A duyệt thành `FIRST_APPROVED`. |
| BR-26 | B chỉ đọc; Xác nhận hoặc Loại bỏ từng câu, hoặc `CONFIRM_ALL` trong đúng batch đang mở, chỉ các câu `FIRST_APPROVED` thuộc B hiện tại. `CONFIRM_ALL` chạy một transaction và ghi một audit cấp batch với `item_id = NULL`, `updatedCount` và `itemIds` trong `details`. B không sửa và không trả về A. |
| BR-27 | Sau mỗi lần A sửa hoặc bấm Duyệt (`APPROVE`) khi item còn `DRAFT`, hệ thống chạy lại luật cứng và T1–T2 (`pg_trgm` `similarity()`, fallback trigram JS): tương đồng `≥ 0,85` chặn ngay với HTTP `422 DUPLICATE_AFTER_EDIT`; mức `0,65 .. < 0,85` cho lưu/duyệt nhưng ghi `ItemCheckResult` (`level: 'SOFT'`, cờ `DUPLICATE_NEAR_SUSPECT`); mức `< 0,65` xóa cờ `DUPLICATE_NEAR_SUSPECT` cũ. Comment khi Approve/Confirm là tùy chọn; comment khi Reject/Remove hoặc Admin soft reject là bắt buộc. |
| BR-28 | Chỉ C3/import khi không còn DRAFT hoặc FIRST_APPROVED; chỉ SECOND_APPROVED có C3 hợp lệ hoặc được Admin chấp nhận cờ mới import. Sau ít nhất một câu import và còn SECOND_APPROVED chưa kết thúc, lô PARTIALLY_IMPORTED; C3 stale phải chạy lại và quyết lại cờ mềm. DONE khi lô có item và mọi item kết thúc; lô rỗng do lỗi là FAILED. |
| BR-29 | REJECTED/AI_REJECTED kết thúc, không giao lại/reset. Reject/Remove/soft reject bắt buộc comment. Admin được chủ động cancel-pending với reason để hủy DRAFT/FIRST_APPROVED thành REJECTED; ghi CANCEL_PENDING cấp lô và phân biệt trong báo cáo chất lượng. |
| BR-30 | Trạng thái Item chỉ đi một chiều, không có đường quay lại; FINAL_APPROVED không sửa (#64); irt_b hợp lệ trong [−4, +4] (cấu hình, DC-34); câu mới calibrated = false, irt_b khởi tạo theo trung bình irt_b của các câu mẫu hoặc giá trị file (nếu có). |

### 9b.7. Mã lỗi nghiệp vụ

| **Mã lỗi** | **HTTP** | **Ngữ cảnh** |
| --- | --- | --- |
| PASSWORD_CHANGE_REQUIRED | 403 | Tài khoản còn mustChangePassword gọi route ngoài change-password / me / logout |
| NOT_IN_ROUND | 403 | SV không thuộc danh sách của kỳ được chọn |
| ROUND_NOT_OPEN | 409 | Kỳ chưa mở hoặc đã đóng tại thời điểm bắt đầu phiên |
| ROUND_ALREADY_COMPLETED | 409 | SV đã có phiên COMPLETED trong kỳ |
| SESSION_IN_PROGRESS | 409 | SV đang có phiên IN_PROGRESS (kèm sessionId) |
| IMPORT_GRID_EXPIRED | 410 | Lưới tạm đã hết TTL |
| IMPORT_GRID_EMPTY | 422 | Bấm Lưu khi lưới rỗng |
| IMPORT_FILE_INVALID | 400 / 413 | File sai định dạng, quá dung lượng hoặc quá số dòng |
| INVALID_RESET_OTP | 400 | OTP sai, hết hạn hoặc đã bị hủy sau 5 lần sai |
| RATE_LIMITED | 429 | Vượt giới hạn tần suất (đăng nhập, quên mật khẩu, đặt lại mật khẩu) |

Định dạng lỗi hiện tại ({statusCode, message, error, timestamp, path}) chưa có mã ổn định; trường code là việc của backend, SRS chỉ dùng các mã trên. Mã lỗi nghiệp vụ của phần câu hỏi (vòng 3): xem Mục 9b.18.

### 9b.8. Điểm còn mở và trạng thái chốt

- Q-2 (đã chốt 27/11/2026): phiên đang chạy tiếp tục tới expires_at đã cấp; chặn phiên mới (BR-12).

- Q-4 (đã chốt 09/11/2026, Quyết định #134 D4): mật khẩu tối thiểu 8 ký tự, bắt buộc chữ thường, chữ hoa, chữ số và ký tự đặc biệt (BR-06; Mục 15.3).

- Q-5 (chốt pilot staging 28/11/2026): chọn **Brevo SMTP Relay** cho thử nghiệm staging/demo (giữ `MailPort` trung lập; Gmail App Password cho dev); cần xác minh thật SPF/DKIM và quota ~300 mail/ngày.

- Q-3: định dạng sơ đồ thành phần/triển khai (Component/Deployment đã bổ sung ở `design/component-deployment/`).

- BR-08 (chốt 27/11, cập nhật công bố 16/12) & BR-18 (chốt 28/11): BR-08 cho phép công bố kỳ DRAFT khi `now < closesAt` (mở ngay `OPEN` nếu `opensAt <= now`), khóa sửa tên sau công bố và quy định sửa giờ theo SCHEDULED/OPEN/CLOSED; BR-18 chặn thu hồi Admin cuối và giữ quyết định #136 hoãn bảng `audit_logs` DB sang Khóa luận (ghi log Pino có cấu trúc).

- Đề xuất vòng 2 (DC-24) đã chốt nghiệp vụ: UCADM08 mở rộng thành "Import tài khoản (SV, GV)"; tạo từng người gộp vào UCADM09; endpoint `POST /students`, `POST /teachers`, `kind=STUDENT|TEACHER`; trùng trả `409 CONFLICT` (`BR-20`).

- Lưu ý mã: các mã Q-7 đến Q-12 dưới đây thuộc kế hoạch sinh/duyệt đề AI bản 5; chúng khác với các câu hỏi Q-2 đến Q-5 phía trên (thuộc kế hoạch import/kỳ thi).

- Q-7 (chốt hạn mức 28/11; ngưỡng ở **trạng thái pilot / chưa kiểm chứng**): giới hạn **50 câu/lô** và **250 lượt gọi AI/lô** (`DECISIONS_LOG:213`). Các ngưỡng khởi điểm (`overRate = 0.25`, `chunkSize = 10`, `maxRefillRounds = 2`, T2 `0.65`/`0.85`, T3 `0.90` `SOFT`, lưu `AI_REJECTED` 90 ngày không auto-delete) giữ ở trạng thái pilot cho tới khi smoke test thật đạt.

- Q-8 (cập nhật 28/11): few-shot lấy 3–5 câu đã duyệt cùng kỹ năng/CEFR từ DB hiện tại (`items.generated_from_ref_ids`); vẫn cần rà bằng chứng bản quyền bộ nguồn trước phát hành.

- Q-9 (trạng thái **pilot / chưa kiểm chứng**): gọi **Gemini trực tiếp qua endpoint tương thích OpenAI** (không có LiteLLM dự phòng ở chế độ thử; `DECISIONS_LOG:207`); embedding mặc định pilot `gemini-embedding-001@768`. Chưa coi là kiểm thử tích hợp đạt vì smoke test sinh/C1 nhận HTTP 503.

- Q-10 (đã có migration `20261126120400_enable_pg_trgm`): cần chạy kiểm chứng `prisma migrate deploy` trên PostgreSQL staging ở Wave 0C.

- Q-11 (đề xuất gửi GVHD, chờ bằng chứng xác nhận cho `COMMITMENT_BASELINE.md`): ranh giới RQ1/RQ2 Tiểu luận (mô phỏng + oracle; User Study 50–100 SV giữ ở Khóa luận). Q-12: tách rõ `irt_b` `[−4, +4]` với ngưỡng Outlier Early Stop `[−2.5, +1.5]` và viết test biên CAT.

- Theo quyết định 26/11/2026: hạn A/B tính khi giao, nhắc lúc 08:00 ngày trước hạn; quá hạn chỉ cảnh báo, Admin xử lý thủ công. Một GV B chung lô, không thuộc nhóm A. Quy tắc comment và import một phần xem BR-22–BR-30.

### 9b.9. Phạm vi và vòng đời câu hỏi (vòng 3)

Từ vòng 3 (DC-27 đến DC-45), câu hỏi chỉ vào Item Bank qua một lô (batch) và đi một chiều: Admin tạo lô bằng AI hoặc import file ⇒ AI check ⇒ Admin giao việc ⇒ GV A sửa/duyệt/từ chối ⇒ GV B xác nhận hoặc loại từng câu đã được A duyệt ⇒ Admin kiểm tra C3 và import câu đủ điều kiện ⇒ FINAL_APPROVED. Quá hạn không tự hoàn tất câu. Không có đường quay lại: B không trả về A, câu bị loại không giao lại.

Không ai thêm từng câu bằng form (bỏ UCGV03); GV không import; Admin không soạn, không sửa và không duyệt nội dung câu, chỉ quản lý lô, giao việc, kiểm tra và import.

```
Admin tạo lô (AI sinh) hoặc import file
        │
        ▼
[C1 / C2: AI check] ── rớt ──► AI_REJECTED
        │ qua
        ▼
DRAFT ── Admin bấm Giao việc ──► GV vai A duyệt
        │ Duyệt                      │ Từ chối
        ▼                            ▼
FIRST_APPROVED                    REJECTED
        │ câu đã được A duyệt chuyển sang vòng 2 của B
        ▼
GV vai B:  Xác nhận ──► SECOND_APPROVED
           Loại bỏ  ──► REJECTED
        │ câu đủ điều kiện kiểm tra cuối
        ▼
Admin bấm Kiểm tra (C3)
   ├─ qua ───────► Admin Import ──► FINAL_APPROVED
   ├─ lỗi cứng ──► AI_REJECTED
   └─ lỗi mềm ───► Admin quyết: Import (ghi ACCEPT_FLAG) hoặc Loại (REJECTED)
```

### 9b.10. Trạng thái câu hỏi và trạng thái lô

| **Trạng thái Item** | **Ý nghĩa** | **Ai/cái gì chuyển** |
| --- | --- | --- |
| DRAFT | Đã qua AI check, chờ Admin giao việc, hoặc đã giao và chờ A duyệt | Hệ thống (sau C1/C2) |
| FIRST_APPROVED (mới) | A đã duyệt (ghi first_review); chờ B xác nhận | A bấm Duyệt |
| SECOND_APPROVED (mới) | B đã xác nhận; chờ Admin kiểm tra và import | B bấm Xác nhận (từng câu hoặc "tất cả câu còn lại") |
| FINAL_APPROVED (đổi tên từ trạng thái đã duyệt cũ) | Đã vào ngân hàng, dùng cho CAT, cấm sửa (#64); calibrated = false | Admin bấm Import (ghi approved_by, approved_at) |
| REJECTED | Người loại: A, B hoặc Admin khi quyết lỗi mềm; bắt buộc lưu comment | A, B, Admin |
| AI_REJECTED (mới, tên là đề xuất) | Máy loại ở C1, C2 hoặc C3; lưu mã lý do (lý do của hệ thống, khác #56 vốn nói về lý do của người) | Hệ thống |

Hai trạng thái cũ "chờ duyệt" và "đã duyệt" (tên cũ) bị bỏ; không còn giá trị nào ngoài sáu giá trị trên.

Trạng thái đích: GENERATING/IMPORTING ⇒ CHECKING ⇒ READY_TO_ASSIGN ⇒ IN_REVIEW; chỉ khi hết DRAFT/FIRST_APPROVED mới READY_TO_FINALIZE ⇒ FINAL_CHECKED ⇒ PARTIALLY_IMPORTED sau ít nhất một câu import và còn SECOND_APPROVED. Từ PARTIALLY_IMPORTED tiếp tục xử lý cờ/import; nếu C3 stale chạy lại C3 và quyết lại cờ. DONE khi lô có item và mọi item kết thúc, kể cả không có câu import; lô rỗng do lỗi FAILED. PARTIAL (sinh thiếu) khác PARTIALLY_IMPORTED; PARTIAL chỉ dùng ở `[KL]` (`Q-06` B4), TL không đặt trạng thái này. Thiết kế chưa xác nhận triển khai.

### 9b.11. Tạo lô: bằng AI và bằng import file

**Bằng AI (UCADM11).** Đầu vào: skill, cefr_level, topic_tag (tùy chọn), N (tối đa **50 câu/lô**). Nhóm GV chưa chọn ở bước này, chỉ chọn lúc Giao việc (DC-41). Chạy nền qua hàng đợi PostgreSQL có lease (`item_batch_jobs`); Admin nhận batchId và xem tiến độ.

| **Bước** | **Việc** | **Tốn API?** |
| --- | --- | --- |
| G1 | Lấy k = 3 đến 5 câu mẫu đã duyệt cùng bộ lọc từ DB hiện tại (few-shot); ghi `items.generated_from_ref_ids` | Không |
| G2 | **TL:** sinh đúng N câu chia thành các lời gọi nhỏ; **[KL]** sinh dư: số câu sinh bằng N nhân (1 + overRate) (pilot 0.25), làm tròn lên, chia thành các lời gọi nhỏ (pilot 10); mỗi lời gọi trả một mảng JSON gồm nội dung, 4 đáp án, đáp án đúng, irt_b gợi ý và giải thích | Có (lời gọi chính) |
| C1 | AI check lần 1 (Mục 9b.12) | Chỉ ở tầng cuối |
| G6 | **[KL] (`Q-06` B4, TL không làm; thiếu câu chỉ ghi log, lô đi tiếp với số câu hợp lệ, rỗng ⇒ FAILED)** Bù thiếu: còn ít hơn N thì sinh thêm chỉ phần thiếu, tối đa R vòng (pilot 2); hết R vòng ⇒ báo "thiếu x câu" | Có, nhỏ |
| G7 | Cắt về N; irt_b khởi tạo = trung bình irt_b của k câu mẫu, calibrated = false, source = AI_GENERATED; lưu Explanation | Không |

- Giải thích AI sinh cùng lời gọi G2 và lưu vào bảng explanations gắn Item (DC-31; #60, #63); A xem và sửa, B chỉ xem; C1 tầng 5 và C3 kiểm giải thích khớp đáp án. Không sinh lazy.

- Kiểm soát chi phí (`DECISIONS_LOG:207–215`): trần **250 lượt gọi AI mỗi lô** (`BATCH_BUDGET_EXCEEDED` / `AI_BUDGET_EXCEEDED`, cấp lượt nguyên tử trong PostgreSQL cho sinh, embedding, G5, C2/C3 và retry); ghi tên và phiên bản mô hình thật của từng lời gọi (TC2.3); chế độ thử gọi **Gemini trực tiếp qua endpoint tương thích OpenAI** (không có LiteLLM dự phòng ở chế độ thử; toàn bộ cấu hình AI ở trạng thái **pilot / chưa kiểm chứng runtime** do smoke test sinh/C1 chưa đạt).

**Bằng import file (UCADM12, chỉ Admin).** Dùng lưới tạm DC-22 (tải nhiều file, dòng lỗi bị loại kèm popup, bấm Lưu mới ghi). Cột .xlsx (đề xuất): Skill, CEFR, Topic, Câu hỏi, A, B, C, D, Đáp án, Giải thích (**bắt buộc** trong TL), Độ khó irt_b (tùy chọn). Bấm Lưu ⇒ tạo lô source = IMPORTED, chạy C2 trên các dòng trong lưới, rồi cùng luồng sau đó. **TL (`Q-06` B5, 10/12/2026):** dòng thiếu giải thích bị loại khỏi lưới với mã `EXPLANATION_REQUIRED` (popup dòng bị loại); sinh bổ sung giải thích theo nhóm là `[KL]` (giữ chỉ số M11 = 100% không phụ thuộc quota AI).

### 9b.12. Ba điểm AI check (C1, C2, C3)

Nguyên tắc chung (DC-30, DC-45): (1) rẻ trước, đắt sau — luật cứng, băm, pg_trgm chạy trước; embedding và lời gọi AI chỉ chạy cho câu còn sống; (2) gộp nhiều câu vào một lời gọi AI; (3) không tính lại điều đã biết — mỗi câu có content_hash, kết quả gắn với hash và được tái sử dụng khi hash không đổi, kể cả ở lần 3; (4) embedding tính đúng một lần cho mỗi nội dung và lưu item_embeddings; (5) mỗi lần check ghi báo cáo có mã lý do để Admin hiểu và hiệu chỉnh ngưỡng.

**C1 — sau khi AI sinh** (đầu vào chưa đáng tin, lọc nặng nhất; đây là lần duy nhất có số câu dư để loại thoải mái):

| **Tầng** | **Việc** | **Tốn API** | **Kết quả** |
| --- | --- | --- | --- |
| 1. Luật cứng | Đủ 4 đáp án khác nhau, đúng 1 đáp án đúng, độ dài hợp lệ, irt_b trong [−4, +4], đúng skill/CEFR, có giải thích | Không | Hỏng ⇒ AI_REJECTED |
| 2. Trùng T1 | Băm chuẩn hóa so với ngân hàng, câu đang trong mọi lô khác và các câu cùng lô (tại C3 băm được tính lại từ nội dung hiện tại, không dùng băm cũ; không tự trùng với chính câu đang kiểm — `D-02`) | Không | Trùng ⇒ AI_REJECTED (`DUPLICATE_EXACT`) |
| 3. Trùng T2 | pg_trgm trên nội dung + đáp án | Không | ≥ ngưỡng cao: AI_REJECTED; giữa hai ngưỡng: cờ mềm |
| 4. Trùng T3 | Embedding `gemini-embedding-001@768` (pilot, chỉ câu còn lại), cosine tính trong ứng dụng | Có (embedding) | ≥ 0,90 (pilot): cờ mềm (`DUPLICATE_SEMANTIC_SUSPECT`) kèm câu bị nghi trùng |
| 5. G5 | Kiểm đáp án độc lập (**2 lượt gọi AI riêng**): lượt 1 chọn đáp án không kèm đáp án gốc/giải thích; lượt 2 kiểm lời giải với đáp án vừa chọn | Có (2 lượt) | Khớp ⇒ `INDEPENDENT_ANSWER_CHECKED` (`PASS`); lệch ⇒ `INDEPENDENT_ANSWER_MISMATCH` (`SOFT`, không tự loại) |

**C2 — khi Admin import file có sẵn** (đầu vào do người soạn): không sinh dư, không bù thiếu; luôn có kiểm trùng nội bộ file/lưới; vẫn chạy đủ tầng 1 đến 5 nhưng: tầng 1 thêm kiểm cột bắt buộc, kiểu dữ liệu, giá trị CEFR/Skill hợp lệ và lỗi hiện ngay trên lưới (dòng sai không vào lưới, có popup); tầng 2 đến 4 chạy ngay lúc tải file lên lưới để Admin thấy sớm (trùng dòng đã có trong lưới ⇒ bỏ qua, DC-22); tầng 5 (G5) chạy một lần khi bấm Lưu, không chạy mỗi lần tải thêm file; giải thích thiếu ⇒ dòng bị loại ở tầng 1 (`EXPLANATION_REQUIRED`); sinh bổ sung theo nhóm là `[KL]` (`Q-06` B5).

**C3 — trước FINAL_APPROVED, Admin bấm Kiểm tra** (chỉ khi lô ở READY_TO_FINALIZE, DC-44). Mục tiêu khác C1: bắt các hỏng hóc xảy ra sau khi người can thiệp và xung đột với ngân hàng đã thay đổi trong lúc lô chờ; vì vậy chạy theo thay đổi (delta):

| **Kiểm** | **Chạy trên** | **Cách tiết kiệm** | **Loại lỗi** |
| --- | --- | --- | --- |
| Luật cứng (tầng 1) | Mọi câu SECOND_APPROVED | Không tốn API | Cứng |
| Toàn vẹn quy trình | Câu được kiểm | A thuộc phân công, B là confirmer của lô và không thuộc nhóm A; chỉ câu đã qua hai vòng mới có thể import | Cứng |
| Trùng T1–T2 | Mọi câu, so với ngân hàng hiện tại (có thể có câu mới từ lô khác) và các câu cùng lô; T1 tính lại băm từ nội dung hiện tại, câu đã sửa sau C2 thành trùng vẫn bị bắt (`D-02`) | Không tốn API | Cứng (T1, T2 ≥ ngưỡng cao); mềm (giữa hai ngưỡng) |
| Trùng T3 | Câu đã đổi hash hoặc chưa có embedding; còn lại chỉ so với các câu ngân hàng mới thêm kể từ lần check trước | Embedding đã lưu, cosine trong ứng dụng | Mềm |
| G5 + giải thích khớp | Chỉ câu A đã sửa (hash khác hash lúc qua C1/C2) | Câu không sửa dùng lại kết quả lần trước; gộp nhóm | Mềm |
| Thống kê | — | — | Báo cáo: số câu A sửa, tỷ lệ A/B loại |

Kết quả C3 hiển thị cho Admin theo câu (qua / cờ mềm / lỗi cứng, mã lý do, câu bị nghi trùng, bản gốc so với bản đã sửa) và tổng hợp theo GV. Import bị khóa cho đến khi có báo cáo C3 còn hiệu lực (không câu nào đổi và ngân hàng không đổi kể từ lúc kiểm); nếu đổi, hệ thống yêu cầu kiểm lại phần chênh (FINAL_CHECK_STALE). Import còn bị **chặn tuyệt đối** (409) nếu lô còn bất kỳ câu `DRAFT` hoặc `FIRST_APPROVED`, kiểm trong cùng transaction Serializable với việc import (`D-01`).

**Xử lý câu rớt C3 (phương án O2, mặc định đã chấp nhận):** lỗi cứng (cấu trúc, trùng gần như giống hệt) tự chuyển AI_REJECTED; lỗi mềm hiện cho Admin quyết: Import hoặc Loại (REJECTED); câu bị cờ mềm mà Admin chọn Import được ghi ACCEPT_FLAG để truy vết. Hai phương án đã loại: O1 (mọi câu rớt tự AI_REJECTED — loại nhầm câu chỉ bị cờ nhẹ) và O3 (trả lại A để sửa — mở lại vòng lặp, đảo #109). Lý do chọn O2: giữ luồng một chiều; không dồn phán đoán chủ quan cho máy; Admin không sửa nội dung nên không phá tính độc lập.

### 9b.13. Giao việc và chia đều

Điều kiện: lô ở READY_TO_ASSIGN (đã qua C1/C2); Admin xem được số câu còn lại, danh sách "AI đã loại" và cờ mềm. Các bước Admin:

- Bấm Giao việc; chọn nhóm GV A và một GV B chung cấp lô. Mỗi câu được giao cho một GV A; B không được trùng bất kỳ GV A nào trong nhóm phân công của lô. Nguồn phân công B là `ItemBatch.confirmerId`.

- Đặt hạn cho từng vòng: `first_review.dueAt` cho A, `second_review.dueAt` cho B; cả hai hạn được xác định khi giao, không tính lại hạn B khi A duyệt.

- Thiết kế đích: `POST /api/v1/item-batches/:id/assign-preview` nhận `reviewerIds` có thứ tự; backend sắp DRAFT theo `(skill, cefrTarget, createdAt, id)` và chia vòng tròn liên tục, trả gợi ý cùng `batchRevision`. Admin được chỉnh A theo câu trước khi giao; số câu tổng và trong mỗi cặp skill/CEFR chênh tối đa một, không bảo đảm mỗi GV có đủ nhóm.

Assign dùng `{ confirmerId, firstDueAt, secondDueAt, assignments: [{ itemId, reviewerId }], batchRevision }`; backend kiểm tra revision, phủ 1-1 DRAFT, vai trò/hoạt động và B khác mọi A trong transaction. Body mới phá tương thích body cũ; cần phối hợp FE/BE hoặc adapter/version khi có consumer. Đây là thiết kế đích, chưa xác nhận tồn tại trong mã.

Sau khi giao, lưu A theo câu, B trên lô, hạn hai vòng và `ASSIGN` theo câu. `reassign` đổi A của DRAFT với reason; `reassign-confirmer` đổi B chung với reason, giữ hạn và quyết định cũ, ghi một audit cấp lô. B cũ mất quyền Teacher Review lô; B mới chỉ quyết các câu FIRST_APPROVED. Thông báo đổi B: ghi outbox cùng transaction, worker gửi sau commit; cần test retry, gửi lặp và thao tác đồng thời.

### 9b.14. GV vai A, GV vai B, hạn và nhắc

**GV vai A (UCGV14).** A chỉ sửa câu được giao khi `DRAFT` và lô `IN_REVIEW`; sau kiểm tra nội dung, A chọn Duyệt (`FIRST_APPROVED`) hoặc Từ chối (`REJECTED`). Từ chối bắt buộc comment; Duyệt không bắt buộc. Kết quả ghi vào `first_review`, lần sửa đầu lưu `originalSnapshot`. B thấy câu ngay sau khi A duyệt.

**GV vai B (UCGV15).** B chỉ đọc các câu `FIRST_APPROVED` của lô được giao. B xác nhận (`SECOND_APPROVED`, comment tùy chọn) hoặc loại (`REJECTED`, bắt buộc comment). `CONFIRM_ALL` chỉ áp dụng các câu `FIRST_APPROVED` trong lô `IN_REVIEW` của B, trong một transaction; ghi một event cấp lô với `item_id = NULL`, số lượng và danh sách ID đã cập nhật. B không sửa hay trả lại câu cho A.

**Hạn và nhắc.** Hai hạn xác định khi giao; email nhắc lúc 08:00 giờ Việt Nam ngày trước hạn. Admin chỉnh hạn cho việc chưa xử lý, nhập lý do bắt buộc; ghi một event `UPDATE_DUE_DATE` cấp lô với hạn cũ/mới, actor, lý do và phạm vi ảnh hưởng, đồng thời thay lịch nhắc tương ứng. Quá hạn chỉ cảnh báo để Admin xử lý thủ công, không tự loại, import hoặc giao lại.

**Sau khi B confirm.** Không chạy C3/import khi còn `DRAFT` hoặc `FIRST_APPROVED`. Admin có thể chủ động hủy các câu tồn đọng bằng `cancel-pending` với reason, chuyển chúng sang `REJECTED`, ghi một event `CANCEL_PENDING` cấp lô và phân biệt hủy hành chính với loại chất lượng trong báo cáo. Chỉ câu `SECOND_APPROVED` có C3 hợp lệ/đã xử lý cờ mới import thành `FINAL_APPROVED`. Sau ít nhất một câu đã import mà còn `SECOND_APPROVED`, lô `PARTIALLY_IMPORTED`; Admin xử lý cờ/import tiếp. C3 stale phải chạy lại và Admin quyết lại cờ mềm, không tự kế thừa `ACCEPT_FLAG` cũ. `DONE` khi lô có item và mọi item kết thúc, kể cả 0 câu import; lô rỗng do lỗi sinh/import là `FAILED`. Lô rỗng không do lỗi chưa được định nghĩa.

### 9b.15. Câu bị loại

| **Loại bởi** | **Trạng thái** | **Lưu gì** | **Ai xem** | **Dùng lại?** |
| --- | --- | --- | --- | --- |
| Máy ở C1, C2, C3 | AI_REJECTED | Nội dung + mã lý do + câu bị nghi trùng (nếu có) | Chỉ Admin (tab "AI đã loại") | Không; Admin dùng để chỉnh ngưỡng; dọn sau N ngày (cấu hình, Q-7) |
| GV vai A hoặc B | REJECTED | Nội dung và comment bắt buộc | Admin (danh sách và thống kê theo GV) | Không; muốn bù thì tạo lô mới |
| Admin (lỗi mềm ở C3) | REJECTED | Nội dung và comment bắt buộc | Admin | Không |

Câu AI_REJECTED không được đưa cho GV. Thống kê bắt buộc: tỷ lệ loại theo tầng AI, theo A, theo B, để hiệu chỉnh.

### 9b.16. Ma trận quyền nghiệp vụ câu hỏi

| **Hành động** | **Admin** | **GV vai A (đúng người)** | **GV vai B (đúng người)** | **GV khác** | **SV** |
| --- | --- | --- | --- | --- | --- |
| Tạo lô AI, import file, giao việc, giao lại, chỉnh hạn, Kiểm tra, Import, quyết lỗi mềm | ✅ | ❌ | ❌ | ❌ | ❌ |
| Sửa nội dung, Duyệt/Từ chối | ❌ | ✅ câu của mình | ❌ | ❌ | ❌ |
| Xác nhận/Loại, "xác nhận tất cả còn lại" | ❌ | ❌ | ✅ câu giao cho mình | ❌ | ❌ |
| Xem "AI đã loại" và thống kê | ✅ | ❌ | ❌ | ❌ | ❌ |

Các UC cũ sửa theo quyền mới (đề xuất, chờ đồng bộ với đặc tả Use Case): UCGV02 (xem/lọc ngân hàng): Admin xem mọi câu của lô kể cả AI_REJECTED; GV chỉ thấy câu được giao (xem chỉ đọc ở màn Ngân hàng câu hỏi của giảng viên /teacher/item-bank và qua Hộp việc). UCGV04 (xem/sửa chi tiết câu): chỉ GV vai A sửa câu được giao khi còn DRAFT; từ FIRST_APPROVED trở đi không sửa; FINAL_APPROVED cấm sửa (#64). UCGV06 (xóa câu Nháp/Từ chối): câu REJECTED và AI_REJECTED giữ trong lô (DC-43), AI_REJECTED dọn theo cấu hình; việc UCGV06 còn tồn tại hay không chờ chốt. UCGV03 (thêm câu bằng form) bỏ; UCGV05 (duyệt) được thay bằng UCGV14, UCGV15.

### 9b.17. Luồng nghiệp vụ câu hỏi L-1 đến L-8

Ký hiệu: A = GV vai A, B = GV vai B, Ad = Admin, H = hệ thống.

**L-1 — Tạo lô bằng AI (UCADM11).** Ad nhập skill, CEFR, topic, N ⇒ H kiểm giới hạn, tạo lô (GENERATING), đẩy job ⇒ worker chạy G1, G2, C1, G6, G7 ⇒ lô READY_TO_ASSIGN (hoặc PARTIAL / FAILED) ⇒ thông báo Ad. Mỗi lời gọi ghi mô hình và token.

**L-2 — Tạo lô bằng import file (UCADM12, đề xuất).** Ad tải một hoặc nhiều file vào lưới (C2 tầng 1 đến 4 chạy ngay) ⇒ xem lưới và popup ⇒ bấm Lưu ⇒ H tạo lô IMPORTED, chạy C2 tầng 5 ⇒ READY_TO_ASSIGN.

**L-3 — Xem kết quả và giao việc (UCADM13).** Admin chọn nhóm A và một B chung, đặt hạn hai vòng, xem trước và xác nhận. Hệ thống ghi reviewer_id từng câu, confirmer_id cấp lô, hạn và nhật ký ASSIGN; lô IN_REVIEW và đặt nhắc.

**L-4 — A duyệt (UCGV14).** A sửa/duyệt/từ chối từng câu (H kiểm lại luật cứng + T1–T2 sau sửa và khi duyệt: `≥ 0,85` trả `422 DUPLICATE_AFTER_EDIT`, `0,65..<0,85` gắn cờ `SOFT DUPLICATE_NEAR_SUSPECT`, `< 0,65` xóa cờ cũ) ⇒ quyết định ghi vào first_review; không còn bước gửi gói.

**L-5 — B confirm (UCGV15).** B mở danh sách câu được giao ⇒ xử lý từng câu hoặc "xác nhận tất cả còn lại" ⇒ ghi second_review.

**L-6 — Theo dõi, chỉnh hạn, giao lại.** Ad xem tiến độ theo câu/GV, chỉnh hạn, giao lại.

**L-7 — Kiểm tra và import (UCADM14, đề xuất).** Lô READY_TO_FINALIZE ⇒ Ad bấm Kiểm tra (C3) ⇒ xem báo cáo ⇒ quyết lỗi mềm ⇒ Import (chặn nếu còn câu DRAFT/FIRST_APPROVED; H chạy lại T1–T2 nhanh) ⇒ FINAL_APPROVED.

**L-8 — Quá hạn.** Hiển thị, không tự đổi trạng thái; Ad xử lý như L-6.

### 9b.18. Mã lỗi nghiệp vụ — phần câu hỏi (đề xuất)

| **Mã lỗi** | **HTTP** | **Ngữ cảnh** |
| --- | --- | --- |
| NOT_ASSIGNED | 403 | GV thao tác câu không được giao cho mình (hoặc sai vai A/B) |
| `CONFIRMER_IN_REVIEW_GROUP` | 409 | GV B được chọn trùng với một GV A trong cùng lô (assign / reassign-confirmer) |
| FINAL_CHECK_REQUIRED | 409 | Import khi chưa có báo cáo C3 |
| FINAL_CHECK_STALE | 409 | Import khi báo cáo C3 hết hiệu lực (câu hoặc ngân hàng đã đổi sau lúc kiểm) |
| BATCH_NOT_READY_TO_FINALIZE | 409 | Kiểm tra/Import khi lô chưa ở READY_TO_FINALIZE |
| DUPLICATE_AFTER_EDIT | 422 | Bản A sửa bị trùng (T1–T2) ⇒ chặn Duyệt |
| INVALID_AFTER_EDIT | 422 | Bản A sửa vi phạm luật cứng ⇒ chặn Duyệt |
| BATCH_BUDGET_EXCEEDED | 409 | Vượt trần 250 lượt gọi AI mỗi lô |
| `AI_BUDGET_EXCEEDED` | 409 / `lastError` | Lô đã cạn ngân sách AI, chặn retry tự động (đồng bộ `@apt/shared-types` v3.1.0) |
| IMPORT_GRID_EXPIRED | 410 | Lưới tạm import đề hết TTL (mã dùng chung với Mục 9b.7) |

**[NOTE]** Danh sách mã trên là hợp đồng/đề xuất tài liệu, chưa đồng bộ đầy đủ OpenAPI của nhánh tích hợp. Backend hiện có một số trường hợp trả lỗi validation NestJS tổng quát; không coi mã/HTTP đề xuất là bằng chứng mọi endpoint đã được xác minh.

**[NOTE]** Các ca kiểm thử cần bao gồm: chia vòng tròn, B không trùng bất kỳ A nào trong lô, B thấy câu ngay sau A duyệt, cờ nhắc không ghi đè JSON review, xác nhận hàng loạt đồng thời và audit cấp lô, giao lại chỉ DRAFT, đổi hạn có lý do, C3/import một phần, quyền phiên thi, và chỉ `FINAL_APPROVED` được CAT chọn. Kết quả thực tế và các ca chưa kiểm chứng xem feature plan và nhật ký kiểm thử; không coi danh sách yêu cầu này là bằng chứng mọi ca đã chạy.

---

### 9b.19. Tổng quan hệ thống cho Admin (F-29, UCADM05) — đề xuất 14/11/2026

API `GET /api/v1/reports/overview?examRoundId=` (chỉ ADMIN). Trả `studentsCompleted`, `finalApprovedItems`, `batchesNeedingAction`, `openExamRounds`, `cefrDistribution` (6 phần tử theo `CEFRLevel`), `itemStatusCounts` (6 phần tử theo `ItemStatus`), danh sách kỳ thi đang mở. Định nghĩa:

| Chỉ số | Định nghĩa | Chịu ảnh hưởng của `examRoundId` |
|---|---|---|
| SV đã thi | Số SV khác nhau có ít nhất một `test_sessions` `COMPLETED` (gồm `TIMEOUT`, không gồm `ABANDONED`) | Có |
| Câu vào ngân hàng | Số `items` có `status = FINAL_APPROVED` | Không |
| Lô cần xử lý | Số `item_batches` ở `READY_TO_ASSIGN`, `READY_TO_FINALIZE`, `FINAL_CHECKED`, `FAILED`, `PARTIAL`, `PARTIALLY_IMPORTED` (đang chờ Admin; `IN_REVIEW` chờ GV nên không tính) | Không |
| Kỳ đang mở | Số kỳ có `effectiveStatus = OPEN` (BR-10) | Không |
| Phân phối CEFR | Mức CEFR của hồ sơ mới nhất của mỗi SV (mỗi SV một lần) | Có |
| Thống kê trạng thái câu | Đếm `items` theo 6 giá trị `ItemStatus`; `AI_REJECTED` chỉ hiển thị cho Admin | Không |

Bảng "Kỳ thi đang mở": mỗi dòng có tên, giờ mở/đóng, thời lượng, số SV của kỳ và ba số chưa thi / đang thi / hoàn thành (cộng lại bằng số SV; chưa thi = tổng − đang thi − hoàn thành, gồm cả SV bỏ dở vì được thi lại). `examRoundId` không tồn tại ⇒ 404 NOT_FOUND; không phải UUID ⇒ 400. Trạng thái kỳ tính bằng hàm `effectiveStatus` (mục 9b.5), không đọc cột `status`.

Không có số so sánh với kỳ trước, không có nút xuất báo cáo tổng quan, không tự cập nhật (chỉ làm mới khi tải trang hoặc bấm nút) trong phạm vi Tiểu luận. Ngưỡng θ→CEFR trên biểu đồ phải theo mục 4.6 (không đặt ngưỡng riêng).

## X. API CONTRACT

```
HEALTH
  GET    /api/v1/health                               # Liveness probe {status, uptime, timestamp}
  GET    /api/v1/ready                                # Readiness probe (kiểm tra PostgreSQL & Redis; 200 ok / 503 degraded)

AUTH
  POST   /api/v1/auth/login
  GET    /api/v1/auth/me                              # Người dùng hiện tại {sub, email, role, mustChangePassword}; FE (BFF) gọi phía server
  POST   /api/v1/auth/refresh                         # [KL] (chốt Q-04 PA-A 10/12/2026; chưa triển khai ở TL, đã bỏ JWT_REFRESH_EXPIRES_IN)
  POST   /api/v1/auth/logout                          # [KL] (chốt Q-04 PA-A 10/12/2026; logout FE xóa cookie phiên cục bộ)
  POST   /api/v1/auth/change-password        # {currentPassword,newPassword}; cho phép khi mustChangePassword
  POST   /api/v1/auth/forgot-password        # {email} -> luôn 202; rate limit theo email
  POST   /api/v1/auth/reset-password         # {email,otp,newPassword}

TEST SESSION
  POST   /api/v1/sessions                               # {examRoundId}; chỉ STUDENT; tạo phiên trong kỳ được phân công
  GET    /api/v1/sessions/active                        # Lấy phiên IN_PROGRESS hiện tại (nếu có); áp dụng K5 nếu quá hạn
  GET    /api/v1/exam-rounds/:roundId/session/current # Lấy phiên hiện tại của SV thuộc kỳ; không expose sessionId trên URL
  GET    /api/v1/sessions/:id/next-item              # CAT chọn câu tiếp (hoặc finished kèm sessionStatus); chỉ chủ sở hữu STUDENT
  POST   /api/v1/sessions/:id/responses              # Ghi response; trả {accepted, shouldStop, stoppingReason?, sessionStatus?}; chỉ STUDENT
  GET    /api/v1/sessions/:id/result                 # Kết quả; chỉ chủ sở hữu STUDENT (@Roles(STUDENT); GV/Admin xem qua placement-profiles, chốt 11/12/2026)
  GET    /api/v1/sessions/:id/review                 # Xem lại bài làm + lời giải từ bảng explanations (chỉ sau kết thúc phiên)
  GET    /api/v1/sessions/:id/resume                 # Tiếp tục phiên; chỉ chủ sở hữu STUDENT
LANGUAGE PROFILE
  GET    /api/v1/placement-profiles/:studentCode             # 'me' chỉ cho STUDENT (role khác 403); chống dò MSSV trả 404 (QĐ #32)
  GET    /api/v1/placement-profiles/:studentCode/history     # Lịch sử các bài thi đã hoàn thành
  GET    /api/v1/placement-profiles/:studentCode/eduz-export # M2M X-Eduz-API-Key (EduzApiKeyGuard: fail-closed 503/401, Q-02)
  GET    /api/v1/placement-profiles/:studentCode/pdf         # Xuất phiếu hồ sơ năng lực PDF chuẩn A4 (PdfKit + font Be Vietnam Pro; 25/12/2026)
  POST   /api/v1/placement-profiles/:studentCode/advice      # Gửi email tư vấn học thuật trực tiếp qua SMTP kèm Reply-To (ADMIN/TEACHER, throttle 10/phút; 25/12/2026)
  # Ghi chú Q-01 PA-B (10/12/2026): Đã xóa hẳn endpoint GET /api/v1/explanations/items/:itemId để tuân thủ SRS 15.3 Item Protection.

CÂU HỎI / ITEM BANK  (v3.0 vòng 3)  [đề xuất]
  # Bỏ POST/PUT/DELETE /items và POST /items/bulk-import của bản cũ (không còn form thêm từng câu; import chuyển sang lưới tạm)
  GET    /api/v1/items , /api/v1/items/:id                  # Admin xem mọi câu; GV chỉ câu được giao
  # Đã gỡ POST /api/v1/items/generate-explanation (chốt 11/12/2026): lời giải chỉ sinh cùng lời gọi sinh câu của lô (DC-31)

LÔ CÂU HỎI (ADMIN — route thực tế module item-generation, đồng bộ 28/11/2026)
  POST   /api/v1/item-batches/generate                      # tạo lô AI {name?, skill, cefrTarget, topicTag?, count, operationId}
  GET    /api/v1/item-batches/import/template               # tải file mẫu mau-import-ngan-hang-cau-hoi.xlsx (quy ước tiếng Việt không dấu, 25/12/2026)
  POST   /api/v1/item-batches/import/upload                 # multipart "file"; gộp vào lưới tạm Redis
  GET    /api/v1/item-batches/import/grid
  DELETE /api/v1/item-batches/import/grid[/:rowKey]
  POST   /api/v1/item-batches/import/save                   # {name?, operationId?}; tách lô <= 50 câu IMPORTED, chạy C2
  POST   /api/v1/item-batches/import/preview                # (legacy) xem trước file Excel không ghi lưới Redis
  GET    /api/v1/item-batches , /api/v1/item-batches/:id
  GET    /api/v1/item-batches/rejected-stats                # ?dimension=batch|reviewer|reason — thống kê câu bị loại
  POST   /api/v1/item-batches/:id/retry-generation          # thử lại job GENERATE (trừ khi AI_BUDGET_EXCEEDED)
  POST   /api/v1/item-batches/:id/retry-checks              # thử lại kiểm tra C1/C2
  POST   /api/v1/item-batches/:id/refresh-status            # tính lại trạng thái lô theo câu con

GIAO VIỆC (ADMIN)
  POST   /api/v1/item-batches/:id/assign-preview           # reviewerIds có thứ tự; trả phân bổ và batchRevision
  POST   /api/v1/item-batches/:id/assign                   # confirmerId, firstDueAt, secondDueAt, assignments, batchRevision
  POST   /api/v1/item-batches/:id/reassign                 # fromAssigneeId, toAssigneeId, reason; chỉ DRAFT
  POST   /api/v1/item-batches/:id/reassign-confirmer       # toConfirmerId, reason; audit REASSIGN_CONFIRMER + review_notice_outbox
  POST   /api/v1/item-batches/:id/cancel-pending           # reason; hủy DRAFT/FIRST_APPROVED, audit CANCEL_PENDING cấp lô
  PATCH  /api/v1/item-batches/:id/deadlines                # firstDueAt, secondDueAt, reason; UPDATE_DUE_DATE cấp lô

KIỂM TRA VÀ IMPORT CUỐI (ADMIN)
  POST   /api/v1/item-batches/:id/final-check              # chạy C3
  GET    /api/v1/item-batches/:id/final-check              # báo cáo C3 mới nhất và stale
  POST   /api/v1/item-batches/:id/items/:itemId/flag-decision # decision IMPORT hoặc REJECT; REJECT cần comment
  POST   /api/v1/item-batches/:id/import                   # import câu đủ điều kiện, hỗ trợ từng phần (PARTIALLY_IMPORTED/DONE)

GV DUYỆT CÂU (UCGV14–15 — chỉ @Roles(TEACHER), Đăng phụ trách)
  GET    /api/v1/teacher/tasks/reviews[/:batchId]          # danh sách việc / câu A theo lô
  PATCH  /api/v1/teacher/items/:id                         # A sửa DRAFT (firstReview.originalSnapshot giữ bản gốc)
  POST   /api/v1/teacher/items/:id/approve                 # comment tùy chọn
  POST   /api/v1/teacher/items/:id/reject                  # comment bắt buộc sau trim
  GET    /api/v1/teacher/tasks/confirms[/:batchId]         # danh sách việc / câu B theo lô
  POST   /api/v1/teacher/items/:id/confirm                 # comment tùy chọn
  POST   /api/v1/teacher/items/:id/remove                  # comment bắt buộc sau trim
  POST   /api/v1/teacher/tasks/confirms/:batchId/confirm-all # một transaction, audit CONFIRM_ALL cấp lô

REPORTING
  GET    /api/v1/reports/class-distribution  # ?examRoundId= (TEACHER, ADMIN; distinct: ['studentId'] hồ sơ mới nhất mỗi SV)
  GET    /api/v1/reports/distribution        # Alias của /api/v1/reports/class-distribution (TEACHER, ADMIN)
  GET    /api/v1/reports/error-patterns      # ?examRoundId= (TEACHER, ADMIN; distinct: ['studentId'])
  GET    /api/v1/reports/exam-rounds         # Danh sách kỳ thi cho bộ lọc báo cáo (TEACHER, ADMIN)
  GET    /api/v1/reports/export-csv          # ?examRoundId= Xuất CSV hồ sơ mới nhất mỗi SV (PRE_A1 -> 'Pre-A1', chống CSV injection)
  GET    /api/v1/reports/overview            # ?examRoundId= (ADMIN) — F-29; chỉ số định nghĩa ở 9b.19 [đề xuất]

IMPORT TÀI KHOẢN SV/GV (ADMIN) — lưới tạm, khóa theo (adminId, kind)  [đề xuất]
  POST   /api/v1/users/import/upload?kind=STUDENT|TEACHER   # multipart "file"; gộp vào lưới
  GET    /api/v1/users/import/grid?kind=
  DELETE /api/v1/users/import/grid/:rowKey?kind=
  DELETE /api/v1/users/import/grid
  POST   /api/v1/users/import/save?kind=     # 202 {total}; chạy nền, tất cả hoặc không có gì
  GET    /api/v1/users/import/save-status?kind=   # {status: NONE|PROCESSING|DONE|FAILED, total, processed, created?, queued?, error?{code, conflicts[]}}  [đề xuất]
  GET    /api/v1/users/import/template?kind=      # tải file mẫu .xlsx (SV hoặc GV)  [đề xuất]
  # upload trả {grid[], rejected[{row, code, reason}], existing[{row, field, value}], added, ignoredDuplicates}

QUẢN LÝ TÀI KHOẢN (ADMIN)  [đề xuất]
  GET    /api/v1/students , /api/v1/teachers # tìm theo MSSV/email, phân trang
  POST   /api/v1/students , /api/v1/teachers          # tạo từng người: SV {studentCode,fullName,email}; GV {teacherCode,fullName,email}; trùng => 409
  PATCH  /api/v1/students/:id , /api/v1/teachers/:id   # {fullName,email}
  POST   /api/v1/users/:id/lock | unlock | resend-temporary-password   # dùng chung SV và GV; Admin không tự khóa mình (BR-19)
  PATCH  /api/v1/users/:id/role              # {role} nâng/thu hồi Admin

KỲ THI  [đề xuất]
  POST/GET  /api/v1/exam-rounds ; GET/PATCH /api/v1/exam-rounds/:id     # ADMIN
  POST   /api/v1/exam-rounds/:id/publish | close                        # ADMIN
  POST   /api/v1/exam-rounds/:id/participants/import/upload             # ADMIN, lưới tạm
  GET    /api/v1/exam-rounds/:id/participants/import/template           # ADMIN, tải mẫu Excel
  GET    /api/v1/exam-rounds/:id/participants/import/grid
  DELETE /api/v1/exam-rounds/:id/participants/import/grid[/:studentId]
  POST   /api/v1/exam-rounds/:id/participants/import/save
  GET    /api/v1/exam-rounds/:id/participants                           # theo dõi dự thi (UCADM17)
  POST   /api/v1/exam-rounds/:id/participants                           # ADMIN: thêm lẻ thí sinh theo {studentCode, note?} khi kỳ chưa CLOSED (DEF-028)
  POST   /api/v1/exam-rounds/:id/participants/bulk                      # ADMIN: thêm một hoặc nhiều thí sinh theo {studentCodes[], note?} (1..200 MSSV, partial success) khi kỳ chưa CLOSED (16/12)
  DELETE /api/v1/exam-rounds/:id/participants/:studentId                # gỡ SV khi kỳ chưa CLOSED
  GET    /api/v1/exam-rounds/:id/participants/export                    # ?format=csv|xlsx&status=&q=&studentIds=  xuất kết quả dự thi (ADMIN, đề xuất 18/10/2026)
  GET    /api/v1/exam-rounds/mine                                       # STUDENT: kỳ tôi thuộc + trạng thái hiệu lực
```

Hợp đồng API phía trên đã được đồng bộ với `backend/openapi.json` trên `develop` sau các đợt merge Wave 2–3 (`Q-01`..`Q-06`) và `DEF-028`. Ghi chú `POST /api/v1/auth/refresh` & `POST /api/v1/auth/logout` thuộc phạm vi Khóa luận `[KL]` (`Q-04` PA-A) và `GET /api/v1/explanations/items/:itemId` đã xóa vĩnh viễn (`Q-01` PA-B).

---

## XI. STACK CÔNG NGHỆ

| **Layer** | **Technology** | **Ghi chú** |
| --- | --- | --- |
| Backend | NestJS (TypeScript) | Modular, DI, Clean Architecture |
| Frontend | Next.js (React/TypeScript) | SSR |
| Database | PostgreSQL | Source of Truth — item bank, sessions, responses |
| Cache | Redis | L1 cache cho CAT session (không phải source of truth) |
| AI | Gateway lai qua endpoint tương thích OpenAI: Gemini cho sinh câu + giải thích + embedding T3, Groq cho G5; **G5 và T3 fail-closed** (thiếu/lỗi ⇒ 503, không fallback sang Gemini, giữ G5 độc lập với model sinh câu); LiteLLM chỉ dùng khi `LITELLM_BASE_URL` được cấu hình tường minh (`D-03`); timeout sinh/G5 90 s, giải thích 30 s, embedding 60 s, retry ở tầng job `item_batch_jobs` | Sinh câu hỏi + giải thích cùng lúc (Item Generation), Explainer, G5 hai lượt độc lập; trạng thái pilot / chưa kiểm chứng runtime (`DECISIONS_LOG:207–215`) |
| IRT (runtime) | TypeScript tự implement (Phương án A) | EAP trên lưới đều 41 điểm θ ∈ [−4, +4], bước 0.2 (tổng đều trên lưới (Riemann), mọi điểm cùng trọng số) |
| IRT (calibration) | py-irt hoặc catR | Chạy offline, expose REST endpoint |
| Infra | Docker + Docker Compose + Cloudflare Tunnel (`cloudflared`, Staging) / Nginx (Prod [KL]) | Staging triển khai HTTPS qua Cloudflare Tunnel; Nginx giữ làm kiến trúc tham chiếu Production/Khóa luận |
| Async | PostgreSQL Queue (`item_batch_jobs` có lease) + Outbox (`review_notice_outbox`) + `InProcessMailQueue` (TL) / BullMQ [KL] | TL (`DG-05`): sinh/kiểm lô dùng `item_batch_jobs`; gửi email SMTP retry dùng `InProcessMailQueue`; thông báo đổi B dùng `review_notice_outbox`; nhắc hạn duyệt quét 08:00 GMT+7; ghi phản hồi thi theo Dual-Write đồng bộ PostgreSQL + Redis cache. BullMQ (async write & push Profile EduZ) thuộc phạm vi [KL] |
| Embedding (T3) | `gemini-embedding-001@768` (mặc định pilot) | Trạng thái pilot / chưa kiểm chứng runtime; vector lưu item_embeddings (Float[]), cosine tính trong ứng dụng |
| Lọc trùng T2 | PostgreSQL pg_trgm (GIN) | Đã có migration `20261126120400_enable_pg_trgm`; kiểm chứng `migrate deploy` Wave 0C |

---

## XII. LỘ TRÌNH THỰC HIỆN — ĐÃ ĐIỀU CHỈNH

### Tiểu Luận (~12 tuần / 2 người)

| **Tuần** | **Người 1 (P1)** | **Người 2 (P2)** |
| --- | --- | --- |
| 1–2 | DB schema + NestJS project setup | Tìm & đánh giá nguồn câu hỏi độ khó chuẩn (CEFR-graded/IRT-calibrated) + AI Question Generation pipeline |
| 3–4 | Item Bank CRUD API | Auth module (JWT + Adapter Pattern) |
| 4 | *(cùng)* Item Bank Bootstrap: 250 câu + GV validate |  |
| 5–6 | CAT Engine: Rasch + 41-pt EAP + b-matching | Test Session: Dual-write Redis + PostgreSQL |
| 7 | CAT Integration test + unit test EAP | Import & gán b_i từ nguồn độ khó chuẩn vào Item Bank; xử lý fallback CEFR anchor |
| 8 | Language Profile v1: calculation + JSON | AI Tutor Explainer (Gemini) |
| 9–10 | Frontend: Giao diện làm bài thi | Validate độ khó đã gán (đối chiếu CEFR anchor, GV Ngoại ngữ review chéo); hoàn thiện fallback cho item thiếu độ khó chuẩn |
| 10 | Profile API Endpoint + Swagger | Frontend: Student Result Dashboard + Radar |
| 11 | Activate item bank đã gán độ khó chuẩn; smoke test toàn hệ thống | Báo cáo thống kê (Teacher) cơ bản + Dockerize |
| 12 | *(cùng)* Demo + Viết báo cáo |  |

### Khóa Luận (~12 tuần tiếp)

| **Tuần** | **Nội dung** |
| --- | --- |
| 1–4 | AI Q.Generator (nội dung cốt lõi đã chuyển vào TL ở vòng 3, F-23 đến F-28; phần còn lại chờ chốt) + Calibration Pipeline v2 + Language Profile v2 + BullMQ |
| 5–8 | EduZ Webhook Integration thực tế + AI Writing Assessor + Item Exposure Control (F-17) |
| 9–11 | User Study: 50–100 SV (CAT vs Linear comparison) + Data Analysis cho RQ1/RQ2/RQ3 |
| 12 | Viết báo cáo KL + Defense preparation |

---

## XIII. TÍNH MỚI & CÂU HỎI NGHIÊN CỨU

| **Đóng góp** | **Loại** |
| --- | --- |
| CAT-Rasch + LLM Explainer trong một system | Kỹ thuật |
| Language Profile JSON schema chuẩn hóa, federate-able | Thiết kế hệ thống |
| Dual-write session pattern cho độ tin cậy CAT | Engineering pattern |
| CEFR A1–B1 CAT cho SV cao đẳng năm nhất Việt Nam | Ngữ cảnh ứng dụng mới |
| Item Bank bootstrap: AI-generate → Expert-validate pipeline | Phương pháp luận |

**RQ1:** CAT-Rasch có đạt độ chính xác tương đương Linear Test dài gấp đôi không?

**RQ2:** AI Explainer có cải thiện UX và self-awareness của SV về điểm yếu không?

**RQ3:** Language Profile JSON có đủ thông tin để EduZ cá nhân hóa lộ trình không?

---

## XIV. RISK REGISTER

| **#** | **Rủi ro** | **Mức** | **Giảm thiểu** |
| --- | --- | --- | --- |
| R1 | Item Bank Cold-Start | 🔴 Cao | Bootstrap từ Tuần 1; tìm & đối chiếu nguồn câu hỏi độ khó chuẩn từ Tuần 1-2 (không cần tuyển SV Pre-test) |
| R2 | Nguồn câu hỏi độ khó chuẩn không đủ/không khớp | 🟡 TB | Fallback: gán b_i theo CEFR anchor cho item thiếu dữ liệu độ khó (Mục 6.1); GV Ngoại ngữ review kỹ item fallback trước khi import thành FINAL_APPROVED |
| R3 | EAP bug trong TypeScript | 🟡 TB | Unit test riêng với case biết trước (toàn đúng, toàn sai, xen kẽ); clip θ về [-4,4], sàn SE 0.1; TL không dùng MLE fallback (chốt 11/12/2026, Mục 4.3) |
| R4 | Mất trạng thái Redis / hàng đợi nền (BullMQ [KL]) | 🟡 TB | TL: Dual-Write đồng bộ PostgreSQL + Redis cache (reconstruct từ DB nếu Redis miss), `InProcessMailQueue` retry SMTP và `item_batch_jobs` lease trên PostgreSQL; KL: bật Redis AOF persistence + BullMQ job retry 3 lần |
| R5 | Item Exposure (lộ đề) | 🟡 TB | Randomized Top-5 giảm exposure từ 100% → ~60-70% (Mục 4.4); KL: Sympson-Hetter cap cứng ≤ 30% |
| R6 | Scope creep | 🔴 Cao | TL = Vocab+Grammar CAT; KL mới mở rộng. Vòng 3 đã kéo sinh/duyệt đề AI vào TL — xem R15 |
| R7 | SV biên (Pre-A1/C1+) | 🟡 TB | Outlier Early Stop (Mục 4.5) + boundary_effect flag |
| R8 | GVHD yêu cầu "tự train model" | 🟡 TB | Runtime EAP luôn là TypeScript tự code — đáp ứng yêu cầu |
| R9 | Item DRAFT bị CAT chọn nhầm | 🔴 Cao | WHERE status='FINAL_APPROVED' trong ItemRepository (Mục 4.4) + Partial Index |
| R10 | MLE không hội tụ (toàn đúng/sai) | 🟢 Thấp | Không áp dụng ở TL: runtime chỉ dùng EAP (hữu hạn nhờ prior N(0,1)); nếu KL dùng MLE thì guard: chỉ MLE khi ≥1 đúng+1 sai, clip θ về [-4,+4] |
| R11 | SRS spec vượt trước implementation | 🔴 Cao | Phân tầng rõ ràng Must-Have TL vs Spec KL (xem Bảng cuối Mục XIV). Kiểm chứng code tương ứng mỗi mục trước khi bảo vệ. |
| R12 | Chất lượng câu hỏi khi Admin không sửa nội dung và việc duyệt phụ thuộc hai GV (thay R12 cũ "Admin tự duyệt", DC-18; nay theo DC-29, DC-40) | 🟡 TB | Duyệt hai vòng độc lập (A sửa/duyệt, B xác nhận); GV B chung của lô và không trùng GV A được phân công; AI check C1/C2/C3; `approved_by`/`approved_at` ghi Admin bấm Import, `item_review_events` truy vết; GV Ngoại ngữ review mẫu trước khi import (Mục 6.1) |
| R13 | Hệ thống đơn trường: muốn phục vụ nhiều trường phải làm lại schema (DC-19) | 🟡 TB | Đa trường là phạm vi Khóa luận; TL không giữ cột khóa tenant; ghi rõ trong Mục XVI để hội đồng không hiểu nhầm là thiếu sót |
| R14 | OTP 6 số quên mật khẩu dễ bị dò (brute force) (DC-21) | 🟡 TB | OTP lưu bản băm trong Redis, TTL 10 phút, dùng 1 lần, tối đa 5 lần nhập sai rồi hủy; rate limit (quên mật khẩu theo email, đặt lại mật khẩu theo IP; RATE_LIMITED); forgot-password luôn trả 202 |
| R15 | Phạm vi tăng: ai-question-generator (F-11) kéo từ Khóa luận vào Tiểu luận — thêm lô, giao việc, ba điểm AI check, lọc trùng T1–T3, embedding, G5 (DC-27, DC-35) | 🔴 Cao | Cập nhật COMMITMENT_BASELINE.md trước khi ký (gate G1, hết Tuần 6); thử một lô nhỏ trước khi code đầy đủ; nếu trễ thì hỏi nhóm quyết định cắt phần nào, không tự cắt; xem Q-11 |
| R16 | Chi phí và hạn mức API (sinh dư, embedding T3, G5 2 lượt, giải thích) ở trạng thái pilot chưa đo ổn định (`DECISIONS_LOG:207–215`) | 🟡 TB | Giới hạn **50 câu/lô** và trần nguyên tử **250 lượt AI/lô** trong PostgreSQL (`BATCH_BUDGET_EXCEEDED`/`AI_BUDGET_EXCEEDED`); gọi Gemini trực tiếp OpenAI-compatible (chưa bật LiteLLM dự phòng ở chế độ thử); gộp lời gọi, tầng rẻ chạy trước, smoke test thật trước khi nghiệm thu AI |
| R17 | Admin và GV B là điểm tập trung; B vắng hoặc trễ làm chậm xác nhận | 🟡 TB | Nhắc 08:00 ngày trước hạn; Admin chủ động thay B hoặc hủy tồn đọng với reason/audit, giữ lịch sử; thiết kế đích cần triển khai và kiểm thử race/thông báo |
| R18 | Bấm "Xác nhận tất cả câu còn lại" làm B bỏ qua cờ mềm và dấu "A đã sửa" (DC-33) | 🟡 TB | Ghi log hành động hàng loạt (CONFIRM_ALL); C3 kiểm lại luật cứng, trùng và G5 cho câu A sửa trước khi import; Admin quyết lỗi mềm; hiển thị số cờ còn lại trước khi xác nhận (đề xuất giao diện) |
| R19 | Khoảng irt_b hợp lệ [−4, +4] (DC-34) khác CLAUDE.md [−2.5, +1.5] và khác vùng phủ hiện tại của Item Bank; irt_b gợi ý của AI chưa hiệu chỉnh | 🟡 TB | Sửa CLAUDE.md (đề xuất tại DE_XUAT_SUA_CLAUDE_MD.md); kiểm test CAT (Q-12); câu mới calibrated = false; khoảng này là tham số cấu hình |
| R20 | Lọc trùng sai: ngưỡng T2/T3 chưa hiệu chỉnh (loại nhầm hoặc lọt); pg_trgm có thể không bật được (Q-7, Q-10) | 🟡 TB | Cờ mềm giữa hai ngưỡng, loại cứng chỉ ở ngưỡng cao; thống kê tỷ lệ loại theo tầng để hiệu chỉnh; nếu không có pg_trgm thì tính T2 trong ứng dụng |
| R21 | Bản quyền ngân hàng tham chiếu dùng làm few-shot khi phân phối lại cho SV (Q-8) | 🟡 TB | Kiểm điều khoản bộ Tuần 3 (CEFR-J, CLOTH); hỏi GVHD nếu cần; ghi nguồn từng lô |

**Bảng Must-Have TL vs Spec KL (Chốt phạm vi):**

| **Tính năng** | **Trạng thái** | **Phạm vi** |
| --- | --- | --- |
| CAT Engine (Rasch 1PL, EAP 41-pt) | Must-have | Tiểu luận |
| Item Bank + vòng đời hai vòng duyệt (FINAL_APPROVED) | Must-have | Tiểu luận |
| Randomized Top-5 b-matching | Must-have (đơn giản, 1 dòng SQL) | Tiểu luận |
| Outlier Early Stop | Must-have (vài dòng if-else) | Tiểu luận |
| Redis State Machine (state + current_item_id) | Must-have (giảm bug double-submit) | Tiểu luận |
| Language Profile JSON v1 + AI Explainer | Must-have | Tiểu luận |
| Tạo tài khoản SV/GV (từng người, import lưới tạm) + Kỳ thi + Import danh sách thi (lưới tạm) — F-18..F-20 | Must-have (v3.0) | Tiểu luận |
| Đổi/Quên mật khẩu (OTP) + mustChangePassword — F-21 | Must-have (v3.0) | Tiểu luận |
| Quản lý tài khoản SV/GV, nâng/thu hồi Admin — F-22 | Recommended (v3.0) | Tiểu luận nếu đủ thời gian |
| Sinh đề AI, import đề, AI check C1/C2/C3, giao việc, duyệt hai vòng A/B, kiểm tra và import cuối — F-23 đến F-28 (gồm T3 embedding và G5) | Must-have (v3.0 vòng 3, đề xuất) | Tiểu luận (kéo từ Khóa luận; cần cập nhật COMMITMENT_BASELINE) |
| BullMQ Async Write (và BullMQ mail/job queue) | Spec [KL] (chốt `DG-05` 09/12/2026) | Khóa luận (TL dùng Dual-Write đồng bộ PostgreSQL + Redis, `InProcessMailQueue`, `item_batch_jobs`, `review_notice_outbox`) |
| RBAC chi tiết (M2M, EduZ Service Account) | Spec | Khóa luận |
| Sympson-Hetter Exposure Control | Spec | Khóa luận |
| Multi-tenant thực sự (đa trường) | Spec | Khóa luận (v3.0: Tiểu luận chỉ đơn trường — DC-19) |
| Writing Skill Assessment | Spec | Khóa luận |
| Pre-test tự tổ chức cho ≥60 SV để Cold-Start Calibration | Loại khỏi phạm vi (v2.6) | Thay bằng sourcing nguồn câu hỏi độ khó chuẩn (Mục 6.1) — không áp dụng TL lẫn KL |

---

## XV. NON-FUNCTIONAL REQUIREMENTS (NFR)

**[IMPORTANT]** Mục này bắt buộc có trong SRS của đề tài kỹ thuật phần mềm.

### 15.1. Hiệu năng (Performance)

| **Chỉ số** | **Ngưỡng** | **Điều kiện** |
| --- | --- | --- |
| API latency — Submit response + lấy câu tiếp | < 300ms p95 | 1 user |
| API latency — EAP computation | < 50ms | In-process TypeScript |
| API latency — Lấy kết quả Profile | < 500ms p95 | Bao gồm AI recommendation |
| Throughput | 100 concurrent users | Nginx + 2 NestJS instances (mục tiêu production/KL; **staging chạy 1 instance sau Cloudflare Tunnel (`cloudflared`)** vì server 2 GB RAM dùng chung, #123) |
| Item Bank query | < 20ms | Nhờ Partial Index (status='FINAL_APPROVED') |

### 15.2. Độ tin cậy (Reliability)

| **Chỉ số** | **Ngưỡng** | **Điều kiện** |
| --- | --- | --- |
| Uptime | ≥ 99% trong giờ thi |  |
| Data durability | TL: Không mất phản hồi đã commit PostgreSQL (Sync Dual-Write); KL: Near-zero loss | TL (`DG-05`): ghi PostgreSQL đồng bộ + cập nhật Redis state cache, `item_batch_jobs` lease & `review_notice_outbox` trên PostgreSQL, `InProcessMailQueue` retry SMTP. KL (BullMQ Async): Redis AOF (`appendfsync everysec`) + job retry 3 lần |
| Session recovery | Khôi phục được phiên thi bị gián đoạn trong ≤ 7200s | Reconstruct từ PostgreSQL |
| Redis TTL | 7200s (2 giờ) |  |

**[NOTE]** **TL vs KL về độ bền dữ liệu (C-2/`DG-05`):** Trong phạm vi Tiểu luận, hệ thống sử dụng **Dual-Write đồng bộ** (ghi `session_responses` vào PostgreSQL trước/cùng cập nhật Redis state cache, sau đó mới trả HTTP 200), nên không có cửa sổ mất dữ liệu do hàng đợi bất đồng bộ; nếu Redis miss, phiên thi được reconstruct đầy đủ từ PostgreSQL. Kiến trúc **BullMQ Async Write** [KL] (trả HTTP 200 trước khi worker ghi PostgreSQL) thuộc phạm vi Khóa luận với trade-off near-zero loss (~1s theo Redis AOF `appendfsync everysec`) để đổi lấy latency thấp hơn ở tải cao.

### 15.3. Bảo mật (Security)

| **Yêu cầu** | **Triển khai** |
| --- | --- |
| Auth | JWT Bearer token (`JwtAuthGuard` + `JwtStrategy` tra DB mỗi request); đăng nhập chỉ bằng email + mật khẩu; `POST /auth/refresh`, `POST /auth/logout` và refresh token rotation thuộc `[KL]` (`Q-04` PA-A) |
| Băm mật khẩu | argon2 (Quyết định #62); mật khẩu tạm 12 ký tự từ crypto.randomInt, bắt buộc đổi lần đầu (mustChangePassword); không ghi mật khẩu vào log/tài liệu; mật khẩu mới tối thiểu 8 ký tự, gồm chữ thường, chữ hoa, chữ số và ký tự đặc biệt (chốt 09/11/2026); mật khẩu tạm 12 ký tự phải sinh đủ 4 nhóm ký tự này |
| Quên mật khẩu | OTP 6 số, lưu bản băm trong Redis TTL 10 phút, dùng 1 lần, tối đa 5 lần nhập (bộ đếm tăng nguyên tử trước khi so khớp); phản hồi forgot-password luôn 202 (không lộ email tồn tại, kể cả khi Redis/SMTP lỗi); reset-password từ chối tài khoản bị khóa |
| Rate limit | Đăng nhập: 5 lần/phút theo (IP + email) và 100 lần đăng nhập sai/10 phút theo IP (chỉ đếm lần thất bại, để không chặn nhầm phòng thi tập trung dùng chung IP); quên mật khẩu: 3 lần/giờ theo email; đặt lại mật khẩu: 20 lần/phút theo IP (mã RATE_LIMITED, 429); ngưỡng cấu hình qua env, chưa đo trên tải thật; backend cấu hình trust proxy theo số tầng reverse proxy (Quyết định #134, #135) |
| Upload import | Import tài khoản, danh sách thi và đề: chỉ .xlsx, tối đa 2 MB và 1000 dòng; chỉ đọc giá trị, bỏ công thức; xuất CSV vô hiệu hóa ô bắt đầu bằng = + - @ (chống CSV injection) |
| Gọi LLM và khóa API | Khóa API chỉ ở backend; mọi lời gọi đi qua LLM Gateway; trần lời gọi/token mỗi lô; ghi tên và phiên bản mô hình thật (TC2.3); câu chưa FINAL_APPROVED và đáp án đúng không trả về SV; mã lý do AI_REJECTED chỉ Admin xem (đề xuất) |
| HTTPS | TLS 1.2+ qua Cloudflare Tunnel (`cloudflared`) trên Staging; Nginx reverse proxy cho Production/Khóa luận [KL] |
| RBAC | Xem Mục 15.4 |
| Item protection | Câu hỏi + đáp án đúng không bao giờ trả về client trước khi nộp bài |

### 15.4. RBAC — Phân quyền API

**[IMPORTANT]** `GET /api/v1/placement-profiles/:studentCode` — ai được gọi?

| **Role** | **Quyền** | **Ghi chú** |
| --- | --- | --- |
| STUDENT | Chỉ xem Profile của chính mình (`:studentCode = 'me'` hoặc khớp `studentCode` của chính mình) | Truy cập MSSV khác hoặc không tồn tại đều trả `404` đồng nhất chống dò MSSV (QĐ #32) |
| TEACHER | Xem Profile của bất kỳ SV nào qua `:studentCode` (gọi `:studentCode = 'me'` trả `403`); xem báo cáo thống kê (lọc theo kỳ, `distinct: ['studentId']`); với lô được giao: vai A sửa/duyệt/từ chối câu của mình, vai B xác nhận/loại câu được giao cho mình; không import, không tạo lô, không ghi ngoài phạm vi được giao | GV thường chỉ xem kết quả (DC-18) ngoài việc được giao (DC-40); API câu hỏi kiểm phân công (NOT_ASSIGNED, 403); hệ thống đơn trường nên không còn phạm vi theo trường |
| ADMIN | Siêu tập của TEACHER + toàn bộ chức năng quản trị: lô câu hỏi (tạo, import, giao việc, kiểm tra, import cuối), kỳ thi, import, tài khoản SV/GV, nâng/thu hồi Admin; không sửa và không duyệt nội dung câu (DC-29); gọi `:studentCode = 'me'` trả `403` | Không thu hồi được Admin cuối cùng (BR-18); Admin đầu tiên tạo bằng seed |
| EduZ System (M2M) | Service Account với API Key riêng (`X-Eduz-API-Key`, qua `EduzApiKeyGuard` fail-closed `503`/`401` — `Q-02` PA-A) | Chỉ GET `/eduz-export`, không POST/DELETE |

```
// NestJS Guard thực tế (LanguageProfileController + ProfileAccessGuard)
@Get(':studentCode')
@UseGuards(JwtAuthGuard, ProfileAccessGuard)
async getProfile(@Req() req: any) {
  // ProfileAccessGuard kiểm tra:
  // - studentCode === 'me': chỉ cho phép STUDENT (role khác -> 403 Forbidden)
  // - Không tìm thấy studentCode -> 404 NotFound (chống dò MSSV, QĐ #32)
  // - STUDENT xem studentCode của SV khác -> 404 NotFound (QĐ #32)
  // - TEACHER / ADMIN / EDUZ_SERVICE -> cho phép truy xuất theo targetStudent.userId
}
```

**[NOTE]** v3.0: phân quyền các endpoint quản trị mới (import, kỳ thi, tài khoản, ghi câu hỏi) dùng RolesGuard dùng chung theo role; TEACHER gọi các endpoint này nhận 403. Ma trận chức năng theo role: xem Mục 9b.2. Vòng 3: endpoint chặng A và chặng B (Mục X) dùng RolesGuard (TEACHER) cộng thêm kiểm phân công đúng người (A hoặc B của câu); việc không được giao ⇒ 403 NOT_ASSIGNED.

### 15.5. Chống Race Condition API (Redis State Machine)

**[IMPORTANT]** Ngăn chặn sinh viên spam `GET /next-item` gây lỗi trạng thái hoặc double-submit đáp án. Thay vì dùng Distributed Lock (Redlock) quá cồng kềnh, hệ thống sử dụng State Machine ngay trên Redis Session.

Tại mỗi phiên thi trong Redis, duy trì trạng thái:

- state: WAITING_FOR_ANSWER hoặc READY_FOR_NEXT

- current_item_id: UUID của câu hỏi đang hiển thị.

**Quy tắc:**

1. **Gọi `GET /next-item`:**

- Nếu state == WAITING_FOR_ANSWER: Trả lại current_item_id cũ (không chạy lại CAT engine).

- Nếu state == READY_FOR_NEXT: Chạy CAT tìm câu mới, lưu vào current_item_id, đổi state thành WAITING_FOR_ANSWER.

1. **Gọi `POST /responses` (nộp đáp án):**

- Bắt buộc payload phải chứa item_id trùng khớp với current_item_id.

- Nếu hợp lệ: Đổi state thành READY_FOR_NEXT, sau đó ghi response xuống DB.

- **Phạm vi Tiểu luận (hiện hành, `DG-05`):** Ghi PostgreSQL đồng bộ trực tiếp (Dual-Write cùng cập nhật Redis state cache), rồi mới trả HTTP 200. State Machine vẫn hoạt động độc lập và đúng.

- **Phạm vi Khóa luận [KL] (BullMQ Async Write):** Đẩy job vào hàng đợi BullMQ (async), trả HTTP 200 ngay lập tức.

**Kịch bản Recovery khi Redis mất (State Machine phải được nối với Session Reconstruct):**

Khi Redis TTL hết hoặc restart, hệ thống reconstruct session từ PostgreSQL (đọc lại toàn bộ session_responses). Sau reconstruct, State Machine được khởi tạo lại theo quy tắc:

```
// SessionRepository.reconstruct()
const lastResponse = await db.query(
  `SELECT item_id FROM session_responses 
   WHERE session_id = $1 ORDER BY answered_at DESC LIMIT 1`,
  [sessionId]
);

// Quy tắc: Nếu response cuối đã ghi vào DB → response đó đã được xử lý
// → Mặc định state = READY_FOR_NEXT (sẵn sàng nhận câu tiếp theo)
// → current_item_id = null (câu cũ trước crash không còn hiệu lực)
await redis.hSet(`session:${sessionId}`, {
  state: 'READY_FOR_NEXT',
  current_item_id: '',  // Clear item cũ
  theta: reconstructedTheta,
  se: reconstructedSE,
});
// Sinh viên gọi GET /next-item → CAT engine tính câu mới từ theta hiện tại
```

**[NOTE]** Quy tắc reconstruct: "Response đã trong PostgreSQL = đã được xử lý đầy đủ". Điều này đảm bảo SV không bao giờ bị kẹt ở `WAITING_FOR_ANSWER` mãi mãi sau khi mất kết nối.

---

## XVI. PHẠM VI ĐƠN TRƯỜNG (SINGLE-TENANT) — QUYẾT ĐỊNH DC-19

**[NOTE]** Từ v3.0 hệ thống chỉ phục vụ một trường: không còn khái niệm đa trường (tenant) trong schema, API hay JSON Profile. Nội dung này thay thế thiết kế multi-tenant của v2.2 đến v2.6.

### Nội dung quyết định

Để giảm khối lượng Tiểu luận và loại bỏ phạm vi quản trị theo trường, v3.0 chốt:

1. **Bỏ dữ liệu đa trường:** xóa bảng đơn vị/trường và mọi cột khóa tenant (người dùng, kỳ thi, danh sách thi, phiên thi), kể cả composite FK/CHECK liên quan.

2. **Một cấp Admin:** ADMIN là Admin của trường, siêu tập của TEACHER; không còn quản trị viên cấp hệ thống hay cấp đơn vị, không còn lớp phạm vi theo trường (AccessScope/resolveScope); UserRole giữ 4 giá trị. Tài khoản Admin đầu tiên tạo bằng seed.

3. **JSON Profile gọn hơn:** Profile v1 không còn trường định danh trường; EduZ gọi API bằng API Key như Mục 15.4.

### Hệ quả và hướng Khóa luận

```
// v3.0: JSON Profile v1 không có trường định danh trường (tenant).
// Nếu EduZ cần phục vụ nhiều trường -> phạm vi Khóa luận, phải thiết kế lại schema.
```

Hiện tại (TL): 1 trường duy nhất. Muốn đa trường ⇒ Khóa luận, làm lại schema và phân quyền theo trường (xem rủi ro R13).

---

---

## XVII. REVISION HISTORY (Lịch sử Sửa đổi)

| **Phiên bản** | **Ngày** | **Người thực hiện** | **Nội dung thay đổi chính** |
| --- | --- | --- | --- |
| v1.0 | 09/09/2026 | Nhóm | Bản khởi tạo SRS ban đầu |
| v2.1 | 09/09/2026 | Nhóm + Team Review vòng 1 | Điều chỉnh θ₀=-0.5; đặc tả EAP 41-point; ghi chú irt_c; ceiling/floor effect; dual-write Redis+PostgreSQL; đẩy calibration lên Tuần 7-8; fallback calibration criteria |
| v2.2 | 09/09/2026 | Nhóm + Team Review vòng 2 | Thêm status/source/approved_by/approved_at vào Items schema; WHERE status='FINAL_APPROVED' tại ItemRepository (tên trạng thái đã duyệt được đổi ở v3.0 vòng 3); tái cơ cấu Mục V (Runtime vs Calibration); làm rõ θ₀ vs Prior; MLE Fallback Guard clip[-4,+4]; thêm NFR Mục XV; RBAC 4 role; giải thích thiết kế multi-tenant (đã bỏ ở v3.0, xem Mục XVI) |
| v2.3 | 09/09/2026 | Nhóm + Team Review vòng 3 | Randomized Top-5 b-matching; Outlier Early Stop; Redis State Machine chống Race Condition; BullMQ Async Write; R9/R10 vào Risk Register |
| v2.4 | 10/09/2026 | Nhóm + Nhận xét GVHD vòng 1 | Viết đầy đủ thuật toán Top-5 tại Mục 4.4 kèm bảng exposure; viết Early Stop pseudocode tại Mục 4.5; sửa NFR 15.2 thành near-zero loss; State Machine recovery spec; R5→🟡TB; thêm R11; Bảng Must-Have TL vs Spec KL |
| v2.5 | 10/09/2026 | Nhóm + Nhận xét GVHD vòng 2 | Thêm điều kiện ≥8 câu tối thiểu cho Outlier Early Stop; tách rõ "ngoài Item Bank" vs "ngoài CEFR" trong thông báo; chú thích ước lượng sơ bộ cho exposure rate; thêm BullMQ fallback note trong State Machine; dọn nhãn version khỏi thân bài vào phụ lục này |
| v2.6 | 18/09/2026 | Nhóm + Nhận xét GVHD vòng 3 | Bỏ kế hoạch Pre-test tự tổ chức cho ≥60 SV (Mục 6.1 giai đoạn 2, Mục 6.4 giai đoạn 1) — GVHD nhận xét khối lượng công việc quá lớn so với quy mô Tiểu luận; chuyển sang tìm nguồn câu hỏi đã có độ khó chuẩn hóa (CEFR-graded/IRT-calibrated) để khởi tạo b_i ban đầu; cập nhật Mục 4.2, 4.4, V, VI, IX (F-12), XII, Risk Register R1/R2 tương ứng |
| v3.0 | 13/10/2026 | Nhóm (soạn có hỗ trợ AI — cần thành viên rà soát) | Hệ thống đơn trường (bỏ đa trường, 3 role); GV thường chỉ xem kết quả, Admin làm mọi chức năng quản trị; bỏ đăng nhập ngoài (EduZ SSO thuộc Khóa luận), chỉ email + mật khẩu; thêm Kỳ thi (hạn phiên theo durationMinutes, sửa Mục 4.5); import tài khoản và danh sách thi theo lưới tạm; đổi/quên mật khẩu (OTP); khóa tài khoản is_active; DDL exam_rounds / exam_round_participants / test_sessions.exam_round_id, expires_at; F-18..F-22; mục mới IXb; API Mục X; Risk R12–R14; RBAC Mục 15.3/15.4; viết lại Mục XVI. Chi tiết: Phụ lục A |
| v3.0 (vòng 2) | 13/10/2026 | Nhóm (soạn có hỗ trợ AI — cần thành viên rà soát) | Phiên 23 (DC-24..DC-26, #99..#101): Admin tạo tài khoản SV và GV từng người hoặc import file (UCADM08 mở rộng, tạo từng người gộp UCADM09; API POST /students, POST /teachers, tham số kind); exam_rounds.duration_minutes NOT NULL DEFAULT 45; sửa mô tả EAP thành lưới đều 41 điểm [−4, +4] bước 0.2 (không phải Gaussian–Hermite; không đổi thuật toán); toàn bộ công thức chuyển sang phương trình Word gốc (OMML); xuất thêm bản Markdown SRS_TLCN_v3.0.md |
| v3.0 (vòng 3) | 14/10/2026 | Nhóm (soạn có hỗ trợ AI — cần thành viên rà soát) | Phiên 25 (DC-27 đến DC-45, #110 đến #113): luồng Admin tạo lô bằng AI hoặc import ⇒ AI check C1/C2/C3 ⇒ giao việc ⇒ GV A duyệt ⇒ gói ⇒ GV B confirm ⇒ Admin kiểm tra và import cuối; ItemStatus mới (FIRST_APPROVED, SECOND_APPROVED, FINAL_APPROVED, AI_REJECTED), ItemSource AI_GENERATED/IMPORTED; GV không import, Admin không sửa nội dung; giải thích AI sinh cùng lúc; khoảng irt_b [−4, +4]; F-23 đến F-28; Mục III (item-generation, ItemCheckService, ItemDuplicateChecker, LLM Gateway, BullMQ); DDL 6.2 và 6.2b; IXb 9b.9 đến 9b.18; API Mục X; Risk R15 đến R21; Q-7 đến Q-10 còn chờ chốt. Phần “gói” tại dòng lịch sử này bị thay thế bởi quyết định 03/11/2026 về duyệt theo từng câu (xem dòng v3.0 vòng 6 và Quyết định Q1–Q8). |
| v3.0 (vòng 4) | 16/10/2026 | Nhóm (soạn có hỗ trợ AI — cần thành viên rà soát) | Chốt đồng bộ: Item không còn source (nguồn ở item_batches.source, enum ItemBatchSource); items.batch_id NOT NULL kèm các lô seed theo bộ nguồn; ItemPackage tạo lúc giao việc (OPEN → SENT → DONE) theo thiết kế tại thời điểm đó; thông báo chỉ email nhắc việc + Hộp việc (không chuông thời gian thực); bổ sung nghiệp vụ ép gửi và xử lý câu chưa xử lý sau hạn; GV xem ngân hàng ở /teacher/item-bank (chỉ xem); mã UCADM15–17 cho kỳ thi. Mô hình package và xử lý sau hạn này đã bị thay thế bởi quyết định 03/11/2026 và Q1–Q8 ngày 25–26/11/2026; giữ dòng này làm lịch sử. |
| v3.0 (vòng 5) | 14/11/2026 | Nhóm (soạn có hỗ trợ AI — cần thành viên rà soát) | Admin Dashboard và quản lý tài khoản (Quyết định #136): thêm F-29 và mục 9b.19 (API `GET /reports/overview`, định nghĩa chỉ số); gộp thao tác khóa/mở khóa/gửi lại mật khẩu thành `/users/:id/...`; BR-05 bỏ "trạng thái chưa gửi" theo #120; BR-17/19 cấm Admin tự khóa mình, BR-19 làm rõ phiên đang làm, BR-18 ghi cơ chế tra DB mỗi request; ghi giá trị enum và nhãn hiển thị CEFR (mục 4.6). |
| v3.0 (cập nhật Q1–Q8) | 27/11/2026 | Nhóm, với hỗ trợ AI; Phương đã xác nhận là người thực hiện | Cập nhật mô hình chuẩn: GV B chung cấp ItemBatch, B không trùng GV A; bỏ package khỏi luồng hiện hành nhưng giữ lịch sử; bổ sung `POST /api/v1/sessions`; cập nhật quyền session STUDENT, hạn/nhắc 08:00 ngày trước hạn, audit đổi hạn có reason, giao lại A chỉ cho DRAFT, import một phần và trạng thái PARTIALLY_IMPORTED. Backend/frontend đang có thay đổi chưa commit; route hiện hành có phần chưa khớp thiết kế đích, chưa xác nhận production. Chi tiết và các điểm còn mở xem Q1–Q8/feature plan. |
| v3.0 (chốt nhóm 28/11) | 28/11/2026 | Đăng & Phương (tài liệu chốt `20261128_BAN_CHOT_QUYET_DINH_THONG_NHAT_NHOM.md`) | Đồng bộ 2 gói bàn giao của Phương: chốt `BR-08` (chỉ công bố khi `opensAt` tương lai, sau công bố chỉ sửa giờ) và `BR-12`/`Q-2` (đóng kỳ giữ phiên chạy tới `expires_at`); giữ `#136` hoãn `audit_logs` DB (`BR-18`) và `#120` (`BR-05`); cập nhật route thực tế `item-generation` (`/item-batches/generate`, `/item-batches/import/*`, `rejected-stats`, `retry-*`, `refresh-status`, `participants/import/template`); chuẩn hóa `ReviewAction` 12 giá trị (thêm `REASSIGN_CONFIRMER`, bỏ `EDIT`); bổ sung `item_batch_jobs`, `review_notice_outbox`, `ItemBatch.failure_reason`, `Item.generated_from_ref_ids`; ghi nhận AI pilot Gemini trực tiếp OpenAI-compatible + `gemini-embedding-001@768` + 50 câu/250 lượt (**chưa kiểm chứng runtime**). |
| v3.0 (đồng thuận 09/12) | 09/12/2026 | Phương & Đăng (đồng thuận 2 chiều `C-1` → `C-5`, `DECISIONS_LOG.md`) | Chuẩn hóa ngưỡng `cefr_confidence` theo `ConfigService` (`HIGH`: $\mathrm{SE} < 0.45$, `MEDIUM`: $0.45 \le \mathrm{SE} < 0.60$, `LOW`: $\mathrm{SE} \ge 0.60$) và khôi phục đồng bộ `lastSkillPicked`/`thetaInit`/`priorSD`/`itemsAdministered` khi Redis miss (`C-4`); chốt `DG-05` bỏ `BullMQ` khỏi phạm vi TL (dùng `InProcessMailQueue`, `item_batch_jobs`, `review_notice_outbox`, polling 08:00, Dual-Write đồng bộ; giữ `BullMQ` cho `[KL]`); cập nhật Staging HTTPS ingress qua Cloudflare Tunnel (`cloudflared`). |
| v3.0 (Wave 4 sync) | 11/12/2026 | Nhóm (đồng bộ theo `develop` sau merge Wave 2–3 & `DEF-028`) | Áp dụng `Q-01` PA-B (gỡ `GET /explanations/items/:itemId`, dùng `GET /sessions/:id/review`), `Q-02` PA-A (`EduzApiKeyGuard` fail-closed `503`/`401`), `Q-03` PA-A (`sessionStatus` và K5 `< 8` câu `ABANDONED`), `Q-04` PA-A (đánh dấu `auth/refresh`, `auth/logout` là `[KL]`), `Q-05` PA-A (chuẩn hóa JSON EduZ v1 & `cefr_estimate: null`, `PRE_A1` → `'Pre-A1'`), `Q-06` (Student/Teacher: chống dò MSSV `404`, `'me'` chỉ `STUDENT`, báo cáo `distinct: ['studentId']`, `BR-27` T2 khi sửa/duyệt) và `DEF-028` (`POST /exam-rounds/:id/participants`, DDL `roster_import_events`). |
| v3.0 (audit 11/12) | 11/12/2026 | Nhóm (soạn có hỗ trợ AI — cần thành viên rà soát) | `D-01`: guard import `DRAFT`/`FIRST_APPROVED`; `D-02`: T1 tại C3; `D-03`: G5/T3 fail-closed, gateway lai; `D-04`: 3 role tài khoản, `EDUZ_SERVICE` chỉ là actor API Key; `D-05`: khóa lưới EAP 41 điểm. |
| v3.0 (hậu kiểm audit 11/12) | 11/12/2026 | Nhóm (soạn có hỗ trợ AI — cần thành viên rà soát) | Đồng bộ quyết định `Q-06` B4/B5 (10/12) vào F-23, F-24, 6.1, 6.2b, 9b.10–9b.12: TL sinh đúng N, không sinh dư/bù thiếu/`PARTIAL`; import bắt buộc có lời giải (`EXPLANATION_REQUIRED`). Mục 4.3: TL không dùng MLE fallback, mô tả sàn SE 0.1. Mục 4.4: kỹ năng đến lượt hết câu ⇒ chuyển kỹ năng còn lại. Mục X: thêm `GET /auth/me`, ghi chú gỡ `POST /items/generate-explanation`, `GET /sessions/:id/result` chỉ STUDENT chủ phiên. Mô tả EAP là tổng đều trên lưới (Riemann) (P3); bỏ ghi chú nợ tên trạng thái ở 4.4 (M5). `.docx` đồng bộ cùng ngày (bản cũ: `_ARCHIVE_20261211/SRS_TLCN_v3.0_truoc_hau_kiem_audit_Q1-Q6.docx`). |
| v3.0 (đổi tên đề tài 12/12) | 12/12/2026 | Phương (yêu cầu trong phiên Claude Code 12/12) | Đổi tên đề tài theo phiếu đăng ký (trước: “Kiến trúc hệ thống chẩn đoán năng lực ngôn ngữ toàn diện (Placement Test) tích hợp AI tự thích ứng”); không đổi nội dung kỹ thuật. Bản cũ ở `_ARCHIVE_20261212/`. |
| v3.0 (đồng bộ pre-release 13/12) | 13/12/2026 | Nhóm | Đồng bộ tiền phát hành với `schema.prisma`, `openapi.json` và mã BE: đánh dấu `[RESERVED / KL – chưa migrate]` cho `exposure_rate`/`p_value`/`item_fit_mnsq`; bổ sung `suspected_duplicate_id` vào `item_check_results`; sửa `cefr_confidence: "high"` ở ví dụ JSON §VII; bổ sung module `health/` (`GET /health`, `GET /ready`), alias `GET /reports/distribution`, sửa `DELETE .../participants/import/grid[/:studentId]`, cập nhật mô tả `ai-explainer` giữ chỗ. |
| v3.0 (cập nhật 16/12) | 16/12/2026 | Phương (chốt trong phiên Antigravity) | Nới lỏng `BR-08` khi công bố kỳ thi nháp (`9b.5`, `BR-08`): cho phép công bố `DRAFT` khi `opensAt <= now < closesAt` (mở ngay sang `OPEN`); bổ sung `POST /api/v1/exam-rounds/:id/participants/bulk` (`F-19`, Mục `X`) thêm 1–200 MSSV theo cơ chế partial success; đã đồng bộ `.docx`, `UCADM15`/`UCADM16`, `SD_07` và tài liệu UI. |

*SRS v2.5 — 10/09/2026 | Bản nhận xét GVHD được tích hợp đầy đủ. Changelog v2.4: (1) Viết đầy đủ thuật toán Randomized Top-5 tại Mục 4.4 kèm bảng ước lượng exposure rate; (2) Viết đầy đủ Outlier Early Stop tại Mục 4.5 kèm pseudocode phát hiện deadlock; (3) Sửa NFR 15.2: "near-zero loss" thay vì "0% tuyệt đối", giải thích rõ điều kiện Redis AOF; (4) Bổ sung State Machine Recovery sau reconstruct từ PostgreSQL tại Mục 15.5; (5) Điều chỉnh Risk R5 về 🟡 TB (Randomized Top-5 giảm nhưng không triệt tiêu exposure); (6) Thêm R11 (SRS spec vượt trước implementation); (7) Bảng phân tầng Must-Have TL vs Spec KL.*

*SRS v3.0 — 14/10/2026 | Bản cập nhật theo quyết định Tuần 5 (DC-01..DC-45, Quyết định #84 đến #113 trong DECISIONS_LOG). Các nội dung dự kiến cho "v2.7" ngoài phạm vi liệt kê tại Phụ lục A chưa được đưa vào bản này.*

---

## PHỤ LỤC A. BẢNG THAY ĐỔI SRS v2.6 → v3.0

| **Mục SRS** | **Thay đổi** | **Căn cứ** |
| --- | --- | --- |
| Đầu trang | Tiêu đề v3.0, ngày 13/10/2026, changelog v3.0 | DC-12 (#91) |
| I.3 | Người dùng: 3 role STUDENT / TEACHER / ADMIN (+ EduZ máy); GV thường chỉ xem; hệ thống đơn trường | DC-18, DC-19 (#96, #97) |
| III | Module mới user-import, user-admin, exam-round, mail; bỏ Adapter Pattern đăng nhập ngoài; Redis/BullMQ/SMTP dùng thêm | DC-02, DC-03 (#85, #86) |
| IV.5 | Timeout theo durationMinutes của kỳ; expires_at lưu DB; quá hạn theo K5 | DC-20 (#93) |
| VI | Ghi chú Admin duyệt/tự duyệt câu hỏi | DC-18 (#96) |
| VII | JSON Profile v1 bỏ trường định danh trường | DC-19 (#97) |
| VIII | DDL: test_sessions (student_id UUID, exam_round_id, expires_at), users (+3 cột), exam_rounds, exam_round_participants, ràng buộc/index; khóa Redis lưới tạm và OTP | DC-07/08/10/20/22/23 |
| IX | F-01, F-02, F-09 sửa; thêm F-18 đến F-22 | DC-01, DC-05, DC-11, DC-18 |
| IXb (mới) | Nghiệp vụ Import & Kỳ thi: vai trò, luồng L0–L5, lưới tạm, máy trạng thái kỳ, BR-01..BR-19, mã lỗi, điểm mở | DC-04..DC-11, DC-21, DC-22 |
| X | API: đổi/quên/đặt lại mật khẩu, import lưới tạm, quản lý tài khoản, kỳ thi; POST /sessions nhận examRoundId | DC-21, DC-22 |
| XIV | Risk R12 (Admin tự duyệt), R13 (đơn trường), R14 (OTP dễ dò); bảng Must-have thêm F-18..F-22 | DC-18, DC-19, DC-21 |
| XV | 15.3: argon2, mật khẩu tạm, OTP, rate limit, upload; 15.4: RBAC 3 role, bỏ phạm vi theo trường | DC-19, MD-10, MD-15 |
| XVI | Viết lại: từ multi-tenant sang phạm vi đơn trường | DC-19 (#97) |
| XVII | Thêm dòng v3.0; chỉnh chú thích dòng v2.2 cho khớp | — |
| IV.3, V, IX, XI | Mô tả EAP: "Gaussian–Hermite quadrature" sửa thành lưới đều 41 điểm θ ∈ [−4, +4], bước 0.2, prior N(0,1) (tích phân số kiểu hình thang); thêm NOTE K7; công thức EAP/SE giữ nguyên, không đổi thuật toán | DC-26 (#101) |
| IV.5, VIII | exam_rounds.duration_minutes INT NOT NULL DEFAULT 45, CHECK 5..180 (bỏ nullable / "NULL = 45"); expires_at = min(startedAt + durationMinutes, closesAt) | DC-25 (#100) |
| I.3, III, IX (F-18, F-22), IXb, X | Tạo tài khoản SV và GV: từng người (form) hoặc import file (kind = STUDENT\|TEACHER; lưới tạm khóa theo adminId + kind); BR-01/02/03/05 sửa, thêm BR-20 (đề xuất); luồng L1 sửa, thêm L1b; API POST /students, POST /teachers; Mã GV lưu ở teacher_profiles.teacher_code (có sẵn) | DC-24 (#99) |
| IV, mọi công thức | Công thức chuyển từ văn bản thô (cú pháp LaTeX trong dấu đô-la) sang phương trình Word gốc OMML (m:oMathPara / m:oMath); bản Markdown SRS_TLCN_v3.0.md giữ công thức dạng LaTeX đặt trong cặp dấu đô-la đơn (nội dòng) hoặc đôi (khối) | Yêu cầu vòng 2 (mục 15) |
| Đầu trang, I.3 | Cập nhật 14/10/2026; changelog vòng 3; GV thường có thêm vai A/B theo lô được giao, Admin không soạn/sửa nội dung câu | DC-27, DC-29, DC-40 (#110, #111) |
| III | Thêm module item-generation, llm-gateway (đề xuất); bảng thành phần ItemGenerationService, ItemCheckService (3 checkpoint), ItemDuplicateChecker, ReviewDistributionService, DeadlineReminderService, LLM Gateway; BullMQ dùng cho sinh/kiểm lô; reminder 08:00 ngày trước hạn hiện do quét định kỳ; ai-question-generator chuyển từ KL vào TL | DC-27, DC-30, DC-35, DC-45; Q1–Q8 |
| IV.4, 6.2, XIV R9, 15.1 | Đổi tên trạng thái đã duyệt cũ thành FINAL_APPROVED (guard CAT, Partial Index, R9, NFR); bỏ trạng thái chờ duyệt cũ; công thức và thuật toán CAT không đổi | DC-39 (#109, #112) |
| IV.5, IV.7 | NOTE khoảng irt_b [−4, +4] (cấu hình) so với mốc −2.5/+1.5 (vùng phủ hiện tại, ngưỡng Early Stop) và CLAUDE.md; việc sửa CLAUDE.md và kiểm test CAT là Q-12 | DC-34 (#107) |
| VI (6.1, 6.2, 6.2b) | DDL items: status 6 giá trị, source AI_GENERATED/IMPORTED (bỏ giá trị thủ công), thêm content_hash, batch_id; chỉ mục băm T1 và GIN pg_trgm T2; bảng mới item_batches, item_embeddings, item_check_results, item_review_events. Các bảng `item_batch_assignments`, `item_review_assignments`, `item_packages` và cột package đã thuộc thiết kế cũ, không phải schema chuẩn hiện hành sau quyết định 03/11/2026 và Q1–Q8. | DC-30, DC-32, DC-39; quyết định 03/11/2026; Q1–Q8 |
| VIII | Khóa Redis lưới tạm import đề; hàng đợi BullMQ cho sinh/kiểm lô; nhắc hạn theo mã hiện hành quét định kỳ, không dùng delayed job | DC-22, DC-27; Q1–Q8 |
| IX | F-02 viết lại; F-05 giải thích sinh cùng lúc; F-11 ghi đã kéo vào TL; thêm F-23 đến F-28 (đề xuất) | DC-27 đến DC-33, DC-31 |
| IXb | Đổi tên mục; ma trận quyền 9b.2 (thêm vai A, B); BR-07, BR-16 sửa, thêm BR-21..BR-30; 9b.9..9b.18 (vòng đời, trạng thái, tạo lô, C1/C2/C3, giao việc theo câu, hạn và nhắc, câu bị loại, ma trận quyền, luồng L-1..L-8, mã lỗi). Nội dung gói/hạn tự xử lý ở bản cũ đã bị thay thế bởi quyết định 03/11 và Q1–Q8. | DC-27..DC-45; quyết định 03/11/2026; Q1–Q8 |
| X | API nhóm lô câu hỏi, giao việc, kiểm tra/import cuối và teacher review là hợp đồng thiết kế; phần item-generation cần đối chiếu OpenAPI tích hợp trước khi khẳng định đã triển khai; thêm POST /api/v1/sessions cho STUDENT | DC-27, DC-28, DC-32; Q1–Q8 |
| III, VI, IX, IXb, X, XI, XIV, XVII | Q1–Q8: cập nhật một GV B chung cấp lô, duyệt theo câu, hạn/nhắc, audit đổi hạn, giao lại DRAFT, import một phần, quyền phiên STUDENT và POST /api/v1/sessions; giữ lịch sử package cũ với ghi chú đã bị thay thế; mô tả reminder theo mã hiện hành quét định kỳ. | Q1–Q8 ngày 25–26/11/2026; code workspace và feature plan; chưa xác nhận production/OpenAPI tích hợp |
| XIV | R6 ghi chú; R12 viết lại; thêm R15 (phạm vi), R16 (chi phí API), R17 (Admin/B tập trung), R18 (xác nhận tất cả), R19 (khoảng irt_b), R20 (lọc trùng), R21 (bản quyền); bảng Must-have thêm F-23 đến F-28 | DC-27, DC-33, DC-34, DC-35 |
| XV | 15.1 Partial Index; 15.3 thêm hàng gọi LLM và khóa API; 15.4 RBAC TEACHER/ADMIN thêm vai A/B | DC-29, DC-40 |
| XVII | Thêm dòng v3.0 (vòng 3); chỉnh chú thích dòng v2.2 | — |
| VI (6.2) | DDL items: thêm cột original_snapshot JSONB nullable (bản gốc trước khi GV A sửa lần đầu), phương án (2) của khoảng trống thiết kế ghi nhận 01/11/2026 | Tuần 7 (chờ ghi DECISIONS_LOG) |
| VI (6.2, 6.2b), IXb (9b.9–9b.18, BR-22…BR-28), IX (F-25…F-27), X, XIV (R17), XV (15.4) | Họp GVHD 03/11/2026: bỏ gói duyệt; DDL items thêm reviewer_id, confirmer_id, first_review, second_review, first_reminder_sent, second_reminder_sent, bỏ package_id và original_snapshot (nay trong first_review); bỏ ba bảng giao việc/gói; ReviewAction thêm ASSIGN, bỏ EXTEND, FORCE_SEND; API bỏ item-packages; các điểm chưa rõ đánh dấu "⚠ chờ xác nhận" | Họp GVHD 03/11/2026 |

Chưa thực hiện trong bản này: Mục XII (lộ trình) chưa cập nhật tuần cho khối lượng mới (tạo tài khoản GV, kỳ thi, lưới tạm); sơ đồ thành phần/triển khai; hấp thụ các đề xuất v2.7 ngoài phạm vi trên. Các mục đó được ghi nợ đồng bộ tài liệu ở tracking. Vòng 3 chưa thực hiện thêm: cập nhật COMMITMENT_BASELINE.md cho phạm vi tăng (Q-11); sửa CLAUDE.md theo khoảng irt_b (Q-12); đổi tên trạng thái đã duyệt cũ trong mã backend và seed; Mục XII (lộ trình) chưa cập nhật tuần cho khối lượng sinh/duyệt đề; Class Diagram, Sequence, đặc tả Use Case và màn hình từ S26 do các tài liệu khác đảm nhiệm; Q-7 đến Q-10 còn chờ chốt.
