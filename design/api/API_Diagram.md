# Sơ đồ kiến trúc API — Adaptive Placement Test

- **Ngày lập:** `2026-12-26`
- **Nguồn kiểm chứng:** `backend/openapi.json` (`88` paths / `97` operations) + `frontend/src/app/api/**` (`9` BFF route handlers) + `@Roles`/`@UseGuards` trong controller backend.
- **Quy ước ngôn ngữ:** nhãn sơ đồ giữ **tiếng Anh** khớp 100% định danh mã nguồn; phần giải thích giữ **tiếng Việt** (theo `GEMINI.md` Mục 4).
- **Tệp kèm theo:** [`API_Diagram.mmd`](API_Diagram.mmd) (Mermaid) và [`API_Architecture_Diagram.png`](API_Architecture_Diagram.png) (`2400×1500` px).

## 1. Tổng quan kiến trúc

```mermaid
flowchart LR
  classDef browser fill:#e3f2fd,stroke:#1565c0,color:#0d47a1
  classDef bff fill:#e8f5e9,stroke:#2e7d32,color:#1b5e20
  classDef guard fill:#fff3e0,stroke:#ef6c00,color:#e65100
  classDef s1 fill:#f3e5f5,stroke:#6a1b9a,color:#4a148c
  classDef s2 fill:#e0f7fa,stroke:#00838f,color:#006064
  classDef s3 fill:#fff8e1,stroke:#f9a825,color:#f57f17
  classDef s4 fill:#fce4ec,stroke:#c2185b,color:#880e4f
  classDef s5 fill:#e8eaf6,stroke:#3949ab,color:#1a237e
  classDef s6 fill:#eceff1,stroke:#546e7a,color:#263238

  Browser["Browser — Next.js App Router (5 route groups, 43 pages)"]:::browser

  subgraph BFF["Next.js BFF — 9 route handlers (frontend/src/app/api/**)"]
    BFF_AUTH["/api/auth/* — 6 routes<br/>POST login · logout · change-password<br/>POST forgot-password · reset-password<br/>GET session-expired"]:::bff
    BFF_HEALTH["/api/health* — 2 routes<br/>GET /api/health<br/>GET /api/health/live"]:::bff
    BFF_PROXY["/api/proxy/[...path] — 1 route<br/>ALL methods → /api/v1/*"]:::bff
  end

  subgraph GUARDS["NestJS Global Guards"]
    G1["JwtAuthGuard"]:::guard
    G2["RolesGuard"]:::guard
    G3["ThrottlerGuard / AuthThrottlerGuard"]:::guard
    G4["EduZApiKeyGuard"]:::guard
    G5["ProfileAccessGuard"]:::guard
  end

  subgraph BACKEND["NestJS Backend — 88 paths / 97 operations (backend/openapi.json)"]
    subgraph S1["Auth & Account — 22 ops"]
      S1_Auth["Auth — 5 ops"]
      S1_UserAdmin["UserAdmin — 6 ops"]
      S1_AccountActions["AccountActions — 4 ops"]
      S1_UserImport["UserImport — 7 ops"]
    end
    subgraph S2["Exam Round & Roster — 19 ops"]
      S2_ExamRound["ExamRound — 13 ops"]
      S2_RosterGrid["RosterGrid — 6 ops"]
    end
    subgraph S3["Item Bank, Generation & Review — 36 ops"]
      S3_ItemBank["ItemBank — 2 ops"]
      S3_Teacher_Item_Review["Teacher Item Review — 10 ops"]
      S3_AdminItemBatches["AdminItemBatches — 3 ops"]
      S3_AssignBatch["AssignBatch — 5 ops"]
      S3_CreateAiBatch["CreateAiBatch — 1 ops"]
      S3_FinalizeBatch["FinalizeBatch — 6 ops"]
      S3_ImportQuestionBatches["ImportQuestionBatches — 7 ops"]
      S3_RetryBatchChecks["RetryBatchChecks — 2 ops"]
    end
    subgraph S4["Test Session & CAT — 7 ops"]
      S4_TestSession["TestSession — 7 ops"]
    end
    subgraph S5["Language Profile & Reporting — 11 ops"]
      S5_LanguageProfile["LanguageProfile — 5 ops"]
      S5_Reporting["Reporting — 6 ops"]
    end
    subgraph S6["Health & EduZ M2M — 2 ops"]
      S6_Health["Health — 2 ops"]
    end
  end

  Browser --> BFF_AUTH
  Browser --> BFF_HEALTH
  Browser --> BFF_PROXY
  BFF_AUTH --> G1
  BFF_AUTH --> G3
  BFF_HEALTH --> BACKEND
  BFF_PROXY --> G1
  G1 --> G2
  G2 --> G3
  G3 --> S1
  G3 --> S2
  G3 --> S3
  G3 --> S4
  G3 --> S5
  G4 --> S5
  G5 --> S5
  BACKEND --> S6
  class S1 s1
  class S2 s2
  class S3 s3
  class S4 s4
  class S5 s5
  class S6 s6
```

### Luồng chính

1. **Browser** (Next.js App Router, 5 route groups `(auth)`, `(student)`, `(exam)`, `(teacher)`, `(admin)`) gọi các route BFF nội bộ thay vì gọi trực tiếp backend.
2. **Next.js BFF** gồm `9` route handlers: `6` route `/api/auth/*` (đăng nhập/đăng xuất/đổi mật khẩu/quên mật khẩu/đặt lại mật khẩu/hết phiên), `2` route `/api/health*` và `1` route proxy `/api/proxy/[...path]` chuyển tiếp mọi phương thức tới backend `/api/v1/*`.
3. **NestJS Global Guards** xử lý xác thực/phân quyền: `JwtAuthGuard`, `RolesGuard`, `ThrottlerGuard`/`AuthThrottlerGuard`, `EduZApiKeyGuard` (M2M) và `ProfileAccessGuard` (chủ hồ sơ/ADMIN/TEACHER/EDUZ_SERVICE).
4. **Backend** chia thành 5 phân hệ nghiệp vụ + Health/EduZ M2M, tổng cộng `18` controller và `97` operations trên `88` paths.

### Phân bổ operations theo phân hệ

| Mã | Phân hệ (EN) | Phân hệ (VI) | Controllers | Số operations |
|---|---|---|---|---:|---|
| `S1` | Auth & Account | Xác thực & tài khoản | 4 | **22** |
| `S2` | Exam Round & Roster | Kỳ thi & danh sách thí sinh | 2 | **19** |
| `S3` | Item Bank, Generation & Review | Ngân hàng câu hỏi & sinh/duyệt AI | 8 | **36** |
| `S4` | Test Session & CAT | CAT & phiên thi | 1 | **7** |
| `S5` | Language Profile & Reporting | Kết quả, hồ sơ & báo cáo | 2 | **11** |
| `S6` | Health & EduZ M2M | Health & tích hợp EduZ | 1 | **2** |
| | **Tổng** | | **18** | **97** |

### BFF routes (9 route handlers)

| # | Route | Method | Tệp | Vai trò |
|---:|---|---|---|---|
| 1 | `/api/auth/login` | `POST` | `src/app/api/auth/login/route.ts` | Đăng nhập, set cookie token |
| 2 | `/api/auth/logout` | `POST` | `src/app/api/auth/logout/route.ts` | Xóa cookie token (204) |
| 3 | `/api/auth/change-password` | `POST` | `src/app/api/auth/change-password/route.ts` | Đổi mật khẩu |
| 4 | `/api/auth/forgot-password` | `POST` | `src/app/api/auth/forgot-password/route.ts` | Yêu cầu OTP quên mật khẩu |
| 5 | `/api/auth/reset-password` | `POST` | `src/app/api/auth/reset-password/route.ts` | Đặt lại mật khẩu bằng OTP |
| 6 | `/api/auth/session-expired` | `GET` | `src/app/api/auth/session-expired/route.ts` | Xóa cookie và chuyển hướng `/login?reason=expired` |
| 7 | `/api/health` | `GET` | `src/app/api/health/route.ts` | Health check BFF |
| 8 | `/api/health/live` | `GET` | `src/app/api/health/live/route.ts` | Liveness check cho Docker HEALTHCHECK |
| 9 | `/api/proxy/[...path]` | `ALL` | `src/app/api/proxy/[...path]/route.ts` | Proxy có kiểm soát tới backend `/api/v1/*` |

## 2. Danh mục đầy đủ 97 operations (theo controller)

> Cột **Auth / Roles** tổng hợp từ `security` trong `openapi.json` và decorator `@Roles`/`@UseGuards` trong controller backend. Cột **Tóm tắt** diễn giải từ `operationId`/`summary` của OpenAPI.

### S1 — Auth & Account (Xác thực & tài khoản) — 22 operations

#### `Auth` — 5 operations

| # | Method | Path | Auth / Roles | Tóm tắt |
|---:|---|---|---|---|
| 1 | `POST` | `/api/v1/auth/login` | Public (AuthThrottlerGuard) | Đăng nhập |
| 2 | `GET` | `/api/v1/auth/me` | JWT (any role) | Lấy hồ sơ người dùng hiện tại |
| 3 | `POST` | `/api/v1/auth/change-password` | JWT (any role) | Đổi mật khẩu |
| 4 | `POST` | `/api/v1/auth/forgot-password` | Public (AuthThrottlerGuard) | Yêu cầu OTP quên mật khẩu |
| 5 | `POST` | `/api/v1/auth/reset-password` | Public (AuthThrottlerGuard) | Đặt lại mật khẩu bằng OTP |

#### `UserAdmin` — 6 operations

| # | Method | Path | Auth / Roles | Tóm tắt |
|---:|---|---|---|---|
| 1 | `GET` | `/api/v1/students` | ADMIN | Danh sách sinh viên |
| 2 | `POST` | `/api/v1/students` | ADMIN | Tạo tài khoản sinh viên |
| 3 | `PATCH` | `/api/v1/students/{id}` | ADMIN | Cập nhật tài khoản sinh viên |
| 4 | `GET` | `/api/v1/teachers` | ADMIN | Danh sách giảng viên |
| 5 | `POST` | `/api/v1/teachers` | ADMIN | Tạo tài khoản giảng viên |
| 6 | `PATCH` | `/api/v1/teachers/{id}` | ADMIN | Cập nhật tài khoản giảng viên |

#### `AccountActions` — 4 operations

| # | Method | Path | Auth / Roles | Tóm tắt |
|---:|---|---|---|---|
| 1 | `POST` | `/api/v1/users/{id}/lock` | ADMIN | Khóa tài khoản |
| 2 | `POST` | `/api/v1/users/{id}/unlock` | ADMIN | Mở khóa tài khoản |
| 3 | `POST` | `/api/v1/users/{id}/resend-temporary-password` | ADMIN | Gửi lại mật khẩu tạm thời |
| 4 | `PATCH` | `/api/v1/users/{id}/role` | ADMIN | Đổi vai trò tài khoản |

#### `UserImport` — 7 operations

| # | Method | Path | Auth / Roles | Tóm tắt |
|---:|---|---|---|---|
| 1 | `POST` | `/api/v1/users/import/upload` | ADMIN | Tải file tài khoản lên lưới tạm |
| 2 | `GET` | `/api/v1/users/import/grid` | ADMIN | Xem lưới tài khoản tạm |
| 3 | `DELETE` | `/api/v1/users/import/grid` | ADMIN | Xóa toàn bộ lưới tài khoản tạm |
| 4 | `DELETE` | `/api/v1/users/import/grid/{rowKey}` | ADMIN | Xóa một dòng trong lưới tài khoản |
| 5 | `POST` | `/api/v1/users/import/save` | ADMIN | Lưu tài khoản từ lưới |
| 6 | `GET` | `/api/v1/users/import/save-status` | ADMIN | Trạng thái tác vụ nhập tài khoản |
| 7 | `GET` | `/api/v1/users/import/template` | ADMIN | Tải file mẫu tài khoản |

### S2 — Exam Round & Roster (Kỳ thi & danh sách thí sinh) — 19 operations

#### `ExamRound` — 13 operations

| # | Method | Path | Auth / Roles | Tóm tắt |
|---:|---|---|---|---|
| 1 | `GET` | `/api/v1/exam-rounds` | ADMIN | Danh sách kỳ thi |
| 2 | `POST` | `/api/v1/exam-rounds` | ADMIN | Tạo kỳ thi |
| 3 | `PATCH` | `/api/v1/exam-rounds/{id}` | ADMIN | Cập nhật kỳ thi |
| 4 | `GET` | `/api/v1/exam-rounds/{id}` | STUDENT, ADMIN | Chi tiết kỳ thi |
| 5 | `POST` | `/api/v1/exam-rounds/{id}/publish` | ADMIN | Phát hành kỳ thi |
| 6 | `POST` | `/api/v1/exam-rounds/{id}/close` | ADMIN | Đóng kỳ thi |
| 7 | `GET` | `/api/v1/exam-rounds/mine` | STUDENT | Kỳ thi của sinh viên |
| 8 | `GET` | `/api/v1/exam-rounds/{id}/participants` | ADMIN | Danh sách thí sinh của kỳ thi |
| 9 | `POST` | `/api/v1/exam-rounds/{id}/participants` | ADMIN | Thêm một thí sinh |
| 10 | `POST` | `/api/v1/exam-rounds/{id}/participants/bulk` | ADMIN | Thêm nhiều thí sinh |
| 11 | `DELETE` | `/api/v1/exam-rounds/{id}/participants/{studentId}` | ADMIN | Xóa thí sinh khỏi kỳ thi |
| 12 | `GET` | `/api/v1/exam-rounds/{id}/participants/export` | ADMIN | Xuất danh sách thí sinh (CSV/XLSX) |
| 13 | `GET` | `/api/v1/exam-rounds/{id}/session/current` | STUDENT | Phiên thi hiện tại của kỳ thi |

#### `RosterGrid` — 6 operations

| # | Method | Path | Auth / Roles | Tóm tắt |
|---:|---|---|---|---|
| 1 | `POST` | `/api/v1/exam-rounds/{roundId}/participants/import/upload` | ADMIN | Tải file danh sách thí sinh lên lưới tạm |
| 2 | `POST` | `/api/v1/exam-rounds/{roundId}/participants/import/save` | ADMIN | Lưu danh sách thí sinh từ lưới |
| 3 | `GET` | `/api/v1/exam-rounds/{roundId}/participants/import/template` | ADMIN | Tải file mẫu danh sách thí sinh |
| 4 | `GET` | `/api/v1/exam-rounds/{roundId}/participants/import/grid` | ADMIN | Xem lưới danh sách thí sinh tạm |
| 5 | `DELETE` | `/api/v1/exam-rounds/{roundId}/participants/import/grid` | ADMIN | Xóa toàn bộ lưới thí sinh tạm |
| 6 | `DELETE` | `/api/v1/exam-rounds/{roundId}/participants/import/grid/{studentId}` | ADMIN | Xóa một thí sinh khỏi lưới tạm |

### S3 — Item Bank, Generation & Review (Ngân hàng câu hỏi & sinh/duyệt AI) — 36 operations

#### `ItemBank` — 2 operations

| # | Method | Path | Auth / Roles | Tóm tắt |
|---:|---|---|---|---|
| 1 | `GET` | `/api/v1/items` | TEACHER, ADMIN | Danh sách câu hỏi trong ngân hàng |
| 2 | `GET` | `/api/v1/items/{id}` | TEACHER, ADMIN | Chi tiết câu hỏi |

#### `Teacher Item Review` — 10 operations

| # | Method | Path | Auth / Roles | Tóm tắt |
|---:|---|---|---|---|
| 1 | `GET` | `/api/v1/teacher/tasks/reviews` | TEACHER | Danh sách lô cần duyệt (GV vai A) |
| 2 | `GET` | `/api/v1/teacher/tasks/reviews/{batchId}` | TEACHER | Câu hỏi cần duyệt trong lô (vai A) |
| 3 | `GET` | `/api/v1/teacher/tasks/confirms` | TEACHER | Danh sách lô cần xác nhận (GV vai B) |
| 4 | `GET` | `/api/v1/teacher/tasks/confirms/{batchId}` | TEACHER | Câu hỏi cần xác nhận trong lô (vai B) |
| 5 | `POST` | `/api/v1/teacher/tasks/confirms/{batchId}/confirm-all` | TEACHER | Xác nhận tất cả câu còn lại |
| 6 | `PATCH` | `/api/v1/teacher/items/{id}` | TEACHER | Chỉnh sửa câu hỏi DRAFT được giao |
| 7 | `POST` | `/api/v1/teacher/items/{id}/approve` | TEACHER | Duyệt câu hỏi (FIRST_APPROVED) |
| 8 | `POST` | `/api/v1/teacher/items/{id}/reject` | TEACHER | Từ chối câu hỏi (REJECTED) |
| 9 | `POST` | `/api/v1/teacher/items/{id}/confirm` | TEACHER | Xác nhận câu hỏi (SECOND_APPROVED) |
| 10 | `POST` | `/api/v1/teacher/items/{id}/remove` | TEACHER | Loại bỏ câu hỏi (REJECTED) |

#### `AdminItemBatches` — 3 operations

| # | Method | Path | Auth / Roles | Tóm tắt |
|---:|---|---|---|---|
| 1 | `GET` | `/api/v1/item-batches` | ADMIN | Danh sách lô câu hỏi (phân trang/lọc) |
| 2 | `GET` | `/api/v1/item-batches/rejected-stats` | ADMIN | Thống kê câu bị từ chối |
| 3 | `GET` | `/api/v1/item-batches/{id}` | ADMIN | Chi tiết lô câu hỏi |

#### `AssignBatch` — 5 operations

| # | Method | Path | Auth / Roles | Tóm tắt |
|---:|---|---|---|---|
| 1 | `POST` | `/api/v1/item-batches/{id}/reassign-confirmer` | ADMIN | Đổi giảng viên xác nhận (vai B) |
| 2 | `POST` | `/api/v1/item-batches/{id}/assign-preview` | ADMIN | Xem trước phân công giảng viên |
| 3 | `PATCH` | `/api/v1/item-batches/{id}/deadlines` | ADMIN | Cập nhật hạn duyệt A/B |
| 4 | `POST` | `/api/v1/item-batches/{id}/assign` | ADMIN | Phân công lô cho giảng viên |
| 5 | `POST` | `/api/v1/item-batches/{id}/reassign` | ADMIN | Phân công lại lô câu hỏi |

#### `CreateAiBatch` — 1 operations

| # | Method | Path | Auth / Roles | Tóm tắt |
|---:|---|---|---|---|
| 1 | `POST` | `/api/v1/item-batches/generate` | ADMIN | Tạo lô sinh câu hỏi AI |

#### `FinalizeBatch` — 6 operations

| # | Method | Path | Auth / Roles | Tóm tắt |
|---:|---|---|---|---|
| 1 | `POST` | `/api/v1/item-batches/{id}/cancel-pending` | ADMIN | Hủy các câu đang chờ xử lý |
| 2 | `POST` | `/api/v1/item-batches/{id}/refresh-status` | ADMIN | Làm mới trạng thái lô |
| 3 | `POST` | `/api/v1/item-batches/{id}/final-check` | ADMIN | Chạy kiểm tra cuối lô |
| 4 | `GET` | `/api/v1/item-batches/{id}/final-check` | ADMIN | Báo cáo kiểm tra cuối lô |
| 5 | `POST` | `/api/v1/item-batches/{id}/items/{itemId}/flag-decision` | ADMIN | Quyết định cờ câu hỏi |
| 6 | `POST` | `/api/v1/item-batches/{id}/import` | ADMIN | Nhập lô câu hỏi vào ngân hàng |

#### `ImportQuestionBatches` — 7 operations

| # | Method | Path | Auth / Roles | Tóm tắt |
|---:|---|---|---|---|
| 1 | `GET` | `/api/v1/item-batches/import/template` | ADMIN | Tải file mẫu nhập câu hỏi |
| 2 | `POST` | `/api/v1/item-batches/import/upload` | ADMIN | Tải file câu hỏi lên lưới tạm |
| 3 | `GET` | `/api/v1/item-batches/import/grid` | ADMIN | Xem lưới câu hỏi tạm |
| 4 | `DELETE` | `/api/v1/item-batches/import/grid` | ADMIN | Xóa toàn bộ lưới tạm |
| 5 | `DELETE` | `/api/v1/item-batches/import/grid/{rowKey}` | ADMIN | Xóa một dòng trong lưới tạm |
| 6 | `POST` | `/api/v1/item-batches/import/preview` | ADMIN | Xem trước file câu hỏi |
| 7 | `POST` | `/api/v1/item-batches/import/save` | ADMIN | Lưu lô câu hỏi từ lưới |

#### `RetryBatchChecks` — 2 operations

| # | Method | Path | Auth / Roles | Tóm tắt |
|---:|---|---|---|---|
| 1 | `POST` | `/api/v1/item-batches/{id}/retry-generation` | ADMIN | Thử lại sinh câu hỏi AI |
| 2 | `POST` | `/api/v1/item-batches/{id}/retry-checks` | ADMIN | Thử lại kiểm tra câu hỏi |

### S4 — Test Session & CAT (CAT & phiên thi) — 7 operations

#### `TestSession` — 7 operations

| # | Method | Path | Auth / Roles | Tóm tắt |
|---:|---|---|---|---|
| 1 | `POST` | `/api/v1/sessions` | STUDENT | Bắt đầu phiên thi |
| 2 | `GET` | `/api/v1/sessions/active` | STUDENT | Phiên thi đang hoạt động |
| 3 | `GET` | `/api/v1/sessions/{id}/next-item` | STUDENT | Lấy câu hỏi tiếp theo (CAT) |
| 4 | `POST` | `/api/v1/sessions/{id}/responses` | STUDENT | Nộp câu trả lời |
| 5 | `GET` | `/api/v1/sessions/{id}/resume` | STUDENT | Khôi phục phiên thi |
| 6 | `GET` | `/api/v1/sessions/{id}/result` | STUDENT | Kết quả phiên thi |
| 7 | `GET` | `/api/v1/sessions/{id}/review` | STUDENT | Xem lại bài làm |

### S5 — Language Profile & Reporting (Kết quả, hồ sơ & báo cáo) — 11 operations

#### `LanguageProfile` — 5 operations

| # | Method | Path | Auth / Roles | Tóm tắt |
|---:|---|---|---|---|
| 1 | `GET` | `/api/v1/placement-profiles/{studentCode}` | JWT + ProfileAccessGuard (ADMIN/TEACHER any; STUDENT own) | Hồ sơ năng lực sinh viên |
| 2 | `GET` | `/api/v1/placement-profiles/{studentCode}/history` | JWT + ProfileAccessGuard (ADMIN/TEACHER any; STUDENT own) | Lịch sử kết quả của sinh viên |
| 3 | `GET` | `/api/v1/placement-profiles/{studentCode}/pdf` | JWT + ProfileAccessGuard (ADMIN/TEACHER any; STUDENT own) | Xuất phiếu hồ sơ năng lực PDF A4 |
| 4 | `POST` | `/api/v1/placement-profiles/{studentCode}/advice` | JWT + ProfileAccessGuard (ADMIN/TEACHER any; STUDENT own) | Gửi tư vấn học thuật qua email |
| 5 | `GET` | `/api/v1/placement-profiles/{studentCode}/eduz-export` | EduZApiKey (M2M) + ProfileAccessGuard | Xuất LanguageProfile JSON v1 cho EduZ (M2M) |

#### `Reporting` — 6 operations

| # | Method | Path | Auth / Roles | Tóm tắt |
|---:|---|---|---|---|
| 1 | `GET` | `/api/v1/reports/overview` | ADMIN | Tổng quan hệ thống |
| 2 | `GET` | `/api/v1/reports/class-distribution` | TEACHER, ADMIN | Phân bố CEFR theo lớp (alias class-distribution) |
| 3 | `GET` | `/api/v1/reports/distribution` | TEACHER, ADMIN | Phân bố CEFR theo lớp (alias distribution) |
| 4 | `GET` | `/api/v1/reports/error-patterns` | TEACHER, ADMIN | Mẫu lỗi theo lớp |
| 5 | `GET` | `/api/v1/reports/exam-rounds` | TEACHER, ADMIN | Danh sách kỳ thi có báo cáo |
| 6 | `GET` | `/api/v1/reports/export-csv` | TEACHER, ADMIN | Xuất báo cáo CSV |

### S6 — Health & EduZ M2M (Health & tích hợp EduZ) — 2 operations

#### `Health` — 2 operations

| # | Method | Path | Auth / Roles | Tóm tắt |
|---:|---|---|---|---|
| 1 | `GET` | `/api/v1/health` | Public | Health check tổng quát |
| 2 | `GET` | `/api/v1/ready` | Public | Readiness check (DB + Redis) |

## 3. Kiểm chứng số liệu

- `backend/openapi.json`: **88 paths**, **97 operations**, **18 tags/controllers**.
- `frontend/src/app/api/**/route.ts`: **9 route handlers** (`6` auth + `2` health + `1` proxy).
- Tổng operations theo phân hệ: `22 + 19 + 36 + 7 + 11 + 2 = 97`.
- Không có operation nào bị bỏ sót hoặc thêm ngoài `openapi.json`; bảng được sinh trực tiếp từ `openapi.json`.
