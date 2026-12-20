# MÔ TẢ SƠ ĐỒ LỚP (CLASS DIAGRAM) — HỆ THỐNG PLACEMENT TEST THÍCH ỨNG

> **Thiết kế đã chốt nhóm (28/11/2026):** Đã đồng bộ theo `decisions/20261128_BAN_CHOT_QUYET_DINH_THONG_NHAT_NHOM.md`, `schema.prisma` và 19 migrations trên `develop`/`backend`:
> - `ReviewAction` chuẩn hóa **12 giá trị** (bổ sung `REASSIGN_CONFIRMER` và `CANCEL_PENDING`; bỏ `EDIT`, `EXTEND`, `FORCE_SEND`).
> - `ItemBatch` bổ sung `failureReason`, `aiCallCount`, `aiCallLimit` (`250`), `importOperationId`, `importGroupId`, `importPart`.
> - Bổ sung bảng/lớp **`ItemBatchJob`** (hàng đợi PostgreSQL có lease cho `GENERATE`/`CHECK`) và **`ReviewNoticeOutbox`** (`review_notice_outbox` — transactional outbox cho thông báo đổi GV B, có `leaseToken`, `leaseUntil`, `lastError`, `sentAt`, trạng thái `DEAD`), cùng `Item.generatedFromRefIds`. `batchRevision` tính SHA-256 động theo canonical JSON, không thêm cột DB.
> - Bảng nhật ký lần lưu roster (`RosterImportEvent` / `roster_import_events`) đã được hợp nhất vào `schema.prisma`, `ClassDiagram.puml/.mmd` và đồng bộ với `backend/prisma/schema.prisma` (`11/12/2026`).
> - Đồng bộ Wave 4 (`11/12/2026`): cập nhật theo các quyết định đã chốt & merge trên `develop` (`C-2`/`DG-05`, `C-4`, `Q-01`..`Q-06`, `DEF-028`): `CEFRConfidence.HIGH` (`SE < 0.45`), `MEDIUM` (`0.45 <= SE < 0.60`), `LOW` (`SE >= 0.60`), fallback `priorSD = 1.0`; `TestSession` trả `sessionStatus` (`ABANDONED` khi quá hạn `< 8` câu); `Explanation` chỉ truy xuất sau thi qua `GET /sessions/:id/review` (gỡ `/explanations/items/:itemId`); `LanguageProfile.exportForEduZ()` xuất `cefrEstimate = null` theo từng kỹ năng và `PRE_A1` → `'Pre-A1'`.

> **Phiên bản:** Tuần 7 (2026-10-26). Mô tả bản Class Diagram **gọn** `TLCN.drawio.xml` (3 trang: Tổng thể, Core CAT/Testing, Item Authoring/Review) và ảnh xem trước `TLCN-Trang-1.png`…`TLCN-Trang-3.png`.
> Bản mô tả cũ (47 lớp, theo `Trang-1` một trang) và sơ đồ cũ đã chuyển vào `_ARCHIVE_20261026/design/class/`.
> Ảnh PNG (`TLCN-Trang-1.png`…`TLCN-Trang-3.png`) đã được xuất trực tiếp từ `draw.io` CLI (`scale = 2`) sau khi chuẩn hóa bố cục và đường nối ngày 20/12/2026.
> Cập nhật 27/10: giữ lại `Item.irtA = 1.0`, `TestMetadata` (4 trường) và method của Admin/Teacher; xem `DECISIONS_LOG` #132. Đánh giá `schema.prisma`: `Tuan7/DANH_GIA_PRISMA_SAU_CHINH_LUOC_DO.md`.
> Bản gọn **không vẽ** một số cột vẫn tồn tại trong DB/`schema.prisma`: `User.isActive/mustChangePassword/createdAt`, `Item.contentHash/timesUsed/calibrated/irtC`, `Item.firstReminderSent/secondReminderSent`, `ItemBatch.createdAt/createdById/skill/cefrTarget/requestedCount`, và các bảng lưu trữ `ExamRoundParticipant`, `ItemEmbedding`.
> Cập nhật 03/11: theo họp với GVHD, bỏ `ItemPackage`/`PackageStatus`, duyệt trực tiếp theo từng câu (`Item.firstReview`, `Item.secondReview`), `ExamRound ◆ TestSession` là Composition; chi tiết ở `20261103_QUYET_DINH_THAY_DOI_THIET_KE_CLASS_DIAGRAM.md` và `DECISIONS_LOG`. Bảng `ItemBatchAssignment`, `ItemReviewAssignment` cũng bỏ khỏi schema.
> Lý do từng chỗ sửa: `Tuan7/PHAN_TICH_DANH_GIA_CLASS_DIAGRAM_GON.md`. Quyết định: `DECISIONS_LOG` #128–#131.

## Lịch sử phiên bản

| Ngày | Thay đổi |
|---|---|
| 2026-09 → 2026-10-24 | Bản mô tả 47 lớp theo `Trang-1` (lưu ở `_ARCHIVE_20261026/design/class/`) |
| 2026-10-26 | Thay bằng bản gọn 3 trang và bảng mô tả theo từng lược đồ |
| 2026-10-27 | Thêm lại `irtA`, `TestMetadata`, method Admin/Teacher; bỏ `ItemBatch.createdAt`; thêm Mục 8–12 (quy tắc nghiệp vụ, đối chiếu `schema.prisma`, dữ liệu minh họa, module, tệp sinh tự động); sinh lại `ClassDiagram.puml/.mmd`; `schema.prisma` thêm khóa ngoại `ItemReviewEvent.packageId` |
| 2026-11-02 | Đăng xếp lại vị trí và đường nối trên draw.io, bỏ ký hiệu `?` (dùng `{nullable}`); thêm `Item.originalSnapshot` và `TestSession.responses`; `schema.prisma` thêm `Item.originalSnapshot`; sinh lại `ClassDiagram.puml/.mmd`; ảnh PNG dựng lại bằng script |
| 2026-11-03 | Theo họp GVHD: bỏ `ItemPackage`, `PackageStatus`; thêm `Item.reviewerId/confirmerId` (cột khóa ngoại) và `Item.firstReview/secondReview` (JSON, kiểu `FirstReviewDetail`/`SecondReviewDetail`); `originalSnapshot` chuyển vào `FirstReviewDetail`; `ReviewAction` bỏ `EXTEND`/`FORCE_SEND`, thêm `ASSIGN`; `Teacher` có `reviewItem`/`confirmItem`, bỏ `submitPackage`; `ExamRound ◆ TestSession` (Composition); `schema.prisma` bỏ ba model giao việc/gói; sinh lại `ClassDiagram.puml/.mmd` |
| 2026-11-27 | Theo quyết định Q1–Q8: nguồn GV B duy nhất là `ItemBatch.confirmerId` (không còn `Item.confirmerId` trong mô hình chuẩn); `ItemBatchStatus` thêm `PARTIALLY_IMPORTED`; `ReviewAction` có `UPDATE_DUE_DATE`; audit batch bắt buộc `batchId`, `actorId`, `itemId` nullable cho CONFIRM_ALL/UPDATE_DUE_DATE. DDL thực tế được đối chiếu theo `backend/prisma/schema.prisma`, chưa xác nhận migration ở production. |
| 2026-11-27 (bổ sung) | Đồng bộ theo `20261127_BO_SUNG_Q1_Q8_VONG_DOI_LO_VA_API.md`: thêm `ReviewAction.CANCEL_PENDING`; audit cấp lô (`itemId = null`) cho `CONFIRM_ALL`, `UPDATE_DUE_DATE`, `CANCEL_PENDING` và `REASSIGN` (đổi GV B); comment bắt buộc sau trim khi A `REJECT`, B `REMOVE`, Admin soft-reject hoặc `cancel-pending`; C3/import chặn khi còn `DRAFT`/`FIRST_APPROVED` (quá hạn không tự mở C3); `PARTIALLY_IMPORTED`/`DONE`/`FAILED` theo trạng thái kết thúc và lỗi; `batchRevision` và transactional outbox là thiết kế đích chưa có migration ở backend. |
| 2026-11-28 | Chốt nhóm (`20261128_BAN_CHOT_QUYET_DINH_THONG_NHAT_NHOM.md`): `ReviewAction` chốt 12 giá trị (thêm `REASSIGN_CONFIRMER` cho đổi GV B cấp lô, bỏ `EDIT` vì đã có `originalSnapshot`); `ItemBatch` thêm `failureReason`, `aiCallCount/aiCallLimit`, `importOperationId`, `importGroupId/importPart`; bổ sung `ItemBatchJob`, `ReviewNoticeOutbox` (có lease/lastError/sentAt/DEAD) và `Item.generatedFromRefIds`; `schema.prisma` khớp 100% nhánh `chore/sync-prisma-schema-q1-q8` (sau bổ sung migration #19 `roster_import_events` thành 19 migrations). |
| 2026-12-11 | Đồng bộ Wave 4 (`develop`): bổ sung `RosterImportEvent` (và quan hệ từ `ExamRound`, `User`) vào `schema.prisma`, `ClassDiagram.puml/.mmd` và tài liệu mô tả; cập nhật `TestSession` (`sessionStatus`, luật K5 `< 8` câu `ABANDONED`), `CATEngine` (`SE < 0.45`, `CEFRConfidence.MEDIUM < 0.60`, `priorSD = 1.0`, phục hồi `lastSkillPicked`), `LanguageProfile.exportForEduZ()` (`cefrEstimate: null`, `PRE_A1` → `'Pre-A1'`) và `Explanation` (xóa endpoint `/explanations/items/:itemId` theo `Q-01` PA-B). |
| 2026-12-11 (audit) | Đồng bộ sau audit (`D-01`..`D-05`): làm rõ `UserRole` chỉ 3 role tài khoản, `EDUZ_SERVICE` là actor API Key (giữ enum DB, chặn tạo user); lưới EAP 41 điểm là hằng số bất biến, không cấu hình qua env (`CATEngine.computeEAP`); C3 bắt buộc T1 trên nội dung hiện tại; import cuối chặn khi còn câu `DRAFT`/`FIRST_APPROVED`. Không đổi `schema.prisma`/sơ đồ lớp. |
| 2026-12-20 | Chuẩn hóa đồng nhất 3 trang `TLCN.drawio.xml`, `TLCN-Trang-1..3.png`, `ClassDiagram.puml` và `ClassDiagram.mmd`: bỏ 2 dây nối phụ từ `RosterImportEvent` và `ReviewNoticeOutbox` về `User` (giữ khóa ngoại qua thuộc tính `adminId`/`recipientId` nhất quán với `ItemReviewEvent.actorId`), chuẩn hóa quan hệ `RosterImportEvent 0..* — logs — 1 ExamRound`, đồng nhất quy ước UML (Association không mũi tên có bội số 2 đầu, Composition hình thoi đen + mũi tên mở), chuẩn hóa bội số Trang 1 khớp `schema.prisma` và nới rộng khoảng cách bố cục Trang 2–3 để không có đường nối cắt qua lớp. |

---
# BẢNG MÔ TẢ 3 CLASS DIAGRAM (bản đề xuất đã rút gọn — Tuần 7)

> Mô tả bản `TLCN_ClassDiagram_Gon_Chuan_DeXuat.drawio.xml` (ảnh `TLCN_ClassDiagram_DeXuat_trang1/2/3.png`). **Chưa chốt** nên nằm ở `Tuan7/`, chưa thay bản chuẩn trong `docs-repo/`.
> Nguồn nghĩa: SRS v3.0, `schema.prisma`, `Mo_ta_So_do_Lop_ClassDiagram.md`, CLAUDE.md. Chỗ nào **tôi suy ra từ tên/ngữ cảnh** mà chưa đối chiếu được văn bản gốc thì ghi *(suy ra)*.
> Cách đọc: `-` thuộc tính, `+` phương thức, `/x` thuộc tính **suy ra** (tính khi cần, không lưu), `{nullable}` có thể rỗng (null; UML không có ký hiệu `?`, nên chỉ đánh dấu `{nullable}` ở một số thuộc tính, các chỗ còn lại ghi trong cột Ý nghĩa), `◆` composition (bộ phận chết theo toàn thể), `▷` kế thừa, `→` association/phụ thuộc.

---

## 0. Ba lược đồ này là gì, khác nhau thế nào

| | Trang 1 — "Tổng thể" | Trang 2 — `Core_CAT_Testing_Domain` | Trang 3 — `Item_Authoring_Review_Workflow` |
|---|---|---|---|
| Loại | Class Diagram mức **toàn hệ thống** (miền nghiệp vụ) | Class Diagram **miền thi thích ứng** | Class Diagram **miền soạn–duyệt câu hỏi** |
| Thể hiện | Mọi lớp chính của TL trên một trang, để thấy hai miền nối nhau ở lớp `Item` | Sinh viên thi trong kỳ thi → phiên thi → chọn câu, ước lượng năng lực (CAT-Rasch) → hồ sơ năng lực | Câu hỏi được tạo theo **lô**, AI kiểm, giao GV duyệt hai chặng, Admin import cuối → mới được dùng để thi |
| Dành cho | Giới thiệu, báo cáo | Giải thích thuật toán CAT, phiên thi, hồ sơ xuất cho EduZ | Giải thích quy trình sinh–duyệt đề (F-23…F-28) |
| Số lớp / enum | 23 / 14 *(đồng bộ trên `TLCN.drawio.xml` và `ClassDiagram.puml/.mmd`: 25 lớp nếu tính `FirstReviewDetail`/`SecondReviewDetail` vẽ ở Trang 3)* | 18 / 8 | 11 / 6 |

**Hai miền gặp nhau ở `Item`**: miền soạn–duyệt *sản xuất* câu hỏi; miền thi *tiêu thụ* câu hỏi, và chỉ lấy câu `FINAL_APPROVED`.

Ba trang là ba lát cắt của **cùng một mô hình**: lớp trùng tên (Item, TestSession…) là cùng một lớp. Mô tả chi tiết ở mục 1–3 dùng chung, mục 4–6 nói riêng từng trang (lớp nào nằm ở đâu, quan hệ nào).

---

## 1. Từ điển lớp — nhóm Người dùng và Kỳ thi

### 1.1 `User` `<<abstract>>` — người dùng hệ thống
Lớp cha của mọi tài khoản (hệ thống đơn trường, 3 role). Không tạo trực tiếp.

| Thuộc tính | Ý nghĩa |
|---|---|
| `id: UUID` | Mã định danh |
| `email: String` | Tên đăng nhập (đăng nhập chỉ email + mật khẩu; SSO thuộc Khóa luận) |
| `fullName: String` | Họ tên hiển thị |
| `role: UserRole` | Vai trò: `STUDENT`/`TEACHER`/`ADMIN`; quyết định quyền truy cập |

| Phương thức | Làm gì |
|---|---|
| `+ hasRole(role): boolean` | Kiểm tra tài khoản có đúng vai trò; Guard dùng để cho/chặn API |

### 1.2 `Student` (kế thừa `User`) — sinh viên
| Thuộc tính / phương thức | Ý nghĩa |
|---|---|
| `- studentCode: String` | Mã số sinh viên (duy nhất; lưu ở bảng `student_profiles`) |
| `+ getLatestProfile(): LanguageProfile` | Lấy hồ sơ năng lực của lần thi gần nhất |

### 1.3 `Teacher` (kế thừa `User`) — giảng viên
| Thuộc tính | Ý nghĩa |
|---|---|
| `- teacherCode: String` | Mã giảng viên (bảng `teacher_profiles`) |

| Phương thức | Làm gì |
|---|---|
| `+ reviewItem(item, action, comment): void` | GV A duyệt hoặc từ chối một câu được giao (`APPROVE`/`REJECT`); ghi vào `Item.firstReview` và `ItemReviewEvent` |
| `+ confirmItem(item, action, comment): void` | GV B xác nhận hoặc loại một câu được giao (`CONFIRM`/`REMOVE`); ghi vào `Item.secondReview` và `ItemReviewEvent` |

Khi Admin giao việc, giảng viên role `TEACHER` làm **GV A** (sửa, duyệt/từ chối từng câu) hoặc **GV B** (xác nhận/loại từng câu); Admin chỉ xem tiến độ/audit qua API quản trị riêng. Không còn gói: mỗi câu có một GV A (`Item.reviewerId`), còn **một GV B chung cho toàn bộ lô** nằm ở `ItemBatch.confirmerId`; B không trùng bất kỳ A nào trong lô. B thấy câu ngay sau khi A duyệt thành `FIRST_APPROVED`. giao lại A (`POST /item-batches/:id/reassign`) chỉ đổi A của câu `DRAFT` và bắt buộc `reason`; đổi B (`POST /item-batches/:id/reassign-confirmer`) bắt buộc `reason`, giữ hạn và kết quả đã duyệt, ghi 1 event `REASSIGN_CONFIRMER` cấp lô (`itemId = null`), gửi thông báo qua transactional outbox, khiến B cũ mất ngay quyền Teacher Review đối với lô còn B mới xem các câu đã qua A và chỉ xử lý `FIRST_APPROVED`. Admin có thể chủ động gọi `cancel-pending` kèm `reason` để chuyển `DRAFT`/`FIRST_APPROVED` tồn đọng sang `REJECTED` (audit `CANCEL_PENDING` cấp lô). Câu `REJECTED`/`REMOVE` là kết thúc, không giao lại và không đưa về `DRAFT`.

### 1.4 `Admin` (kế thừa `User`) — quản trị viên trường
Không có thuộc tính riêng: Admin chỉ khác ở **quyền**. Admin **không sửa nội dung câu hỏi**.

| Phương thức | Làm gì |
|---|---|
| `+ createItemBatch(src): ItemBatch` | Tạo lô câu hỏi (AI sinh hoặc import file) |
| `+ importBatch(batch): void` | Import cuối: kiểm C3 rồi chuyển các câu đã qua hai chặng duyệt sang `FINAL_APPROVED` |
| `+ createExamRound(): ExamRound` | Tạo kỳ thi |

Các việc còn lại của Admin (giao việc, giao lại, chỉnh hạn, quản lý tài khoản) chạy qua service, chưa vẽ thành method.

### 1.5 `ExamRound` — kỳ thi
Một đợt thi có cửa sổ thời gian, danh sách sinh viên được thi và thời lượng làm bài.

| Thuộc tính | Ý nghĩa |
|---|---|
| `id`, `name` | Mã và tên kỳ thi |
| `durationMinutes: int = 45` | Số phút làm bài (mặc định 45, hợp lệ 5–180) |
| `status: ExamRoundStatus` | `DRAFT` → `SCHEDULED` → `OPEN` → `CLOSED` (chuyển trạng thái kiểu lazy khi truy vấn) |
| `opensAt`, `closesAt` | Cửa sổ thời gian cho phép vào thi |

| Phương thức | Làm gì |
|---|---|
| `+ isOpen(at): boolean` | Tại thời điểm `at`, kỳ thi có đang mở không (theo trạng thái và `opensAt`/`closesAt`) |
| `+ includesStudent(id): boolean` | Sinh viên có trong danh sách thi không |
| `+ registerStudent(s): void` | Thêm sinh viên vào danh sách thi (lưu ở `exam_round_participants`: cả qua import lưới tạm có `RosterImportEvent` lẫn thêm lẻ theo MSSV `POST /exam-rounds/:id/participants`, `DEF-028`) |

### 1.5b `RosterImportEvent` — nhật ký lưu danh sách thi
Bảng lưu dấu vết idempotency (`operationId`) và kiểm toán mỗi lần Admin bấm Lưu danh sách thí sinh từ lưới tạm (cùng transaction với `ExamRoundParticipant`, `onDelete: Restrict` với `ExamRound` và `User`).

| Thuộc tính | Ý nghĩa |
|---|---|
| `operationId: UUID` | Khóa chính và khóa idempotency theo snapshot lưới |
| `roundId: UUID` | Khóa ngoại tới `ExamRound` (`onDelete: Restrict`) |
| `adminId: UUID` | Khóa ngoại tới `User` Admin thực hiện (`onDelete: Restrict`) |
| `addedCount: int` | Số thí sinh được thêm mới trong lần lưu |
| `createdAt: DateTime` | Thời điểm ghi nhận |

### 1.6 Enum
| Enum | Giá trị | Ý nghĩa |
|---|---|---|
| `UserRole` | STUDENT, TEACHER, ADMIN | Ba vai trò tài khoản (vai `EDUZ_SERVICE` chỉ là actor API Key của EduZ, không phải người dùng; enum DB `schema.prisma` vẫn giữ giá trị này để tương thích, không migration; hệ thống chặn tạo/lưu user với role này — `D-04`, 11/12/2026) |
| `ExamRoundStatus` | DRAFT, SCHEDULED, OPEN, CLOSED | Nháp → đã lên lịch → đang mở → đã đóng |

---

## 2. Từ điển lớp — nhóm Phiên thi và thuật toán thích ứng (CAT)

### 2.1 `TestSession` — phiên thi
Một lần làm bài của một sinh viên trong một kỳ thi. Dữ liệu bền vững nằm ở PostgreSQL.

| Thuộc tính | Ý nghĩa |
|---|---|
| `id` | Mã phiên |
| `student: Student` | Sinh viên làm bài |
| `examRound: ExamRound` | Kỳ thi chứa phiên (bắt buộc từ v3.0) |
| `status: SessionStatus` | `IN_PROGRESS` / `COMPLETED` / `ABANDONED` |
| `thetaFinal: float`, `seFinal: float` | Năng lực θ và sai số chuẩn SE **cuối cùng**; rỗng khi đang thi (θ đang chạy nằm ở cache) |
| `stoppingReason: StoppingReason` | Vì sao dừng; rỗng khi chưa dừng |
| `responses: List<SessionResponse>` | Các câu trả lời của phiên (trùng với đường composition tới `SessionResponse`; ở DB là quan hệ ngược, không phải cột) |
| `startedAt`, `completedAt` | Bắt đầu / kết thúc |
| `expiresAt: DateTime` | Hạn phiên = min(`startedAt` + `durationMinutes`, `closesAt`), tính một lần lúc bắt đầu |

| Phương thức | Làm gì |
|---|---|
| `+ submitAnswer(itemId, ans): SessionResponse` | Nhận câu trả lời, ghi `SessionResponse`, cập nhật θ/SE, kiểm điều kiện dừng; trả kèm `sessionStatus` (`IN_PROGRESS` / `COMPLETED` / `ABANDONED`) theo `Q-03` PA-A |
| `+ computeResult(): LanguageProfile` | Khi phiên kết thúc (`COMPLETED`): tính CEFR và dựng hồ sơ năng lực (không tạo `LanguageProfile` nếu phiên `ABANDONED`) |
| `+ terminate(reason): void` | Kết thúc phiên với lý do: đủ câu, SE đạt ngưỡng, biên ngân hàng, hoặc quá hạn (`TIMEOUT` + `>= 8` câu → `COMPLETED`; `< 8` câu → `ABANDONED`) |

### 2.2 `SessionResponse` — một câu trả lời trong phiên
| Thuộc tính | Ý nghĩa |
|---|---|
| `response: char` | Đáp án sinh viên chọn (A/B/C/D) |
| `isCorrect: boolean` | Đúng/sai (lưu để không phải chấm lại) |
| `thetaAfter`, `seAfter` | θ và SE **sau** câu này (vẽ được đường hội tụ) |
| `responseTimeMs` | Thời gian trả lời (ms) |
| `answeredAt` | Thời điểm trả lời |

### 2.3 `SessionCacheState` `<<Redis>>` — trạng thái phiên trong bộ nhớ đệm
Bản sao nóng của phiên đang thi để phản hồi nhanh và chống đua (race condition). Mất Redis thì dựng lại từ DB.

| Thuộc tính | Ý nghĩa |
|---|---|
| `state: SessionState` | `WAITING_FOR_ANSWER` (đã ra câu, chờ trả lời) / `READY_FOR_NEXT` (chờ chọn câu kế) |
| `currentItemId` | Câu đang hỏi |
| `eapState: EAPComputationState` | Trạng thái ước lượng năng lực đang dở |
| `lastSkillPicked: Skill` | Kỹ năng vừa ra, để luân phiên Vocabulary/Grammar |
| `itemsAdministered: UUID[]` | Các câu đã ra (không ra lại) |
| `lastUpdated` | Lần cập nhật cuối |
| `ttlSeconds = 7200` | Thời hạn cache 2 giờ (hạn phiên thật dựa vào `expiresAt` ở DB, không dựa TTL) |

| Phương thức | Làm gì |
|---|---|
| `+ reconstructFromDB(): void` | Dựng lại toàn bộ cache (`theta`, `se`, `lastSkillPicked`, `thetaInit`, `priorSD = 1.0`, `itemsAdministered`) từ lịch sử `SessionResponse` trong PostgreSQL khi Redis miss (`C-4`) |

### 2.4 `EAPComputationState` `<<value object>>` — trạng thái tính EAP đang dở
| Thuộc tính | Ý nghĩa |
|---|---|
| `posteriorWeights: float[41]` | Trọng số xác suất hậu nghiệm tại 41 điểm θ ∈ [−4, +4], bước 0,2 |
| `theta`, `standardError` | θ và SE hiện thời tính từ các trọng số đó |

### 2.5 `CATEngine` `<<service>>` — bộ máy thi thích ứng
Không lưu trạng thái; mọi tham số (`thetaInit = -0.5`; `seThreshold = 0.45`; `seMediumThreshold = 0.60`; `priorSD = 1.0`; tối đa 25 câu; tối thiểu 8 câu trước Early Stop; ngưỡng biên `outlierThetaMin = -2.5`, `outlierThetaMax = 1.5`) đọc từ `ConfigService` (`C-3`, `C-4`).

| Phương thức | Làm gì |
|---|---|
| `+ pickNextSkill(cache): Skill` | Chọn kỹ năng kế tiếp theo round-robin cố định |
| `+ selectNextItem(cache, pool): Item` | Lấy 5 câu `FINAL_APPROVED` có độ khó b gần θ nhất, chọn ngẫu nhiên đều 1 câu (chống lộ đề) |
| `+ computeEAP(responses[]): AbilityEstimate` | Ước lượng θ theo EAP (lưới 41 điểm, prior N(0,1)); trả θ, SE, khoảng tin cậy 95% |
| `+ checkStoppingCriterion(cache): StoppingReason` | Kiểm tra điều kiện dừng; trả lý do hoặc rỗng nếu tiếp tục |

### 2.6 `AbilityEstimate` `<<value object>>` — ước lượng năng lực
`theta` (năng lực θ), `standardError` (SE; càng nhỏ càng chắc), `confidenceInterval95: float[]` (khoảng tin cậy 95%). Do `CATEngine.computeEAP` sinh ra và được `LanguageProfile` chứa.

### 2.7 `LanguageProfile` `<<aggregate root>>` — hồ sơ năng lực
Kết quả cuối của một phiên, là dữ liệu xuất cho EduZ (JSON Profile v1).

| Thuộc tính | Ý nghĩa |
|---|---|
| `abilityEstimate` | θ, SE, khoảng tin cậy |
| `completedAt` | Thời điểm hoàn thành |
| `cefrLevel: CEFRLevel` | Trình độ CEFR suy từ θ |
| `cefrConfidence: CEFRConfidence` | Độ tin cậy của xếp loại (HIGH/MEDIUM/LOW) |
| `boundaryEffect: boolean` | `true` nếu θ nằm ngoài vùng phủ của ngân hàng câu hỏi (kết quả có thể chưa phân biệt tốt các mức biên) |
| `skillProfiles: List` | Điểm theo từng kỹ năng (`SkillProfile`) |
| `errorPatterns: List` | Các chủ đề hay sai (`ErrorPattern`) |
| `aiRecommendations: String[]` | Gợi ý học tập do AI sinh |

| Phương thức | Làm gì |
|---|---|
| `+ generateFromSession(s): void` | Dựng hồ sơ từ một phiên đã xong |
| `+ exportForEduZ(): String` | Xuất JSON Profile v1 (`$schema`, `ability_estimate`, `skill_profiles`, `error_patterns`, `test_metadata`) cho EduZ qua `GET /placement-profiles/:studentCode/eduz-export` (`EduzApiKeyGuard`: fail-closed `503`/`401`); `PRE_A1` xuất `'Pre-A1'`, `C1_PLUS` xuất `'C1+'` (`Q-02`, `Q-05`) |

### 2.8 `SkillProfile`, `ErrorPattern`, `TestMetadata` `<<value object>>`
| Lớp | Thuộc tính |
|---|---|
| `SkillProfile` | `skill` (kỹ năng); `scorePercent` (% đúng); `cefrEstimate` (nullable — luôn xuất `null` trong JSON EduZ v1 vì Rasch 1PL chỉ có một θ chung, `Q-05`/`Q-D`); `itemsAdministered` (số câu đã ra); `correctCount` (số câu đúng) |
| `TestMetadata` | `itemsAdministered` (số câu đã ra); `testDurationSeconds` (thời gian làm bài, giây); `algorithm = "CAT-Rasch-1PL"` (thuật toán ước lượng, lưới 41 điểm); `stoppingReason` (vì sao dừng: đủ 25 câu, SE < 0,45, biên ngân hàng hoặc hết giờ). Gắn vào `LanguageProfile` để EduZ biết bài thi dừng vì lý do gì. Lưu ở cột JSON `test_metadata` |
| `ErrorPattern` | `topicTag` (chủ đề, vd. past_simple); `skill`; `itemsAttempted`; `correctCount`; `accuracyRate` (= đúng/đã làm); `/severity` (mức nghiêm trọng, **suy ra** từ `accuracyRate`) |

### 2.9 Enum miền thi
| Enum | Giá trị | Ý nghĩa |
|---|---|---|
| `SessionStatus` | IN_PROGRESS, COMPLETED, ABANDONED | Đang thi / đã xong / bỏ dở (hết hạn khi < 8 câu) |
| `StoppingReason` | MAX_ITEMS_REACHED, SE_THRESHOLD, ITEM_BANK_BOUNDARY, TIMEOUT | Đủ 25 câu / SE < 0,45 / kẹt ngoài vùng phủ ngân hàng (Outlier Early Stop) / hết giờ khi đã ≥ 8 câu |
| `SessionState` | WAITING_FOR_ANSWER, READY_FOR_NEXT | Trạng thái máy trạng thái trong Redis |
| `CEFRConfidence` | HIGH, MEDIUM, LOW | Độ tin cậy kết quả (`HIGH`: $\mathrm{SE} < 0.45$; `MEDIUM`: $0.45 \le \mathrm{SE} < 0.60$; `LOW`: $\mathrm{SE} \ge 0.60$; fallback `priorSD = 1.0` — `C-4`) |
| `Skill` | VOCABULARY, GRAMMAR | Hai kỹ năng thuộc phạm vi TL |
| `CEFRLevel` | PRE_A1, A1, A2, B1, B2, C1_PLUS | Thang CEFR dùng trong hệ thống |

---

## 3. Từ điển lớp — nhóm Ngân hàng câu hỏi và Soạn–duyệt

### 3.1 `Item` — câu hỏi trắc nghiệm
Đơn vị trung tâm, nối hai miền.

| Thuộc tính | Ý nghĩa |
|---|---|
| `content`, `options: Json`, `correctAnswer: char` | Nội dung, các lựa chọn, đáp án đúng |
| `skill`, `topicTag`, `cefrTarget` | Kỹ năng, chủ đề, mức CEFR hướng tới |
| `irtB: float` | Độ khó b theo mô hình Rasch (khoảng hợp lệ −4…+4, cấu hình được) |
| `irtA: float = 1.0 {Rasch}` | Độ phân biệt a, **cố định 1,0 cho mọi câu**: đây là điều kiện để mô hình là Rasch (1PL); nếu a thay đổi theo câu thì thành 2PL. `irtC` (đoán mò) không vẽ, thuộc Khóa luận |
| `status: ItemStatus` | Vòng đời một chiều (xem 3.8); **chỉ `FINAL_APPROVED` được CAT chọn** |
| `reviewerId: UUID {nullable}` | GV A được giao duyệt câu này; rỗng khi câu chưa được giao. Ở DB là **cột khóa ngoại** `reviewer_id` (`onDelete: Restrict`: không xóa được GV đang có việc) |
| `firstReview: FirstReviewDetail {nullable}` | Kết quả vòng 1 của GV A (xem 3.4); rỗng khi chưa giao. Ở DB là cột JSON `first_review` |
| `secondReview: SecondReviewDetail {nullable}` | Kết quả vòng 2 của GV B (xem 3.4). Cột JSON `second_review` |

| Phương thức | Làm gì |
|---|---|
| `+ probability(θ): float` | Xác suất làm đúng theo Rasch: 1 / (1 + e^−(θ − b)) |
| `+ fisherInformation(θ): float` | Lượng thông tin của câu tại θ: P·(1 − P); lớn nhất khi b ≈ θ |
| `+ transitionTo(next): void` | Chuyển trạng thái duyệt, chỉ cho phép đi một chiều theo vòng đời |
| `+ isOverdue(round: int, at: DateTime): boolean` | Quá hạn ở vòng `round` (1 hoặc 2) tại thời điểm `at`: quá `dueAt` của vòng đó mà chưa có `action` |

*(Trang 3 chỉ vẽ `transitionTo` và `isOverdue`; hai phương thức Rasch chỉ ở trang 1–2 vì thuộc miền thi. Trang 1 không vẽ hai kiểu `FirstReviewDetail`/`SecondReviewDetail`, chỉ thể hiện qua thuộc tính của `Item`; hai kiểu này vẽ ở trang 3.)*

### 3.2 `Explanation` — lời giải thích
`content` (nội dung giải thích), `generatedAt` (lúc sinh). **Một lần cho mỗi câu**, dùng chung cho mọi sinh viên, sinh cùng lúc sinh câu hỏi; file import bắt buộc có lời giải (dòng thiếu bị loại `EXPLANATION_REQUIRED`); sinh bù lời giải là `[KL]` (`Q-06` B5, 10/12/2026). Không có endpoint public `GET /explanations/items/:itemId` (`Q-01` PA-B đã xóa để bảo vệ ngân hàng câu hỏi — SRS 15.3); sinh viên chỉ xem lời giải sau khi hoàn thành phiên thi qua `GET /sessions/:id/review`.

### 3.3 `ItemBatch` — lô câu hỏi
Gom câu hỏi theo nguồn để kiểm và duyệt cùng nhau. Nguồn của câu hỏi nằm ở lô, **không** nằm trên `Item`.

| Thuộc tính | Ý nghĩa |
|---|---|
| `name` (có thể rỗng) | Nhãn hiển thị (dùng cho lô seed theo bộ nguồn) |
| `source: ItemBatchSource` | `AI_GENERATED` hoặc `IMPORTED` |
| `confirmerId: UUID {nullable}` | Một GV B chung cho toàn bộ lô; được Admin chọn khi giao việc, có thể rỗng trước khi assign |
| `status: ItemBatchStatus` | Vị trí của lô trong quy trình (xem 3.8) |
| `failureReason: String {nullable}` | Mã lý do khi lô `FAILED` (ví dụ `NO_VALID_ITEMS_GENERATED`, `BATCH_BUDGET_EXCEEDED`), bổ trợ `ItemBatchJob.lastError` |
| `importOperationId`, `importGroupId`, `importPart` | Khóa idempotent lưu lô và nhóm chia nhỏ lô tối đa 50 câu trong cùng 1 lần import (`schema.prisma`, chưa vẽ trên draw.io) |
| `aiCallCount`, `aiCallLimit = 250` | Bộ đếm nguyên tử và trần 250 lượt gọi AI mỗi lô (`schema.prisma`, chưa vẽ trên draw.io) |

> Ba cột `skill`, `cefrTarget`, `requestedCount` (đều có thể rỗng) (đích và số lượng yêu cầu của lô AI sinh) **không vẽ trên lược đồ**; chúng chỉ nằm ở DB, tạo sau. Chủ đề của từng câu được biểu diễn bằng `Item.topicTag?`.

| Phương thức | Làm gì |
|---|---|
| `+ transitionTo(next): void` | Chuyển trạng thái lô hợp lệ |
| `+ canAssign(): boolean` | Lô đã qua kiểm C1/C2 và ở `READY_TO_ASSIGN` nên Admin giao việc được (kế hoạch Mục 3) |
| `+ canFinalize(): boolean` | Lô ở `READY_TO_FINALIZE`: **không còn câu `DRAFT` hoặc `FIRST_APPROVED`** (mọi câu đã kết thúc vòng 2 `SECOND_APPROVED`/`REJECTED` hoặc đã `AI_REJECTED`); câu quá hạn không tự mở C3/import — Admin phải chờ, giao lại hoặc chủ động gọi `cancel-pending` có `reason` trước khi chạy C3 |

### 3.4 `FirstReviewDetail` và `SecondReviewDetail` — kết quả hai vòng duyệt
Hai kiểu giá trị (`<<DataType>>`, Value Object), không có danh tính riêng, **thuộc về một `Item`** (Composition `0..1`) và lưu thành cột JSON của `items`. Thay cho `ItemPackage` đã bỏ (họp GVHD 03/11/2026): Admin giao **từng câu** cho GV A và GV B, mỗi vòng có hạn riêng.

**`FirstReviewDetail`** (vòng 1, GV A: biên tập, duyệt hoặc từ chối)
| Thuộc tính | Ý nghĩa |
|---|---|
| `dueAt: DateTime` | Hạn hoàn thành vòng 1 cho câu này |
| `action: ReviewAction {nullable}` | `APPROVE` hoặc `REJECT`; rỗng khi chưa duyệt |
| `reviewedAt: DateTime {nullable}` | Lúc GV A duyệt |
| `comment: String {nullable}` | Ghi chú/lý do; **bắt buộc (không rỗng sau trim)** khi A `REJECT` (`400 VALIDATION_FAILED` nếu thiếu), tùy chọn khi `APPROVE`; comment lịch sử `null` giữ nguyên |
| `originalSnapshot: Json {nullable}` | Bản gốc của câu (nội dung, lựa chọn, đáp án, giải thích) chụp trước khi GV A sửa lần đầu; rỗng nếu chưa sửa. **Ghi một lần**. Dùng dựng "bản gốc so với bản A đã sửa" cho GV B và Admin (UCGV15, C3). Trước 03/11 là thuộc tính của `Item` |

**`SecondReviewDetail`** (vòng 2, GV B: thẩm định, xác nhận hoặc loại)
| Thuộc tính | Ý nghĩa |
|---|---|
| `dueAt: DateTime` | Hạn hoàn thành vòng 2 cho câu này |
| `action: ReviewAction {nullable}` | `CONFIRM` hoặc `REMOVE`; rỗng khi chưa xác nhận |
| `confirmedAt: DateTime {nullable}` | Lúc GV B xác nhận hoặc loại |
| `comment: String {nullable}` | Nhận xét của GV B; **bắt buộc (không rỗng sau trim)** khi B `REMOVE` (`400 VALIDATION_FAILED` nếu thiếu), tùy chọn khi `CONFIRM`; comment lịch sử `null` giữ nguyên |

ID không nằm trong hai kiểu này: `Item.reviewerId` là GV A của câu, còn `ItemBatch.confirmerId` là GV B chung của lô. Mô hình chuẩn không còn `Item.confirmerId`; việc chuyển dữ liệu legacy phải theo migration riêng, không được giả định đã triển khai ở production.

### 3.5 `ItemCheckResult` — kết quả AI kiểm một câu
Một dòng cho mỗi lần kiểm một câu ở một điểm kiểm.

| Thuộc tính | Ý nghĩa |
|---|---|
| `checkpoint: CheckPoint` | Điểm kiểm: `C1` (sau khi AI sinh), `C2` (khi import file), `C3` (trước import cuối) |
| `level: CheckLevel` | `PASS` / `SOFT` (cảnh báo) / `HARD` (lỗi nặng) |
| `reasonCodes: String[]` | Mã lý do (sai đáp án, nghi trùng…) |
| `suspectedDuplicateId` | Câu nghi bị trùng (nếu lý do là trùng) |
| `checkedAt` | Lúc kiểm |

| Phương thức | Làm gì |
|---|---|
| `+ isPassed(): boolean` | Kết quả kiểm có đạt không *(suy ra từ `level`; ngưỡng chi tiết xem `KE_HOACH_SINH_VA_DUYET_DE_AI.md`)* |

### 3.6 `ItemReviewEvent` — nhật ký kiểm toán
Mỗi thao tác duyệt/giao việc để lại một dòng (truy vết, phục vụ hội đồng hỏi).

| Thuộc tính | Ý nghĩa |
|---|---|
| `batchId` | Lô liên quan |
| `itemId` | Câu liên quan (nullable); **rỗng (`null`) với sự kiện cấp lô** (`CONFIRM_ALL`, `UPDATE_DUE_DATE`, `CANCEL_PENDING` và `REASSIGN_CONFIRMER` khi đổi GV B — kèm `details` chứa itemIds/số lượng/giá trị cũ-mới/`reason`). Giao việc (`ASSIGN`) và giao lại GV A (`REASSIGN`) ghi **một dòng cho mỗi câu**, `actorId` là Admin |
| `actorId` | Người thực hiện |
| `action: ReviewAction` | Hành động |
| `createdAt` | Lúc xảy ra |

### 3.7 Enum miền soạn–duyệt
| Enum | Giá trị | Ý nghĩa |
|---|---|---|
| `ItemBatchSource` | AI_GENERATED, IMPORTED | Lô do AI sinh / import từ file |
| `ItemBatchStatus` | GENERATING / IMPORTING → CHECKING → READY_TO_ASSIGN → IN_REVIEW → READY_TO_FINALIZE → FINAL_CHECKED → PARTIALLY_IMPORTED / DONE; FAILED, PARTIAL | `PARTIALLY_IMPORTED` chỉ sau khi đã import ≥ 1 câu và còn `SECOND_APPROVED`; `DONE` khi lô có ≥ 1 item và mọi câu kết thúc (kể cả 0 câu import); lô rỗng do lỗi sinh/import là `FAILED`; `PARTIAL` là sinh chưa đủ ngân sách |
| `CheckPoint` | C1, C2, C3 | Ba điểm kiểm AI |
| `CheckLevel` | PASS, SOFT, HARD | Đạt / cảnh báo / lỗi nặng |
| `ReviewAction` | APPROVE, REJECT, CONFIRM, REMOVE, CONFIRM_ALL, IMPORT, ASSIGN, REASSIGN, REASSIGN_CONFIRMER, UPDATE_DUE_DATE, ACCEPT_FLAG, CANCEL_PENDING | Quyết định duyệt và thao tác quản trị; `CONFIRM_ALL`, `UPDATE_DUE_DATE`, `CANCEL_PENDING` và `REASSIGN_CONFIRMER` (đổi GV B) ghi audit cấp lô (`itemId = null`) |

### 3.8 `ItemStatus` — vòng đời câu hỏi
| Giá trị | Ý nghĩa |
|---|---|
| `DRAFT` | Mới tạo |
| `FIRST_APPROVED` | GV A đã duyệt |
| `SECOND_APPROVED` | GV B đã xác nhận |
| `FINAL_APPROVED` | Admin đã import cuối → **được CAT dùng** |
| `REJECTED` | Người loại |
| `AI_REJECTED` | Máy loại (lưu mã lý do ở `ItemCheckResult`) |

Đi một chiều: `DRAFT → FIRST_APPROVED → SECOND_APPROVED → FINAL_APPROVED`; `REJECTED`/`AI_REJECTED` là điểm cuối.

---

## 4. Trang 1 — Lược đồ tổng thể

**Thể hiện:** toàn bộ miền nghiệp vụ TL trên một trang: người dùng, kỳ thi, phiên thi + CAT, hồ sơ năng lực, ngân hàng câu hỏi và quy trình soạn–duyệt.
**Thực thể (đã đồng bộ `TLCN.drawio.xml` với `ClassDiagram.puml`/`.mmd` — bổ sung `RosterImportEvent`, `ItemBatchJob`, `ReviewNoticeOutbox`; còn `FirstReviewDetail`, `SecondReviewDetail` vẽ chi tiết ở Trang 3):** User, Student, Teacher, Admin, ExamRound, RosterImportEvent, TestSession, SessionResponse, SessionCacheState, EAPComputationState, CATEngine, AbilityEstimate, LanguageProfile, SkillProfile, ErrorPattern, TestMetadata, Item, Explanation, ItemCheckResult, ItemBatch, ItemBatchJob, ReviewNoticeOutbox, ItemReviewEvent. **14 enum** nằm cạnh lớp dùng chúng (không vẽ mũi tên từ lớp tới enum; kiểu thuộc tính đã cho biết).

| Quan hệ | Loại / bội số | Ý nghĩa |
|---|---|---|
| Student, Teacher, Admin ▷ User | Kế thừa | Ba loại người dùng chung thuộc tính tài khoản |
| Admin — ExamRound | Association (`1` — `create` — `0..*`) | Admin tạo/công bố/đóng kỳ thi |
| ExamRound — Student | Association (`0..*` — `join` — `0..*`) | Danh sách sinh viên được thi trong kỳ |
| RosterImportEvent — ExamRound | Association (`0..*` — `logs` — `1`) | Nhật ký kiểm toán và idempotency các lần lưu danh sách thi vào kỳ |
| ExamRound ◆ TestSession | Composition `0..*` | Một kỳ thi sở hữu các phiên thi của nó (mới tạo thì chưa có); phiên chỉ phục vụ đúng một kỳ, không chuyển sang kỳ khác. Ở DB là `onDelete: Restrict`: kỳ đã có sinh viên làm bài thì không xóa được, để giữ lịch sử thi |
| Student — TestSession | Association (`1` — `has` — `0..*`) | Sinh viên làm các phiên thi |
| TestSession ◆ SessionResponse | Composition `1..*` | Phiên gồm các câu trả lời; xoá phiên thì mất câu trả lời |
| SessionResponse — Item | Association (`0..*` — `1`) | Mỗi câu trả lời tham chiếu đúng một câu hỏi |
| TestSession — SessionCacheState | Association (`1` — `has` — `1`) | Mỗi phiên đang thi có một trạng thái cache |
| SessionCacheState ◆ EAPComputationState | Composition `1` | Cache chứa trạng thái ước lượng, không sống riêng |
| CATEngine → SessionCacheState | Phụ thuộc (Use) | Engine đọc/ghi cache; **một chiều** để không vòng |
| CATEngine → Item | Phụ thuộc (Use) | Engine chọn câu từ ngân hàng và dùng công thức Rasch của `Item` |
| LanguageProfile — TestSession | Association (`0..1` — `1`) | Hồ sơ sinh ra từ một phiên đã hoàn thành |
| LanguageProfile — Student | Association (`0..*` — `1`) | Hồ sơ thuộc về một sinh viên (lưu lịch sử theo từng lần thi; xuất EduZ qua `getLatestProfile()`) |
| LanguageProfile ◆ AbilityEstimate / TestMetadata | Composition `1` | Các khối đơn của hồ sơ |
| LanguageProfile ◆ SkillProfile / ErrorPattern | Composition `1..*` / `0..*` | Các khối danh sách kỹ năng và lỗi nổi bật của hồ sơ |
| Item ◆ Explanation | Composition `0..1` | Mỗi câu có tối đa một giải thích |
| Item ◆ ItemCheckResult | Composition `0..*` | Câu có nhiều lần kiểm (C1, C2, C3) |
| ItemBatch ◆ Item | Composition `1..*` | Mọi câu thuộc đúng một lô |
| ItemBatch ◆ ItemBatchJob | Composition `0..*` | Hàng đợi tác vụ nền (`GENERATE`/`CHECK`) gắn với vòng đời lô |
| ItemBatch ◆ ReviewNoticeOutbox | Composition `0..*` | Hộp thư Transactional Outbox gửi thông báo đổi GV B gắn với vòng đời lô |

*ItemReviewEvent không nối cạnh ở trang này (xem trang 3).*

---

## 5. Trang 2 — `Core_CAT_Testing_Domain`: miền thi thích ứng

**Thể hiện:** đường đi từ kỳ thi đến hồ sơ năng lực: Sinh viên → Kỳ thi → Phiên thi → (cache Redis + CATEngine chọn câu/ước lượng) → Câu trả lời → Hồ sơ năng lực.
**Thực thể (18 lớp):** User, Student, Teacher, Admin, ExamRound, RosterImportEvent, TestSession, SessionResponse, SessionCacheState, EAPComputationState, CATEngine, AbilityEstimate, LanguageProfile, SkillProfile, ErrorPattern, TestMetadata, Item, Explanation. **8 enum**: UserRole, ExamRoundStatus, SessionStatus, StoppingReason, SessionState, CEFRConfidence, Skill, CEFRLevel.
Trên trang này `Item` chỉ có phần phục vụ thi (`probability`, `fisherInformation`); phần duyệt ở trang 3.

| Quan hệ | Bội số | Ý nghĩa |
|---|---|---|
| Student/Teacher/Admin ▷ User | `Extends` | Kế thừa |
| RosterImportEvent — ExamRound | `0..*` — `logs` — `1` | Nhật ký kiểm toán và idempotency các lần lưu danh sách thi |
| Student — TestSession | `1` — `has` — `0..*` | Sinh viên có nhiều phiên theo thời gian |
| ExamRound ◆ TestSession | Composition `0..*` | Kỳ thi sở hữu các phiên của nó |
| ExamRound — Student | `0..*` — `join` — `0..*` | Sinh viên đăng ký thi (bảng lưu trữ `ExamRoundParticipant`) |
| TestSession ◆ SessionResponse | `1..*` | Các câu trả lời của phiên |
| SessionResponse — Item | `0..*` — `1` | Câu trả lời ứng với một câu hỏi |
| TestSession ..> SessionCacheState | `<<use>>` | Phiên dùng cache Redis |
| SessionCacheState ◆ EAPComputationState | `1` | Trạng thái ước lượng đang dở |
| CATEngine ..> AbilityEstimate | `<<compute>>` | Engine tính ra ước lượng năng lực |
| CATEngine ..> Item | `<<select>>` | Engine chọn câu kế tiếp |
| TestSession — LanguageProfile | `1` — `has` — `0..1` | Phiên xong tạo tối đa một hồ sơ |
| Student — LanguageProfile | `1` — `has` — `0..*` | Một sinh viên có nhiều hồ sơ (mỗi lần thi một hồ sơ) |
| LanguageProfile ◆ SkillProfile | `1..*` | Có điểm theo kỹ năng |
| LanguageProfile ◆ ErrorPattern | `0..*` | Có thể không có lỗi nổi bật |
| LanguageProfile ◆ TestMetadata | `1` | Thông tin bài thi đi kèm hồ sơ |
| Item ◆ Explanation | `0..1` | Giải thích của câu |

Ghi chú trên trang: `ExamRoundParticipant` là bảng lưu trữ của quan hệ N–N (có `note`, `addedAt`), không vẽ riêng; `CATEngine` không giữ trạng thái.
*Chưa vẽ cạnh `SessionCacheState`→`CATEngine`: đã bỏ để tránh phụ thuộc vòng.*

---

## 6. Trang 3 — `Item_Authoring_Review_Workflow`: soạn và duyệt câu hỏi

**Thể hiện:** vòng đời một câu hỏi từ khi sinh/import đến khi dùng được: Admin tạo **lô** (AI sinh hoặc import file) → AI kiểm C1/C2 → Admin giao việc **từng câu** cho GV A và GV B (mỗi vòng có hạn riêng) → A duyệt/sửa (ghi vào `firstReview`) → B xác nhận hoặc loại (ghi vào `secondReview`) → Admin kiểm C3 và import cuối (`FINAL_APPROVED`). Mọi thao tác ghi vào nhật ký.
**Thực thể (11 lớp):** Item, Explanation, ItemCheckResult, ItemBatch, ItemBatchJob, ReviewNoticeOutbox, FirstReviewDetail, SecondReviewDetail, ItemReviewEvent, Admin, Teacher. **6 enum**: ItemStatus, CheckPoint, CheckLevel, ItemBatchSource, ItemBatchStatus, ReviewAction.

| Quan hệ | Bội số | Ý nghĩa |
|---|---|---|
| ItemBatch ◆ Item | `1..*` | Lô gồm các câu |
| ItemBatch ◆ ItemBatchJob | `0..*` | Hàng đợi tác vụ nền (`GENERATE`/`CHECK`) của lô |
| ItemBatch ◆ ReviewNoticeOutbox | `0..*` | Hộp thư outbox gửi thông báo đổi GV B của lô |
| Item ◆ FirstReviewDetail | `0..1` | Kết quả vòng 1 (GV A) của câu |
| Item ◆ SecondReviewDetail | `0..1` | Kết quả vòng 2 (GV B) của câu |
| Item ◆ Explanation | `0..1` | Giải thích của câu |
| Item ◆ ItemCheckResult | `0..*` | Các lần AI kiểm của câu |
| Item — ItemReviewEvent | `0..1` — `logs` — `0..*` | Lịch sử thao tác trên câu / lô (`itemId` nullable) |
| Admin — ItemBatch | `1` — `creates` — `0..*` | Admin tạo lô (AI sinh hoặc import) |
| Teacher — Item | `1` — `reviews / confirms` — `0..*` | Giảng viên duyệt (GV A) hoặc xác nhận (GV B) câu được giao |

Ghi chú trên trang: `ItemEmbedding` (vector lọc trùng) và hai cột cờ nhắc hạn `firstReminderSent`, `secondReminderSent` của `Item` chỉ có ở schema, không vẽ ở đây vì là chi tiết lưu trữ.

**Vai trò theo quy trình** (để đọc cạnh «creates»/«reviews»): Admin tạo lô, giao việc, kiểm C3, import cuối, **không sửa nội dung câu**. GV A sửa nội dung/đáp án/giải thích, duyệt hoặc từ chối câu được giao. GV B xác nhận hoặc loại câu được giao, **không sửa**, không trả về A. GV không import đề.

---

## 7. Hai điểm cần lưu ý khi dùng bảng này

1. **Đây là mô tả bản đề xuất rút gọn**, khác bản mô tả hiện hành `Mo_ta_So_do_Lop_ClassDiagram.md` ở chỗ: bỏ `ErrorSeverity`, hằng số trong `CATEngine`, thuộc tính danh sách của Admin/Teacher, một số trường KL và trường kiểm toán (`createdAt` của `User`/`ItemBatch`...). Đã **giữ lại** `Item.irtA = 1.0`, `TestMetadata` và 2–3 method của Admin/Teacher theo yêu cầu 27/10. Nếu nhóm không chấp nhận bản đề xuất thì bảng này cần chỉnh lại.
2. `canAssign`, `canFinalize` đã đối chiếu với `KE_HOACH_SINH_VA_DUYET_DE_AI.md` (Mục 2.3, DC-44); `canSend` và DC-42 (gửi gói) không còn áp dụng sau quyết định 03/11. Riêng `ItemCheckResult.isPassed()` vẫn là *suy ra*: kế hoạch chỉ nêu ba mức PASS/SOFT/HARD, chưa đọc được quy tắc "đạt" chính xác (SOFT có tính đạt không); cần xác nhận trước khi đưa vào báo cáo.


---

## 8. Quy tắc nghiệp vụ gắn với từng lớp

Các quy tắc dưới đây lấy từ SRS v3.0, `CLAUDE.md` và kế hoạch sinh đề; lược đồ không vẽ được chúng nên ghi ở đây để đọc cạnh bảng thuộc tính.

| Lớp | Quy tắc | Nguồn |
|---|---|---|
| `User` | Đăng nhập chỉ bằng email + mật khẩu (SSO thuộc Khóa luận). Mật khẩu tạm 12 ký tự, bắt buộc đổi ở lần đăng nhập đầu. Hệ thống đơn trường, không có `Institution` | SRS Mục III, DC-19 |
| `Admin` | Có toàn bộ quyền của `TEACHER` thông qua phân quyền (không phải kế thừa lớp). **Không sửa nội dung câu và không gõ câu bằng form**. Không thu hồi được Admin cuối cùng. Admin đầu tiên tạo bằng script cài đặt | CLAUDE.md, DC-29 |
| `Teacher` | Chỉ làm GV A hoặc GV B khi Admin giao việc; Admin không làm GV A/B (danh sách chọn chỉ lấy role `TEACHER`). GV không import đề | #120 |
| `ExamRound` | `durationMinutes` mặc định 45, hợp lệ 5–180; `opensAt` < `closesAt`; trạng thái chuyển **lazy** (tính khi truy cập): `DRAFT` → `SCHEDULED` → `OPEN` → `CLOSED` | SRS, DC-07…DC-10 |
| `TestSession` | Thuộc sở hữu của `ExamRound` (Composition; DB dùng `Restrict`, không xóa kỳ đã có phiên). `expiresAt = min(startedAt + durationMinutes, closesAt)`, tính **một lần** lúc bắt đầu phiên. Hết hạn: từ 8 câu trở lên thì `COMPLETED` + `TIMEOUT` (tạo `LanguageProfile`), ít hơn thì `ABANDONED` (không tạo `LanguageProfile`); phản hồi trả kèm `sessionStatus` (`Q-03` PA-A). Mỗi sinh viên chỉ có một phiên đang chạy (mã lỗi `SESSION_IN_PROGRESS`). Sinh viên phải nằm trong danh sách của kỳ thi | DC-20, #122, `Q-03` |
| `RosterImportEvent` | Ghi nhận mỗi lần Lưu lưới danh sách thi kèm khóa idempotency `operationId`, `roundId` (`onDelete: Restrict`), `adminId` (`onDelete: Restrict`) và `addedCount` | Quyết định 28/11 |
| `CATEngine` | Không giữ trạng thái. Tham số **đọc từ `ConfigService`, không hardcode**: `thetaInit = -0.5`; `seThreshold = 0.45`; `seMediumThreshold = 0.60`; `priorSD = 1.0`; tối đa 25 câu; tối thiểu 8 câu trước khi Early Stop có hiệu lực (`outlierThetaMin = -2.5`, `outlierThetaMax = 1.5`, `ΔSE < 0.01` trong 3 câu liên tiếp); lưới EAP 41 điểm trên [−4, +4] bước 0,2; prior N(0, 1). Thứ tự dừng: SE → đủ câu → Early Stop → hết hạn | CLAUDE.md, SRS 4.x, `C-3`/`C-4` |
| `Item` | Chỉ `FINAL_APPROVED` được CAT chọn, **lọc ở tầng Repository**. `irtA` cố định 1,0 (Rasch). `irtB` nằm trong [−4, +4]. Mọi câu thuộc đúng một `ItemBatch` (`batchId` bắt buộc). Câu `FINAL_APPROVED` cấm sửa. Vòng đời một chiều, không quay lại | SRS 6.x, #64, DC-34 |
| `ItemBatch` | Trạng thái đi một chiều `GENERATING`/`IMPORTING` → `CHECKING` → `READY_TO_ASSIGN` → `IN_REVIEW` → `READY_TO_FINALIZE` (không còn `DRAFT`/`FIRST_APPROVED`) → `FINAL_CHECKED` → `PARTIALLY_IMPORTED` (sau khi import ≥ 1 câu và còn `SECOND_APPROVED`) / `DONE` (≥ 1 câu, mọi câu kết thúc); nhánh lỗi `FAILED` (gồm lô rỗng do lỗi sinh/import, lưu `failureReason`), `PARTIAL`. Lô seed là lô `IMPORTED`/`DONE` | KE_HOACH_SINH_VA_DUYET_DE_AI, quyết định 27–28/11 |
| `FirstReviewDetail` / `SecondReviewDetail` | Mỗi vòng có hạn `dueAt` riêng. `originalSnapshot` ghi một lần, không sửa lại. Comment bắt buộc sau trim khi `REJECT` / `REMOVE`, tùy chọn khi `APPROVE` / `CONFIRM`. GV B không trả câu về A. Giao việc theo từng câu (không còn gói), 1 GV B chung tại `ItemBatch.confirmerId` | Họp GVHD 03/11/2026, quyết định 27/11 |
| `ItemReviewEvent` | Chỉ ghi thêm, không sửa hay xóa. Sự kiện cấp lô (`CONFIRM_ALL`, `UPDATE_DUE_DATE`, `CANCEL_PENDING`, `REASSIGN_CONFIRMER` đổi B) có `itemId = null` và lưu `details Json?`; `ASSIGN`/`REASSIGN` (đổi A) ghi một dòng cho mỗi câu (không ghi `EDIT`) | SRS 6.2b, quyết định 27–28/11 |
| `ItemBatchJob` / `ReviewNoticeOutbox` | `ItemBatchJob` chạy hàng đợi PostgreSQL có lease (`GENERATE`/`CHECK`) và `lastError`. `ReviewNoticeOutbox` phục vụ transactional outbox Đợt 1 cho thông báo đổi GV B (lease `leaseToken`/`leaseUntil`, `lastError`, `sentAt`, trạng thái `DEAD`) | Quyết định 27–28/11, `schema.prisma` |
| `LanguageProfile` | Mỗi phiên hoàn thành tạo tối đa một hồ sơ (`testSessionId` duy nhất). Xuất cho EduZ ở dạng JSON Profile v1 qua `exportForEduZ()` (`cefrEstimate: null`, `PRE_A1` → `'Pre-A1'`, bảo vệ bởi `EduzApiKeyGuard` fail-closed `503`/`401`; `ProfileAccessGuard` trả `404` chống dò MSSV theo QĐ #32 và giới hạn `'me'` cho `STUDENT`) | SRS Mục IX, `Q-02`, `Q-05`, `Q-06` |

## 9. Đối chiếu với `schema.prisma`: cột có ở DB nhưng không vẽ

Lược đồ gọn là tập con của schema (quyết định #128, #130, #132). Bảng này cho biết từng lớp còn gì ở DB. Dùng khi viết migration hoặc khi hội đồng hỏi "cột X nằm ở đâu".

| Lớp (bảng) | Cột chỉ có ở DB | Ý nghĩa |
|---|---|---|
| `User` (`users`) | `passwordHash` | Mật khẩu đã băm (argon2) |
| | `authProvider`, `externalId` | Chỗ cho SSO của Khóa luận; TL chỉ dùng email + mật khẩu |
| | `mustChangePassword`, `passwordChangedAt` | Buộc đổi mật khẩu lần đầu, mốc đổi gần nhất |
| | `isActive` | Khóa/mở tài khoản |
| | `createdAt` | Mốc tạo |
| `Student`/`Teacher` (`student_profiles`, `teacher_profiles`) | `userId` | Khóa nối về `users` (một-một) |
| `ExamRound` (`exam_rounds`) | `createdById`, `createdAt`, `updatedAt` | Admin tạo kỳ thi và mốc kiểm toán |
| `ExamRoundParticipant` (`exam_round_participants`) | cả bảng | Bảng nối kỳ thi và sinh viên, có `note`, `addedAt`. **Không bỏ được ở DB**: `TestSession` có khóa kép `(examRoundId, studentId)` trỏ tới đây để chỉ sinh viên được đăng ký mới có phiên thi |
| `RosterImportEvent` (`roster_import_events`) | cả bảng (đã vẽ trên `TLCN.drawio.xml` trang 1–2 ngày 11/12/2026) | Nhật ký idempotency (`operationId` PK) và audit mỗi lần Lưu lưới danh sách thi (`roundId`, `adminId`, `addedCount`, `createdAt`, `onDelete: Restrict`) |
| `TestSession` (`test_sessions`) | `studentId`, `examRoundId` | Khóa ngoại của hai đường nối tới `Student` và `ExamRound` |
| `SessionResponse` (`session_responses`) | `sessionId`, `itemId` | Khóa ngoại của hai đường nối |
| `LanguageProfile` (`language_profiles`) | `schemaVersion` | Phiên bản định dạng JSON Profile |
| | `studentId`, `testSessionId` | Khóa ngoại |
| | `theta`, `standardError`, `confidenceInterval95` | Cột phẳng của `AbilityEstimate` (hồ sơ lưu kiểu lai: cột + JSON, #18) |
| | `skillProfiles`, `errorPatterns`, `testMetadata` | Cột JSON của `SkillProfile`, `ErrorPattern`, `TestMetadata` |
| `Item` (`items`) | `irtC` | Tham số đoán mò 0,25, **dành cho Khóa luận**, TL không dùng |
| | `timesUsed` | Số lần đã dùng, theo dõi mức lộ đề |
| | `calibrated` | Đã hiệu chuẩn `irtB` bằng dữ liệu thật chưa |
| | `contentHash` | Mã băm nội dung chuẩn hóa, dùng phát hiện trùng (kiểm C1) và tái dùng kết quả kiểm |
| | `approvedById`, `approvedAt` | Admin bấm Import; người duyệt thật nằm ở `ItemReviewEvent` |
| | `batchId` | Khóa ngoại tới lô (bắt buộc) |
| | `reviewerId` | Khóa ngoại GV A tới `users`; GV B nằm tại `ItemBatch.confirmerId`. Cột `Item.confirmerId` cũ chỉ giữ tương thích tạm thời |
| | `firstReview`, `secondReview` | Cột JSON của `FirstReviewDetail`/`SecondReviewDetail` (có trên sơ đồ qua kiểu thuộc tính) |
| | `firstReminderSent`, `secondReminderSent` | Cờ kỹ thuật cho job nhắc hạn: đã gửi email nhắc GV A/B chưa. Cột riêng để job không ghi đè JSON kết quả duyệt |
| | `generatedFromRefIds` | Danh sách ID các câu mẫu trong DB đã dùng làm few-shot khi sinh lô AI (`Item.generated_from_ref_ids`) |
| | `firstAssignmentNoticeSent`, `secondAssignmentNoticeSent` | Cờ đã gửi thông báo giao việc lần đầu cho GV A / GV B |
| | `createdAt`, `updatedAt` | Mốc kiểm toán |
| `Explanation` (`explanations`) | `itemId` | Khóa ngoại (một-một với `Item`) |
| `ItemEmbedding` (`item_embeddings`) | cả bảng | Vector `Float[]` của câu để lọc trùng; cosine tính trong ứng dụng, không dùng pgvector |
| `ItemCheckResult` (`item_check_results`) | `itemId`, `contentHash` | Khóa ngoại; băm nội dung tại thời điểm kiểm |
| `ItemBatch` (`item_batches`) | `createdById` | Admin tạo lô |
| | `skill`, `cefrTarget`, `topicTag`, `requestedCount`, `aiCallCount`, `aiCallLimit` | Đích, số lượng yêu cầu và hạn mức 250 lượt gọi AI / lô; `importOperationId`, `importGroupId`, `importPart` hỗ trợ idempotency và tách lô 50 câu |
| | `createdAt`, `updatedAt` | Mốc kiểm toán |
| | `batchRevision` *(tính động)* | Tính SHA-256 động theo canonical JSON, không tạo cột DB |
| `ItemBatchJob` (`item_batch_jobs`) | đã vẽ trên `TLCN.drawio.xml` trang 1 & 3 | Hàng đợi PostgreSQL có lease (`leaseToken`, `leaseUntil`, `lastError`) cho job `GENERATE`/`CHECK` |
| `ReviewNoticeOutbox` (`review_notice_outbox`) | đã vẽ trên `TLCN.drawio.xml` trang 1 & 3 | Transactional outbox Đợt 1 cho thông báo đổi GV B (`leaseToken`, `leaseUntil`, `lastError`, `sentAt`, trạng thái `PENDING\|PROCESSING\|SENT\|CANCELLED\|DEAD`) |
| `ItemReviewEvent` (`item_review_events`) | `details` (`Json?`) | Ngữ cảnh audit (`itemIds`, `counts`, hạn cũ/mới, người cũ/mới, `reason`); không còn cột `packageId` |

## 10. Dữ liệu minh họa

Các giá trị dưới đây **chỉ để minh họa cách đọc**, không phải kết quả đo thật.

`TestMetadata` (lưu ở cột JSON `test_metadata`):

```json
{ "itemsAdministered": 18, "testDurationSeconds": 1260, "algorithm": "CAT-Rasch-1PL", "stoppingReason": "SE_THRESHOLD" }
```

`Item.topicTag` của bộ câu CLOTH đã gán (Mục 10 của `_data/README.md`, gán theo luật loại từ/chức năng của từ đáp án, chưa phải chủ đề ngữ nghĩa):

| Kỹ năng | Giá trị `topicTag` |
|---|---|
| Vocabulary | `vocab_noun`, `vocab_verb`, `vocab_adjective`, `vocab_adverb`, `vocab_other`, `vocab_unknown` |
| Grammar | `grammar_article`, `grammar_preposition`, `grammar_pronoun`, `grammar_wh_relative`, `grammar_conjunction`, `grammar_quantifier`, `grammar_be_have_do`, `grammar_modal`, `grammar_comparison`, `grammar_verb_form`, `grammar_word_form`, `grammar_other_function` |

`ErrorPattern.topicTag` dùng cùng cột chủ đề này để gom lỗi của sinh viên.

## 11. Lớp trên lược đồ và nơi dự kiến đặt trong mã

Tên module theo `CLAUDE.md`; các tên đánh dấu *(chờ duyệt)* là đề xuất chưa được nhóm chốt.

| Lớp | Module backend |
|---|---|
| `User`, `Student`, `Teacher`, `Admin` | `auth`, `user-admin` *(chờ duyệt)* |
| `ExamRound` | `exam-round` *(chờ duyệt)* |
| `TestSession`, `SessionResponse`, `SessionCacheState`, `EAPComputationState` | `test-session` |
| `CATEngine`, `AbilityEstimate` | `cat-engine` |
| `LanguageProfile`, `SkillProfile`, `ErrorPattern`, `TestMetadata` | `language-profile`, `reporting` |
| `Item`, `ItemCheckResult` | `item-bank` |
| `Explanation` | `ai-explainer` |
| `ItemBatch`, `ItemReviewEvent` (và kiểu giá trị `FirstReviewDetail`, `SecondReviewDetail` của `Item`) | `item-generation` *(chờ duyệt)* |

## 12. Tệp liên quan và cách sinh lại

| Tệp | Vai trò |
|---|---|
| `TLCN.drawio.xml` | **Nguồn chính**, 3 trang. Sửa ở đây trước |
| `TLCN-Trang-1.png`…`TLCN-Trang-3.png` | Ảnh PNG độ phân giải cao (`scale = 2`) xuất trực tiếp từ `draw.io` CLI, đồng bộ 100% với `TLCN.drawio.xml` (cập nhật 20/12/2026) |
| `ClassDiagram.puml`, `ClassDiagram.mmd` | Bản text UML đồng bộ với `TLCN.drawio.xml` (25 lớp / 14 enum, `algorithm = "CAT-Rasch-1PL"`, `RosterImportEvent`, `ItemBatchJob`, `ReviewNoticeOutbox`, `SkillProfile.cefrEstimate {nullable}`); ảnh `TLCN-Trang-1.png`…`TLCN-Trang-3.png` xuất lại từ draw.io CLI |
| `schema.prisma` | Bản tham chiếu của schema; khớp 100% với `backend/prisma/schema.prisma` |

Sinh lại: `python -I Tuan7/scripts/gen_uml.py docs-repo/design/class/TLCN.drawio.xml docs-repo/design/class/ClassDiagram.puml docs-repo/design/class/ClassDiagram.mmd`.
