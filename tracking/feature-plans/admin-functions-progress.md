# Theo dõi triển khai chức năng Admin

- Kế hoạch chính: `tracking/feature-plans/admin-functions-completion-plan.md`
- Kế hoạch kỹ thuật lô câu hỏi: `tracking/feature-plans/ai-item-generation.md`
- Ngày tạo tracker: 2026-11-27
- Quy ước trạng thái: `⬜ Chưa làm` · `🔄 Đang làm` · `✅ Hoàn tất` · `⛔ Bị chặn` · `↪ Thay thế`
- **Lưu ý:** trạng thái dưới đây khởi tạo theo lần kiểm tra checkout hiện tại, không đại diện cho nhánh/worktree khác hay môi trường chạy thật. Mọi task phải có evidence trước khi đánh dấu hoàn tất.

## Hướng dẫn cho AI Agent cập nhật sau mỗi bước

1. Trước khi bắt đầu một ID: kiểm trạng thái và dependency trong bảng; chỉ nhận task chưa có owner hoặc được điều phối giao. Ghi `🔄`, owner/agent, ngày bắt đầu, repo/branch/SHA và file scope.
2. Sau khi xong đúng một ID: cập nhật trạng thái ngay, ghi ngày + evidence cụ thể (đường dẫn/file:line, test command/kết quả, API/browser run, CI hoặc commit SHA) và ghi residual risk nếu còn. Không ghi “đã test” nếu không có lệnh/kết quả.
3. Nếu chưa có quyết định, môi trường, dependency hoặc quyền cần thiết: ghi `⛔`, tên gate/đầu vào thiếu và task độc lập có thể tiếp tục. Không tự thay đổi quyết định để gỡ blocker.
4. Chỉ điều phối viên đổi `↪ Thay thế` hoặc xác nhận tích hợp giữa nhánh/worktree; nêu rõ task thay thế/SHA. Code ở nhánh khác không tính DONE khi chưa tích hợp và kiểm chứng.
5. Sau mỗi lần cập nhật, thêm một dòng vào “Nhật ký cập nhật”. Chỉ sửa dòng task được giao; tránh ghi đè cập nhật của agent khác.
6. Sau mỗi phiên có thay đổi code/tài liệu có ý nghĩa, cập nhật `0.docs/tracking/AI_USAGE_LOG.md`; nếu có quyết định thiết kế thì cập nhật đúng weekly-log và decision/feature-plan theo quy định dự án.

## Tóm tắt điều phối

| Hạng mục | Trạng thái | Ghi chú |
|---|---|---|
| Khảo sát checkout | 🔄 Đang làm | Đã kiểm tra một số route Admin và controller/use-case; chưa hoàn tất inventory mọi module, nhánh/PR và test |
| F-19 kỳ thi | ⬜ Chưa làm | Controller checkout có GET/POST; FE detail/edit/import còn route khung theo lần đọc ban đầu; phải rà lại trước code |
| F-20 import danh sách thi | ⬜ Chưa làm | Chưa thấy roster import trong controller hiện hành; cần xác minh toàn repo/nhánh |
| F-23–F-28 lô câu hỏi | ⬜ Chưa làm | Checkout FE routes đang là khung; `item-generation.module.ts` rỗng; kế hoạch `ai-item-generation.md` có tiến độ ở môi trường/worktree khác, cần xác minh SHA/tích hợp |
| F-29/dashboard & quyền | ⬜ Chưa làm | Dashboard và một số account actions có code; cần đối chiếu metric, runtime và role matrix |
| Nghiệm thu + tài liệu | ⬜ Chưa làm | Chỉ thực hiện sau khi API/FE được tích hợp; cập nhật tài liệu theo quyết định đã chốt |

## Tracker chi tiết

### Phase 0 — Khảo sát và khóa nền

| ID | Trạng thái | Owner/agent | Bắt đầu | Hoàn tất | Repo/branch/SHA | Evidence / blocker / ghi chú |
|---|---|---|---|---|---|---|
| P0.1 | 🔄 Đang làm | Claude Code | 2026-11-27 | — | `D:\TLCN` | Đã đọc hướng dẫn rubric và SRS phần tổng quan/role; còn đối chiếu đủ SRS IXb/X, Use Case, Class Diagram, DECISIONS_LOG và feature-plans trước khi DONE. |
| P0.2 | ✅ Hoàn tất | Codex | 2026-11-27 | 2026-11-27 | BE develop 6eee226; FE develop dc1bdac | Git status/branches/worktrees, remote và PR đã kiểm; hai worktree AI và FE kỳ thi có thay đổi sẵn, không ghi đè. Xem nhật ký khảo sát. |
| P0.3 | 🔄 Đang làm | Claude Code | 2026-11-27 | — | checkout `D:\TLCN\apt-workspace` (branch/SHA chưa kiểm) | Đã đọc một số file FE Admin, controller `user-admin`, `exam-round`, `user-import`, `item-generation.module.ts`; chưa inventory tất cả module/test/nhánh. |
| P0.4 | ⬜ Chưa làm | — | — | — | — | Chưa lập ma trận đầy đủ F-ID → UI/API/use-case/schema/test/evidence. |
| P0.5 | ⬜ Chưa làm | — | — | — | — | Chưa kiểm PR/nhánh song song hoặc dependency tích hợp. |
| P0.6 | ⬜ Chưa làm | — | — | — | — | Q1–Q8 có phần cập nhật trong SRS 27/11; cần đối chiếu toàn bộ quyết định mới nhất và các Q còn mở. |
| P0.7 | ✅ Hoàn tất | Claude Code | 2026-11-27 | 2026-11-27 | `D:\TLCN\0.docs\tracking` | Tạo kế hoạch điều phối và tracker; ghi trạng thái khởi tạo theo evidence quan sát, thêm hướng dẫn agent cập nhật sau mỗi task và ghi AI usage tại `0.docs/tracking/AI_USAGE_LOG.md`. Chưa khẳng định khảo sát hoặc triển khai chức năng hoàn tất. |

### Phase 1 — Thiết kế/hợp đồng

| ID | Trạng thái | Owner/agent | Bắt đầu | Hoàn tất | Repo/branch/SHA | Evidence / blocker / ghi chú |
|---|---|---|---|---|---|---|
| P1.1 | ⬜ Chưa làm | — | — | — | — | Đối chiếu Prisma/schema/migration thực tế với entities lô, item, exam và roster. |
| P1.2 | ⬜ Chưa làm | — | — | — | — | SRS–UC–CD–Prisma–shared-types; ghi cả sai khác có sẵn. |
| P1.3 | ⬜ Chưa làm | — | — | — | — | Xác minh Gate G-DEC/G-EXAM/G-ITEM, hỏi nhóm khi chưa chốt. |
| P1.4 | ⬜ Chưa làm | — | — | — | — | Rà OpenAPI/runtime/BFF allowlist. |
| P1.5 | ⬜ Chưa làm | — | — | — | — | Xác minh module/DI có sẵn và mã ở nhánh khác. |
| P1.6 | ⬜ Chưa làm | — | — | — | — | Xác nhận môi trường test DB/Redis/SMTP/LLM tách biệt. |

### Phase 2 — Backend kỳ thi F-19, roster F-20

| ID | Trạng thái | Owner/agent | Bắt đầu | Hoàn tất | Repo/branch/SHA | Evidence / blocker / ghi chú |
|---|---|---|---|---|---|---|
| EX2.1 | ⬜ Chưa làm | — | — | — | — | Kiểm GET/POST hiện có, role ADMIN, test. |
| EX2.2 | 🔄 Đang làm | Codex | 2026-11-27 | — | BE feat/admin-exam-rounds 5bac705 | Triển khai sửa kỳ theo quyết định BR-08, validation và bảo vệ cạnh tranh; cần test. |
| EX2.3 | 🔄 Đang làm | Codex | 2026-11-27 | — | BE feat/admin-exam-rounds 5bac705 | Công bố DRAFT khi có thí sinh và giờ mở tương lai; cần test/DB. |
| EX2.4 | 🔄 Đang làm | Codex | 2026-11-27 | — | BE feat/admin-exam-rounds 5bac705 | Đóng OPEN hoặc hủy DRAFT, khóa kỳ đồng bộ lúc bắt đầu phiên; test PostgreSQL giữ hạn và race đạt. Còn contract/UI/E2E và review. |
| EX2.5 | 🔄 Đang làm | Codex | 2026-11-27 | — | BE feat/admin-exam-rounds 5bac705 | API theo dõi phân trang, lọc, tổng hợp và trạng thái quá hạn; 2 test PostgreSQL đạt. Chưa có UI, contract và HTTP đầy đủ. |
| EX2.6 | 🔄 Đang làm | Codex | 2026-11-27 | — | BE feat/admin-exam-rounds 5bac705 | Parser roster .xlsx và giới hạn giải nén cấu hình 20 MB theo quyết định; đang triển khai. |
| EX2.7 | 🔄 Đang làm | Codex | 2026-11-27 | — | BE feat/admin-exam-rounds 5bac705 | API upload kiểm MSSV STUDENT, dòng lỗi/trùng, đã tồn tại; test PostgreSQL/Redis và multipart HTTP đạt với auth giả. Chưa có save. |
| EX2.8 | 🔄 Đang làm | Codex | 2026-11-27 | — | BE feat/admin-exam-rounds 5bac705 | Redis grid độc lập admin/kỳ, gộp nguyên tử, xóa và TTL; 3 test Redis thật đạt. Chưa nối upload/save/controller, chưa chứng minh cạnh tranh khi lưu. |
| EX2.9 | 🔄 Đang làm | Codex | 2026-11-27 | — | BE feat/admin-exam-rounds 5bac705 | Thêm bảng audit roster và operationId, lưu trong transaction; test PostgreSQL/Redis retry và hai Admin đồng thời đạt. Cần review, contract, nhiều cạnh tranh và E2E. |
| EX2.10 | ⬜ Chưa làm | — | — | — | — | Template Excel nếu được đặc tả/chốt. |
| EX2.11 | ⬜ Chưa làm | — | — | — | — | OpenAPI/shared-types đúng SHA. |
| EX2.12 | ⬜ Chưa làm | — | — | — | — | API auth/role/input/error tests. |

### Phase 3 — UI kỳ thi/roster

| ID | Trạng thái | Owner/agent | Bắt đầu | Hoàn tất | Repo/branch/SHA | Evidence / blocker / ghi chú |
|---|---|---|---|---|---|---|
| EX3.1 | ⬜ Chưa làm | — | — | — | — | Route/BFF inventory. |
| EX3.2 | ⬜ Chưa làm | — | — | — | — | Danh sách kỳ nối API thật. |
| EX3.3 | ⬜ Chưa làm | — | — | — | — | Form tạo/sửa/validation. |
| EX3.4 | ⬜ Chưa làm | — | — | — | — | Publish/close/cancel theo state. |
| EX3.5 | 🔄 Đang làm | Codex | 2026-11-27 | — | FE feat/admin-exam-rounds 8663680 | Trang chi tiết lấy GET kỳ thật, hiển thị trạng thái và giờ; danh sách/tiến độ thí sinh chưa có. |
| EX3.6 | ⬜ Chưa làm | — | — | — | — | UI import roster đầy đủ grid/save/status. |
| EX3.7 | ⬜ Chưa làm | — | — | — | — | BFF/auth/upload/privacy tests. |

### Phase 4 — Backend lô câu hỏi

| ID | Trạng thái | Owner/agent | Bắt đầu | Hoàn tất | Repo/branch/SHA | Evidence / blocker / ghi chú |
|---|---|---|---|---|---|---|
| IT4.1 | ⬜ Chưa làm | — | — | — | — | Chốt/verif provider, nguồn, quota, ngưỡng; xem `ai-item-generation.md`. |
| IT4.2 | ⬜ Chưa làm | — | — | — | — | Gateway/provider giả và lỗi/timeout/quota. |
| IT4.3 | ⬜ Chưa làm | — | — | — | — | Schema/migration/transaction/worker recovery. |
| IT4.4 | ⬜ Chưa làm | — | — | — | — | F-23 AI generation/C1/job/provenance. |
| IT4.5 | ⬜ Chưa làm | — | — | — | — | F-24 parser/validation Excel item. |
| IT4.6 | ⬜ Chưa làm | — | — | — | — | Grid import item Redis độc lập, TTL/remove/clear. |
| IT4.7 | ⬜ Chưa làm | — | — | — | — | C2 + lưu batch IMPORTED + explanation theo quyết định. |
| IT4.8 | ⬜ Chưa làm | — | — | — | — | API list/detail/status/metrics/AI_REJECTED. |
| IT4.9 | ⬜ Chưa làm | — | — | — | — | F-25 assign từng câu, A/B, hạn, audit. |
| IT4.10 | ⬜ Chưa làm | — | — | — | — | Tích hợp teacher-review A/B, không tạo code song song. |
| IT4.11 | ⬜ Chưa làm | — | — | — | — | Reassign/due date/reminder/overdue behavior. |
| IT4.12 | ⬜ Chưa làm | — | — | — | — | F-28 C3/hash/soft-hard/stale report. |
| IT4.13 | ⬜ Chưa làm | — | — | — | — | Partial/final import/audit/idempotency. |
| IT4.14 | ⬜ Chưa làm | — | — | — | — | OpenAPI/shared-types/BFF contracts. |

### Phase 5 — UI lô câu hỏi

| ID | Trạng thái | Owner/agent | Bắt đầu | Hoàn tất | Repo/branch/SHA | Evidence / blocker / ghi chú |
|---|---|---|---|---|---|---|
| IT5.1 | ⬜ Chưa làm | — | — | — | — | Route inventory và placeholder/mock. |
| IT5.2 | ⬜ Chưa làm | — | — | — | — | Danh sách batch/filter/pagination. |
| IT5.3 | ⬜ Chưa làm | — | — | — | — | Chi tiết batch/item/check results. |
| IT5.4 | ⬜ Chưa làm | — | — | — | — | Form tạo AI batch và tiến độ. |
| IT5.5 | ⬜ Chưa làm | — | — | — | — | UI import Excel item/grid/reject/save. |
| IT5.6 | ⬜ Chưa làm | — | — | — | — | UI assign A/B/dates/preview. |
| IT5.7 | ⬜ Chưa làm | — | — | — | — | UI teacher A/B đã tích hợp, role-safe. |
| IT5.8 | ⬜ Chưa làm | — | — | — | — | UI C3/final/partial import. |
| IT5.9 | ⬜ Chưa làm | — | — | — | — | UI AI_REJECTED và thống kê. |
| IT5.10 | ⬜ Chưa làm | — | — | — | — | BFF auth/size/allowlist/log tests. |

### Phase 6 — Dashboard và permission

| ID | Trạng thái | Owner/agent | Bắt đầu | Hoàn tất | Repo/branch/SHA | Evidence / blocker / ghi chú |
|---|---|---|---|---|---|---|
| AD6.1 | ⬜ Chưa làm | — | — | — | — | F-29/BR-13 metrics so với backend/dashboard. |
| AD6.2 | ⬜ Chưa làm | — | — | — | — | Overview integration với DB fixtures. |
| AD6.3 | 🔄 Đang làm | Codex | 2026-11-27 | — | FE feat/admin-exam-rounds 8663680 | Bộ lọc dùng GET /exam-rounds, xử lý lỗi và làm mới; test FE đạt 60/60 và lint đạt. Chưa kiểm FE–BE thật, Phase 0 chưa kết thúc. |
| AD6.4 | ⬜ Chưa làm | — | — | — | — | Ma trận quyền mọi API Admin. |
| AD6.5 | 🔄 Đang làm | Codex | 2026-11-27 | — | BE feat/admin-exam-rounds 5bac705 | Role và khóa tài khoản kiểm tra/ghi nguyên tử cùng khóa PostgreSQL; test hai Admin thu hồi và khóa/nâng quyền đồng thời đạt trên DB test. Còn HTTP/JWT thực, review và đồng bộ. |
| AD6.6 | 🔄 Đang làm | Codex | 2026-11-27 | — | BE/FE feat/admin-exam-rounds | Bỏ log OTP/mật khẩu và lỗi thô, SMTP thiếu báo lỗi; resend báo 503 có code, FE thông báo đúng. Cần rà toàn bộ privacy/audit. |

### Phase 7 — Nghiệm thu

| ID | Trạng thái | Owner/agent | Bắt đầu | Hoàn tất | Repo/branch/SHA | Evidence / blocker / ghi chú |
|---|---|---|---|---|---|---|
| QA7.1 | ⬜ Chưa làm | — | — | — | — | Backend unit test suites. |
| QA7.2 | ⬜ Chưa làm | — | — | — | — | Controller/API roles/errors/race. |
| QA7.3 | ⬜ Chưa làm | — | — | — | — | PostgreSQL + Redis integration. |
| QA7.4 | ⬜ Chưa làm | — | — | — | — | Contract/OpenAPI/shared-types/BFF. |
| QA7.5 | ⬜ Chưa làm | — | — | — | — | Frontend component tests. |
| QA7.6 | ⬜ Chưa làm | — | — | — | — | Browser E2E kỳ thi và item lifecycle. |
| QA7.7 | ⬜ Chưa làm | — | — | — | — | Excel/TTL/race/provider/stale/partial edges. |
| QA7.8 | ⬜ Chưa làm | — | — | — | — | Build/typecheck/lint/test/security/CI. |
| QA7.9 | ⬜ Chưa làm | — | — | — | — | SRS/UC/UML/schema/API/UI sync. |
| QA7.10 | ⬜ Chưa làm | — | — | — | — | AI_USAGE_LOG/weekly/feature-plan/tracker. |
| QA7.11 | ⬜ Chưa làm | — | — | — | — | Review chéo và handoff evidence. |

## Blockers và quyết định

| ID | Nội dung | Ảnh hưởng | Owner cần xử lý | Trạng thái |
|---|---|---|---|---|
| G-BASE | Chưa kiểm Git status/branch/SHA/PR toàn bộ checkout/repo | Tích hợp code và phân công agent | Điều phối viên | ⬜ Chưa xác minh |
| G-DEC | Chưa rà toàn bộ decision log và sai khác SRS/CD/Prisma/shared-types sau cập nhật 27/11 | Task thiết kế/API/schema phụ thuộc | Điều phối viên + nhóm chốt | ⬜ Chưa xác minh |
| G-EXAM | Đã chốt BR-08, publish và BR-12; còn đồng bộ SRS | EX2.2–EX2.4, EX3.3–EX3.4 | Nhóm/điều phối viên | 🔄 Đang đồng bộ |
| G-ITEM | Provider/dữ liệu/embedding/ngưỡng/quota và các Q còn mở trong `ai-item-generation.md` | IT4.1–IT4.7, IT4.12 | Nhóm/điều phối viên | ⬜ Chưa xác minh |
| G-API | Cần xác minh OpenAPI, shared-types và các PR liên quan đã merge ở đúng SHA | EX2.11, IT4.14, các UI tích hợp | Điều phối viên | ⬜ Chưa xác minh |
| G-ENV | Chưa xác nhận môi trường test DB/Redis/SMTP/LLM dùng an toàn | Integration/E2E/runtime claims | Điều phối viên | ⬜ Chưa xác minh |

## Nhật ký cập nhật

| Ngày | Task ID | Người/agent | Thay đổi trạng thái/nội dung | Evidence hoặc lý do blocker |
|---|---|---|---|---|
| 2026-11-27 | P0.1, P0.3, P0.7 | Claude Code | Khởi tạo tracker; đánh dấu khảo sát một phần đang làm | Đã đọc một số SRS/route/controller/backend module; chưa kiểm Git status/SHA, chưa chạy test hoặc xác minh runtime |

## Khảo sát bổ sung 2026-11-27 — Codex

- P0.2: BE kỳ thi sạch tại `5bac705`; FE kỳ thi `8663680` có thay đổi sẵn ở auth, teacher và roles. Worktree AI BE `7fd5cf2` và FE `8eaa9b3` có nhiều thay đổi chưa commit; không coi là đã tích hợp. BE AI không phải ancestor của BE kỳ thi (merge-base --is-ancestor trả 1). Docs `ba33613` có __pycache__ chưa theo dõi. Chưa fetch; gh không được cài, chưa xác minh PR.
- P0.3 khảo sát một phần: BE kỳ thi có GET/POST Admin và test; module item-generation chỉ có file module. reports/overview và Admin user có controller/use-case/test. FE có view danh sách/tạo kỳ và route chi tiết/sửa/import và lô; chưa kiểm đầy đủ hợp đồng và runtime.
- Gate: SRS Markdown 27/11 có Q1–Q8 mới hơn plan AI 26/11. BR-08 sau SCHEDULED vẫn là đề xuất, điều kiện opensAt khi publish chờ chốt. Model embedding, nguồn/quyền và môi trường cần xác minh; ngưỡng tạm không chứng minh T3/G5 hoạt động.
- P0.1, P0.3–P0.7 và P1 cần đối chiếu đầy đủ; chưa sửa code và chưa hoàn tất Phase 0.

### Nhật ký cập nhật bổ sung

| Ngày | Task | Người | Thay đổi và evidence |
|---|---|---|---|
| 2026-11-27 | P0.2 | Codex | Bắt đầu kiểm Git và worktree; ghi SHA, thay đổi có sẵn và hạn chế xác minh PR như trên. |

### Làm rõ BR-08 ngày 27/11/2026

Người dùng yêu cầu sau công bố chỉ cho sửa ngày/giờ mở và đóng, không sửa tên. Cần chốt biên theo trạng thái trước khi triển khai: thay opensAt khi kỳ đã OPEN có thể làm kỳ quay lại SCHEDULED; rút ngắn closesAt khi có phiên đang chạy có thể làm phiên còn hạn sau thời điểm đóng mới. SRS mục IV.5 hiện quy định expiresAt được tính và lưu một lần, sửa kỳ sau đó không đổi hạn phiên. Không được tự sửa hạn phiên hoặc ngầm cho phép chuyển trạng thái ngược. DRAFT sửa tự do và CLOSED không sửa theo SRS hiện hành, chưa có yêu cầu thay đổi. Điều kiện publish theo opensAt vẫn cần xác nhận.

| 2026-11-27 | P1.3 / G-EXAM | Codex | Ghi yêu cầu mới và các biên cần người dùng quyết định; chưa thay SRS/code. |


| 2026-11-27 | P1.3 / G-EXAM | Codex | Người dùng chốt chỉ sửa thời gian sau công bố: SCHEDULED sửa mở/đóng trước khi kỳ mở; OPEN chỉ kéo dài đóng; giữ hạn phiên đã bắt đầu. Ghi DECISIONS_LOG và kế hoạch F-19; điều kiện publish và biên thời điểm mới còn cần xác minh. Chưa triển khai. |


### Cập nhật nền remote 2026-11-27

- Đã fetch `develop` vào `refs/codex/admin-audit-develop`: backend `6eee226`, frontend `dc1bdac`; Git cũng cập nhật `origin/develop`. Hai nhánh kỳ thi và AI được kiểm tra đều không phải ancestor của develop tương ứng; cần xem xét hợp nhất/squash và PR thực tế, không coi là đã merge chỉ dựa vào mã worktree. Chưa xác minh trạng thái PR; `gh` không có. Không thay file hoặc branch đang checkout.
- Người dùng cung cấp quy tắc bổ sung: đã kiểm `D:\TLCN\0.docs/AGENTS.md` và `AI-WORKFLOW.md`, cả hai không tồn tại.

| 2026-11-27 | P0.2 | Codex | Kiểm remote develop và ancestry BE/FE bằng git fetch/merge-base; P0.2 chưa xong vì trạng thái PR chưa được xác minh. |

### Xác minh PR và worktree — 2026-11-27

GitHub API (danh sách PR state=all) trả sáu PR mỗi repo, không có PR đang mở. PR OpenAPI #6 BE/FE đã merge 25/11; hai nhánh kỳ thi và AI chưa có PR trong danh sách. Các worktree OpenAPI `944f113`/`7a1a15b` và FE kỳ thi detached `e8d06af` sạch theo git status; dùng safe.directory chỉ trong lệnh đọc cho hai worktree OpenAPI. Không suy luận nội dung merge chỉ từ ancestry vì có thể squash.

| 2026-11-27 | P0.2 | Codex | Hoàn tất kiểm Git và PR: GitHub API, git status/worktree và remote develop; không thay mã hoặc xóa thay đổi sẵn. |


### Khảo sát tích hợp kỳ thi — 2026-11-27

- Backend `feat/admin-exam-rounds` `5bac705`: `npm test -- src/modules/exam-round` đạt 4 file/13 test, là test tự động hiện có, không chứng minh runtime hay PostgreSQL/Redis. Controller có GET/POST `/exam-rounds` (ADMIN), GET `mine`, GET `:id` và GET `:id/session/current`; không có edit/publish/roster.
- FE `feat/admin-exam-rounds` `8663680`: `src/features/admin-exam-rounds/api.ts` gọi list/create qua `apiRequest` → `/api/proxy`; `src/lib/api/proxy-policy.ts` chưa cho phép `exam-rounds`, nên proxy từ chối trước khi gửi backend. Route kỳ chi tiết/sửa và danh sách lô là placeholder. Đây là lỗi tích hợp cần sửa trong EX3.2/EX3.7 sau khi đáp ứng phụ thuộc kế hoạch.
- BE Prisma có model ExamRound/ExamRoundParticipant, ItemBatch/Item/Explanation/ItemCheckResult/ItemEmbedding/ItemReviewEvent; điều này chỉ chứng minh schema tồn tại, không chứng minh nghiệp vụ. BE item-generation checkout chỉ có module; review cũ nằm `_legacy`; không suy từ tên file là chức năng hoàn chỉnh.

| 2026-11-27 | P0.3 / EX2.1 | Codex | Ghi khảo sát một phần và kết quả test kỳ thi 13/13; phát hiện BFF chặn exam-rounds. Chưa đánh dấu DONE, chưa kiểm runtime. |


### Sửa lỗi BFF kỳ thi — 2026-11-27

Theo yêu cầu trực tiếp xử lý lỗi đã phát hiện, FE `feat/admin-exam-rounds` `8663680`: bổ sung allowlist cho `/exam-rounds`, `/exam-rounds/mine`, `/exam-rounds/:id` và `/exam-rounds/:id/session/current` trong `src/lib/api/proxy-policy.ts`. Bổ sung kiểm thử cho route hợp lệ và đường dẫn con không hỗ trợ tại `tests/unit/admin-lib.test.ts`. `npm test -- tests/unit/admin-lib.test.ts`: 48/48 đạt; `npx eslint src/lib/api/proxy-policy.ts tests/unit/admin-lib.test.ts`: đạt. Chưa chạy FE–BE thật, chưa kiểm đủ toàn bộ EX3.7; Phase 0, contract và luồng roster/publish vẫn chưa xong.

| 2026-11-27 | EX3.2 / EX3.7 | Codex | Sửa lỗi BFF chặn API kỳ thi theo yêu cầu trực tiếp; unit test và lint đạt, chưa đánh dấu task hoàn tất. |

| 2026-11-27 | P1.3 / G-EXAM | Codex | Người dùng chốt opensAt phải ở tương lai khi công bố và khi sửa kỳ SCHEDULED. Đã ghi DECISIONS_LOG và plan F-19; chưa triển khai hay đồng bộ SRS. |


### Ma trận khảo sát bổ sung — 2026-11-27

Nền BE kỳ thi `5bac705`, FE `8663680`; route và file là bằng chứng tĩnh, chưa chứng minh chạy thật. SRS F-ID tại `docs-repo/requirements/SRS_TLCN_v3.0.md` mục IX; schema tại `apt-workspace/backend/prisma/schema.prisma`.

| Yêu cầu / actor | UI | API / use-case hiện tại | Schema / test / giới hạn |
|---|---|---|---|
| F-19 UCADM15/17 ADMIN | `admin/exam-rounds` list/new có view; detail/edit là placeholder | `exam-round.controller.ts` GET/POST, `admin-exam-rounds.use-case.ts`; detail có API cho SV; chưa có edit/publish/close | ExamRound, ExamRoundParticipant; 13 test exam-round đạt; chưa có runtime |
| F-20 UCADM16 ADMIN | `exam-rounds/[roundId]/import` placeholder | Không có controller roster ở checkout BE | ExamRoundParticipant có composite ID; chưa có test roster |
| F-23 UCADM11 ADMIN | `item-batches/generate` placeholder | `item-generation.module.ts` rỗng trong checkout kỳ thi | ItemBatch/Item/Explanation có schema, không chứng minh generation |
| F-24 UCADM12 ADMIN | `item-batches/import` placeholder | Chưa có API trong checkout kỳ thi | Chưa có test C2/grid ở checkout kỳ thi |
| F-25 UCADM13 ADMIN | `item-batches/[batchId]/assign` placeholder | Chưa có API trong checkout kỳ thi | Schema checkout thiếu batch.confirmerId và UPDATE_DUE_DATE so với CD/SRS mới |
| F-26 UCGV14 TEACHER A | route reviews placeholder | Không có review controller hiện hành; `_legacy` không tính triển khai | Item.firstReview/reviewerId có; test legacy không chứng minh workflow mới |
| F-27 UCGV15 TEACHER B | route confirms placeholder | Không có review controller hiện hành | Schema checkout thiếu batch.confirmerId; chưa có test B workflow mới |
| F-28 UCADM14 ADMIN | final-check placeholder | Không có API C3/final import hiện hành | enum checkout thiếu PARTIALLY_IMPORTED; chưa có test C3 |
| F-29 UCADM05 ADMIN | `features/admin-overview/overview-view.tsx` gọi endpoint, `tests/unit/overview-view.test.tsx` | `reports/overview`, `get-system-overview.use-case.ts`, controller/use-case specs | Cần đối chiếu dữ liệu DB thật; bộ lọc FE hiện chỉ liệt kê kỳ đang mở |

Khác biệt UC DOCX: UCGV14/15 và UCADM14 còn mô tả các quyết định hiển thị/overdue chưa chốt, trong khi SRS Markdown đầu tài liệu 27/11 đã có Q1–Q8; cần đồng bộ, không tự coi DOCX và SRS là tương đương.

### Nhánh AI và phụ thuộc

- Worktree AI BE có thay đổi chưa commit; tại trạng thái hiện tại `npm test -- src/modules/item-generation` đạt 22 file/76 test, `npm run typecheck` đạt. Đây là worktree khác, test không chứng minh runtime/PostgreSQL/Redis hay tích hợp.
- `git merge-base 5bac705 7fd5cf2` là `9b41f7b`; các tập file commit thay đổi từ base không trùng, nhưng chưa xét thay đổi chưa commit và migration/contract. FE `8663680`/`8eaa9b3` có base `49a5d67`, nhiều file cùng thay đổi bao gồm proxy, auth, layout; cần review trước tích hợp. OpenAPI PR #6 đã merge cả BE/FE; không coi ancestry fail do squash là bằng chứng thiếu chức năng.

| 2026-11-27 | P0.3–P0.5 / P1.1 | Codex | Ghi ma trận khảo sát một phần, khác biệt schema/UC và test nhánh AI; chưa đánh dấu DONE, chưa tích hợp. |


### Rủi ro quyền ngân hàng câu hỏi — 2026-11-27

BE `5bac705` `src/modules/item-bank/presentation/item-bank.controller.ts`: GET list/detail cho phép TEACHER/ADMIN nhưng controller ghi TODO giới hạn GV theo phân công; cần xác minh repository/use-case và HTTP test trước khi khẳng định data scope được bảo vệ. SRS 9b.16 chỉ cho GV xem câu được giao; nhánh AI có `teacher-item-access.ts`, không sao chép khi chưa review/tích hợp. AD6.4 và P0.3 còn mở.

| 2026-11-27 | P0.3 / AD6.4 | Codex | Phát hiện TODO giới hạn dữ liệu GV trong controller item-bank checkout kỳ thi; đánh dấu cần kiểm scope và test quyền. |

| 2026-11-27 | AD6.4 | Codex | Xác nhận scope: ItemService → ListItemsUseCase → PrismaItemRepository.findAll chỉ lọc status/skill, không lọc reviewer; GetItemUseCase.findUnique chỉ theo id và trả đáp án/giải thích. Chưa có kiểm thử HTTP/runtime và chưa sửa; không dùng checkout này như hệ thống an toàn cho GV. |

| 2026-11-27 | P1.3 / G-EXAM | Codex | Người dùng chốt BR-12: đóng thủ công chặn phiên mới, phiên đang chạy giữ expiresAt. Đã ghi decision log và plan; cần test cạnh tranh và đồng bộ SRS. |


### Phân loại phụ thuộc đang kiểm — 2026-11-27

- Kỳ thi: BR-08, điều kiện publish và BR-12 đã được người dùng chốt trong DECISIONS_LOG; còn đối chiếu hợp đồng, schema, cạnh tranh và chuẩn bị môi trường test. Các task thực hiện theo EX2/EX3; chưa coi kỳ thi hoàn chỉnh.
- Lô AI: ngưỡng T2/T3 tạm, LiteLLM và Q1–Q8 có bản SRS cập nhật; model embedding, quota, quyền nguồn và môi trường còn cần xác minh. T3/G5 lỗi hoặc thiếu cấu hình phải dừng, không giả PASS. Cần review mã worktree AI trước tích hợp; PR teacher-review chưa merge.
- OpenAPI #6 đã merge vào develop cả BE/FE. Mã kỳ thi và AI là các nhánh riêng; BE có thể khảo sát độc lập; FE có nhiều file cùng sửa và thay đổi chưa commit, phải giữ nguyên. Không tự merge/cherry-pick nhánh chưa review.
- Phân quyền: checkout kỳ thi chưa giới hạn list/detail item theo GV được giao, là lỗi cần xử lý sau khi xác minh sử dụng lại implementation teacher-review và schema B cấp lô. Không sử dụng quyền FE làm thay backend.
- Môi trường: Docker CLI trả phiên bản 29.7.2 nhưng daemon Linux không kết nối được, service com.docker.service đang dừng; chưa có bằng chứng DB/Redis test tách biệt. Chưa chạy migration hay ghi dữ liệu.

| 2026-11-27 | P0.5–P0.6 / P1.6 | Codex | Ghi thứ tự phụ thuộc, trạng thái quyết định và trạng thái môi trường quan sát; các task vẫn chưa được đánh dấu hoàn thành. |

| 2026-11-27 | AD6.3 | Codex | Sửa danh sách lọc dashboard để gồm mọi kỳ từ API; thêm trạng thái lỗi và thử lại. Test overview/admin-lib 60/60, eslint hai file đạt; chưa integration. |

| 2026-11-27 | EX2.2–EX2.3 | Codex | Bắt đầu backend sửa và công bố kỳ theo quyết định đã chốt; Phase 0/P1 chưa hoàn tất toàn bộ, chỉ thực hiện lát kỳ thi có quy tắc xác nhận. |


### Backend sửa/công bố kỳ — 2026-11-27

- EX2.2/EX2.3: tại BE `feat/admin-exam-rounds` `5bac705`, thêm PATCH `exam-rounds/:id`, POST `exam-rounds/:id/publish`, DTO, role ADMIN và validation. Trong transaction khóa dòng kỳ trước khi kiểm và ghi. DRAFT sửa thông tin kỳ; SCHEDULED chỉ sửa giờ và giờ mở phải ở tương lai; OPEN chỉ kéo dài giờ đóng; CLOSED không sửa. Công bố yêu cầu DRAFT, opensAt tương lai, ít nhất một participant.
- `npm test -- src/modules/exam-round`: 5 file/19 test đạt; `npm run typecheck` đạt; `npx oxlint --type-aware src/modules/exam-round` đạt sau sửa test. Các test transaction dùng mock; chưa chứng minh khóa/concurrency PostgreSQL, HTTP end-to-end, roster/publish cạnh tranh hay frontend/OpenAPI. Không đánh dấu DONE.
- Docker CLI có nhưng daemon Linux chưa chạy (`docker image ls` lỗi kết nối, `com.docker.service` stopped); chưa có DB/Redis test tách biệt. Chưa khởi động dịch vụ hoặc chạy migration.

| 2026-11-27 | EX2.2–EX2.3 | Codex | Viết API và test như trên, còn thiếu integration, contract và review. |


### Môi trường và kiểm thử PostgreSQL — 2026-11-27

Người dùng bật Docker Desktop. Tạo container riêng `apt-codex-admin-test-postgres` (postgres:16-alpine) và `apt-codex-admin-test-redis` (redis:7-alpine), bind localhost cổng tự chọn; xác nhận DB `apt_admin_test` rỗng và Redis PONG trước khi áp ba migration backend lên DB này. `test/integration/exam-round-postgres.e2e-spec.ts` chỉ chạy khi có ADMIN_TEST_DATABASE_URL trỏ localhost/apt_admin_test, tạo và xóa fixture UUID của riêng test. Hai test PostgreSQL đạt: publish thiếu/có participant, sửa giờ, từ chối đổi tên và hai request publish đồng thời (một thành công, một bị từ chối). Chưa chứng minh cạnh tranh save roster/publish, close/start, Redis grid hay HTTP/BFF. `npm run build` backend đạt.

| 2026-11-27 | P1.6 / EX2.2 / EX2.3 / QA7.3 | Codex | Khởi tạo PostgreSQL/Redis test tách biệt và chạy 2 test PostgreSQL đạt; các task chưa DONE vì thiếu các kiểm thử và luồng còn lại. |


| 2026-11-27 | EX2.12 / QA7.2 / QA7.3 | Codex | Test HTTP dùng controller/role guard thật, PostgreSQL thật và guard xác thực giả: 3 test integration đạt; kiểm 401 không có actor giả, 403 TEACHER/STUDENT, UUID/body sai 400 và PATCH ADMIN. Chưa kiểm JWT thật. Backend 93 test/16 file, typecheck/lint và build đạt; FE typecheck đạt. |

| 2026-11-27 | EX2.3 / EX3.7 | Codex | Bổ sung kiểm tra khung giờ trước publish và cho phép đường publish qua BFF; 19 test kỳ thi, 3 test PostgreSQL/HTTP, 61 test FE và lint FE đạt. Chưa có UI publish, OpenAPI hay E2E JWT thật. |

| 2026-11-27 | AD6.5 / EX2.6 | Codex | Người dùng chốt thao tác nguyên tử tại repository tài khoản và giới hạn giải nén Excel cấu hình mặc định 20 MB. Bắt đầu chuẩn bị triển khai/test; chưa DONE. |

| 2026-11-27 | AD6.5 / EX3.5 | Codex | Đưa thay role và khóa/mở khóa vào transaction repository dùng cùng advisory lock; 3 test PostgreSQL và 53 test user-admin đạt. Thêm chi tiết kỳ nối GET hiện có; 63 test FE đạt. Cần HTTP/JWT thật, theo dõi roster và review. |

| 2026-11-27 | EX2.6 | Codex | Bắt đầu parser roster và giới hạn giải nén đã chốt; phụ thuộc grid/save và kiểm thử riêng chưa hoàn tất. |

| 2026-11-27 | EX2.6 / EX2.8 | Codex | Parser roster .xlsx có giới hạn nén/giải nén, tiêu đề, công thức, kiểu ô, độ dài; 5 test unit. Redis hash gộp nguyên tử và TTL theo admin/kỳ; 3 test Redis thật. Chưa nối API và Lưu, không đánh dấu DONE. |

| 2026-11-27 | EX2.7–EX2.8 | Codex | Nối upload/grid/remove/clear role ADMIN, Multer giới hạn; đối chiếu PostgreSQL, 3 test PostgreSQL/Redis/multipart HTTP đạt (auth giả); thêm dấu hết TTL. Chưa có save, E2E JWT hay contract. |

| 2026-11-27 | P1.3 / EX2.9 | Codex | Người dùng chốt thêm bảng audit lần lưu roster và mã thao tác duy nhất trong cùng transaction. Cần triển khai migration, retry/concurrency test, đồng bộ tài liệu. |

| 2026-11-27 | EX2.9 / AD6.4 / AD6.6 | Codex | Thêm migration audit roster, operationId/khóa lưới, save transaction và retry; 8 test PostgreSQL/Redis/HTTP đạt (auth giả). Chặn Admin thao tác phiên người khác; bỏ log nhạy cảm và báo lỗi gửi email; 143 test BE liên quan + 76 test FE đạt trước thay đổi save. Cần rerun tổng và review. |

| 2026-11-27 | EX2.4 / AD6.4 | Codex | POST close, khóa kỳ khi tạo phiên và kiểm lại điều kiện trong transaction; test PostgreSQL close/start, JWT HTTP cho role STUDENT đạt. Chưa kiểm toàn bộ role matrix hoặc UI. |

| 2026-11-27 | EX2.5 / EX3.7 | Codex | API theo dõi participant sử dụng phiên gần nhất, lọc, phân trang, tổng và cờ quá hạn; 2 test PostgreSQL đạt. BFF giới hạn multipart theo stream và cho phép route roster; 65 test FE liên quan đạt. Chưa E2E hoàn chỉnh. |


### Bản review AI tách biệt — 2026-11-27

Tạo worktree detached `apt-workspace/admin-ai-review-backend` từ 7fd5cf2 và `apt-workspace/admin-ai-review-frontend` từ 8eaa9b3; sao chép nguyên diff chưa commit và file chưa theo dõi (BE 20, FE 8), kiểm lại source không đổi trong lúc sao chép. Không sao chép .env bị ignore, không sửa worktree gốc; đây là snapshot review, chưa tích hợp vào nhánh kỳ thi hay develop.

Khảo sát đầu: `CreateAiBatchUseCase` gọi LiteLLM đồng bộ, lấy nội dung item FINAL_APPROVED làm few-shot mà chưa có bằng chứng quyền nguồn; chưa có job nền/trần theo plan. `ImportQuestionBatchesController` dùng preview và gửi rows từ client khi lưu thay vì grid Redis, chưa đáp ứng F-24 và nguyên tắc Admin không chỉnh câu. `RunBatchChecksUseCase` gọi G5 trước T1/T2/T3, trái thứ tự rẻ trước. Các phát hiện này là blocker review, chưa khẳng định branch sẵn sàng tích hợp.

| 2026-11-27 | P0.5 / IT4.1 / IT4.10 | Codex | Tạo snapshot review bảo toàn worktree gốc, ghi các sai khác luồng; cần sửa và kiểm thử trước tích hợp, provider/nguồn thật chờ thông tin nhóm. |


### Kiểm tra kỳ thi và snapshot AI — 2026-11-27

- UI chi tiết/sửa kỳ, roster, tải mẫu và theo dõi participant đã nối API; kiểm thử trình duyệt Chrome với JWT, PostgreSQL và Redis thật trên môi trường riêng: tạo kỳ, tải Excel, lưu, công bố, theo dõi, lọc, sửa giờ và đóng kỳ; chặn bắt đầu phiên mới sau khi đóng. Contract OpenAPI Admin kỳ thi được sinh từ controller và ghép vào FE, vẫn là bản tạm chưa review/merge. Frontend kỳ thi: 252 test và typecheck đạt; backend: 296 test đạt khi giới hạn hai worker.
- Snapshot AI: đã chuyển thứ tự T1/T2/T3/G5, từ chối thành công nếu trạng thái batch đã thay đổi, từ chối vector embedding lỗi hoặc không tương thích; parser kiểm tra header và ô công thức. Các thay đổi chỉ nằm trong worktree review riêng, chưa tích hợp. PostgreSQL test riêng đã áp dụng 9 migration, 3 test phân công/duyệt/nhập một phần đạt; frontend snapshot 253 test, backend snapshot 381 test và typecheck đạt.
- Người dùng cho biết dùng API Gemini và tên Hydrogen, nhưng chưa xác định mã model embedding trong cấu hình và tên/quyền nguồn câu hỏi. Không chạy Gemini thật hay gửi dữ liệu thật. Tạo batch AI còn đồng bộ; import câu còn nhận rows client, chưa có grid server; worker/recovery, C2/C3 và UI/contracts cần hoàn thiện. SMTP trong snapshot AI vẫn có hành vi log/mô phỏng cũ, cần tích hợp bản sửa an toàn sau review. Toàn kế hoạch chưa hoàn thành.
- Người dùng chọn hai lượt gọi G5: chọn đáp án độc lập trước, sau đó kiểm lời giải; snapshot đã áp dụng và test provider giả xác nhận prompt đầu không có lời giải. Cần kiểm giới hạn chi phí/timeout và chạy provider thật trước khi coi G5 đạt; chưa tích hợp nhánh chính.
- Người dùng chỉ nguồn dự kiến `D:\TLCN\_data` và dự định nhập DB. Theo kế hoạch dữ liệu, thư mục này chứa pool CLOTH; D6 cho dùng nội bộ/mẫu nhỏ theo DL3 nhưng giữ `UNVERIFIED`, không cho hiển thị trực tiếp với sinh viên khi chưa xác minh quyền. Việc đưa vào DB không tự thay đổi quyền; chưa nhập hoặc gửi dữ liệu. Parser câu hỏi tại snapshot đã bổ sung chặn file giải nén trên 20 MB và test file nén giả lập; giới hạn hiện cố định, cần review cấu hình trước tích hợp.
- Snapshot AI đã có lưới riêng theo Admin, controller upload/grid/remove/clear/save và UI; khi lưu, server lấy dữ liệu từ Redis, không nhận nội dung câu từ client. Người dùng chọn mã thao tác duy nhất trên ItemBatch; đã thêm migration chỉ vào DB test và kiểm thử retry sau C2 lỗi, phân quyền, hai lần lưu đồng thời trên PostgreSQL/Redis. Cần E2E browser, template, worker/recovery, contract và review trước tích hợp.
- Người dùng chọn kết nối Gemini trực tiếp qua API tương thích OpenAI cho môi trường thử nghiệm; model sinh `gemini-flash-latest`. Hai lần gọi bằng dữ liệu giả tới endpoint gốc và endpoint tương thích đều nhận HTTP 503; chưa xác nhận kết nối thực hay model embedding đã chọn. Chế độ trực tiếp không có dự phòng LiteLLM.
- Đã cập nhật BR-08, BR-12 và endpoint mẫu trong SRS Markdown và UI; Word SRS có bản thử nghiệm đã render 69 trang, chưa kiểm tra trực quan toàn bộ nên bản chính chưa cập nhật. Diagram, schema tài liệu và contract chính thức vẫn cần đồng bộ.
- Người dùng chọn PostgreSQL job có lease. Snapshot đã nối worker cho GENERATE và CHECK, bảo vệ các transaction ghi T1/T2/T3/G5 theo lease; test PostgreSQL/provider giả xác nhận nhận job đồng thời, hết lease, token cũ, retry, sinh → C1 và import → C2. Test HTTP JWT xác nhận ADMIN được import qua lưới, TEACHER bị chặn và nội dung client giả mạo không được lưu. Cần review, kiểm thử crash/mạng, contract và tích hợp.
- Nguồn mẫu: theo lựa chọn người dùng, lấy 3–5 câu FINAL_APPROVED phù hợp từ DB và ghi ID mẫu trên câu sinh; không thêm bảng nguồn. Người dùng chịu trách nhiệm xác minh quyền dữ liệu thực tế. Đã có kết quả Gemini Hydrogen và embedding 200 với dữ liệu giả, nhưng adapter Node nhận 503 khi smoke test toàn luồng; chưa chứng minh AI thật chạy thành công.
- Người dùng chốt lô import tối đa 50 câu và 250 lượt AI/lô (bao gồm C2/C3, embedding, sinh và retry). Snapshot chia lưới tối đa 1.000 câu thành nhiều lô trong một transaction, có mã nhóm để thử lại; test 51 câu tạo 2 lô và test tranh chấp lượt thứ 250 trên PostgreSQL đạt. Đã bổ sung danh sách lô lọc trạng thái/nguồn và thống kê AI_REJECTED theo lý do/lô/người duyệt; cần contract và review liên thông.

### Cập nhật kiểm thử snapshot AI — 2026-11-27

- Đã bổ sung preview phân công theo phiên bản dữ liệu, giao lại A có lý do, hủy các câu đang chờ và giao lại B có lý do. Giao lại B ghi audit và hàng đợi thông báo trong cùng transaction; worker thử lại khi gửi lỗi và bỏ thông báo cũ nếu người nhận đã thay đổi. Chưa gửi email thật trong kiểm thử.
- Snapshot backend: 390 unit test đạt, typecheck/build đạt, lint không lỗi (3 cảnh báo). Snapshot frontend: 256 test, typecheck và lint đạt. Mười hai file integration trên PostgreSQL/Redis test riêng: 26 test đạt, gồm cạnh tranh job/quota, chia lô, phân công, hủy và giao lại B. Browser với JWT và dữ liệu giả: tải mẫu, upload câu, giả lập mất kết nối sau khi lưu và thử lại thành công.
- Các kết quả chỉ áp dụng cho hai worktree snapshot AI và worktree kỳ thi riêng; chưa hợp nhất, review liên nhánh, đồng bộ contract chính thức hoặc hoàn tất golden path A/B → C3 → import. Smoke test đầy đủ với Gemini vẫn thất bại do HTTP 503; Word SRS, sơ đồ và schema tài liệu chưa hoàn tất kiểm tra/đồng bộ. Không đánh dấu toàn kế hoạch DONE.

### Sửa các nhận xét kiểm tra Admin — 2026-11-27

- Checkout chính: thêm API thống kê lỗi theo chủ đề/kỹ năng từ câu trả lời của phiên hoàn tất và API danh sách kỳ tối giản cho báo cáo; UI chọn kỳ, truyền bộ lọc sang báo cáo/xuất và hiển thị lỗi thay vì coi 404 là rỗng. Chưa kiểm thử phép tính trên PostgreSQL thực hoặc đồng bộ OpenAPI.
- Checkout chính: giới hạn danh sách/chi tiết item cho giảng viên theo phân công ở schema hiện tại, bỏ route sinh giải thích riêng và bỏ các route clone/approve/reject cũ khỏi BFF. Kiểm thử quyền mock đạt; cần review/kiểm thử HTTP và điều chỉnh theo schema B cấp lô khi tích hợp AI.
- Snapshot AI: sửa quyền xem B theo confirmer hiện tại trên lô, đã kiểm thử PostgreSQL giao lại; trang final-check dùng chi tiết lô hiện có, chưa phải báo cáo C3 độc lập theo hợp đồng GET. Chưa ghép các snapshot vào checkout chính; các màn stub khác và API còn thiếu vẫn chưa hoàn tất.
- Kiểm tra liên quan: backend typecheck và 4 unit tests đạt, FE typecheck/lint các file và 24 tests đạt, snapshot AI 2 test PostgreSQL đạt. Cần tiếp tục triển khai và kiểm thử tích hợp, không đánh dấu hoàn tất.

### Đối chiếu năm nhóm sai lệch — 2026-11-28

- Checkout kỳ thi: kiểm UUID khi xem chi tiết; thêm xóa participant và xuất CSV/XLSX có lọc, UI có thao tác tương ứng. Khóa dòng kỳ khi xóa; chặn kỳ đóng, người đã có phiên và gỡ người cuối của kỳ đã công bố. PostgreSQL test riêng kiểm tra xuất, xóa kỳ nháp, phiên đang chạy và kỳ đóng: 4 test đạt. Chưa kiểm tra cạnh tranh xóa/bắt đầu phiên qua HTTP hoặc đồng bộ OpenAPI.
- Snapshot AI: thêm route `/teacher/tasks` và `/teacher/items` song song hợp đồng cũ, cho phép role ADMIN/TEACHER ở controller nhưng vẫn kiểm tra actor được phân công ở use-case; thêm GET báo cáo C3, đánh dấu stale và chặn import khi ngân hàng thay đổi sau marker C3. PostgreSQL test Q1–Q8 gồm stale sau import một phần: 4 test đạt. Snapshot có `PARTIALLY_IMPORTED` trong dashboard; checkout kỳ thi chưa có enum này vì chưa tích hợp schema AI.
- Snapshot AI cấu hình `AI_GENERATION_MAX_ITEMS` mặc định 20 qua validation và ConfigService, đọc cấu hình tạo job qua ConfigService; giới hạn 50 câu đã chốt là cho lô import, không tự đổi mặc định sinh. Xóa fallback Redis trùng lặp trong auth/health ở hai backend, giữ default tập trung trong cấu hình. Test unit AI 5, worker PostgreSQL 3, FE kỳ thi 3 và backend kỳ thi 27 đạt.
- Các thay đổi AI vẫn nằm trong snapshot chưa tích hợp. Endpoint C3 mới chưa có contract OpenAPI chính thức hoặc HTTP E2E; tài liệu SRS Word/diagram/schema, UI teacher và kiểm thử browser xóa/xuất còn nợ. Không coi toàn bộ Admin hoàn tất.
- Hồi quy sau thay đổi: backend kỳ thi 297 test và backend snapshot AI 392 test đạt; typecheck hai backend và lint frontend đạt. Một unit test quyền B cũ đã được cập nhật theo quy tắc Q1–Q8: B thấy từng câu sau khi A duyệt. Chưa chạy full browser hoặc contract các API mới.


### Tích hợp Admin AI — 28/11/2026

- Backend `feat/admin-ai-review` commit `9c9f59d`, PR #10; FE commit `3b8f667`, PR nháp #8. Chưa xác nhận CI/review/merge.
- Backend: `npm run build`, `format:check`, `lint` (2 cảnh báo), `typecheck`, unit 411/411, E2E tuần tự 58/58; coverage hai worker Lines 58,31%, Branch 47,21%. OpenAPI 85 operation, 0 deferred; smoke contract và kiểm tra tương thích đạt. Response Admin mới mới mô tả object tổng quát.
- Frontend: typecheck, lint (1 cảnh báo), format, build, unit và coverage 292/292; Lines 65,25%, Branch 59,06%. `node scripts/check-api-types.cjs` chưa đạt: 21 lời gọi Admin kiểu viết tay ngoài baseline. Chưa chạy E2E browser Admin.
- Kiểm kê: batchRevision đã có; outbox có hủy thông báo cũ và retry nhưng worker chưa dùng lease/lastError; `failureReason` có schema/migration, chưa thấy xử lý runtime. BR-08/BR-12 có xử lý và test kỳ thi; giới hạn giải nén 20 MB đã có. Khóa thu hồi Admin cuối dùng advisory lock; throttling vẫn fail-open Redis, chưa có fallback Map và TECH_DEBT ghi nhận fail-open; chưa thấy `MAX_EXPORT_ROWS`. Cần review/kiểm thử sâu từng hạng mục.
- Phụ thuộc: controller duyệt GV trên nhánh của Đăng chưa merge; FE PR nháp chờ hợp đồng OpenAPI chi tiết. Các con số trên là local, không phải kết quả CI.

- Tài liệu roster đã push nhánh docs/sync-roster-import-event-and-br08 tại 98b2667; không tạo PR theo yêu cầu.

- E2E trình duyệt Admin thật: BLOCKED, automatic approval review từ chối lệnh khởi động frontend test; backend test đã dừng. Chưa xác nhận pass.


### Cập nhật hợp đồng Admin — 28/11/2026

- BE `df7dfd6` PR #10: chi tiết response Admin; build, format, lint (2 cảnh báo), typecheck, 411 unit, OpenAPI coverage 85/85, contract smoke và kiểm tra breaking đều đạt local.
- FE `b4e27ed` PR #8: 21 lời gọi đã đổi sang kiểu `paths`; `check-api-types.cjs` đạt, không thêm baseline (còn 34 lời gọi cũ); typecheck, lint (1 cảnh báo), format, build, 292 unit đạt local. SHA-256 OpenAPI khớp BE. Coverage trước thay đổi kiểu: Lines 65,25%, Branch 59,06%; không đo lại.
- PR FE còn Draft: E2E trình duyệt Admin chưa chạy do lệnh khởi động FE bị automatic approval review từ chối; route GV phụ thuộc nhánh Đăng. Next.js có cảnh báo lỗ hổng cần xem xét.
- Phương chốt S23 dùng `operationId` từ snapshot backend; docs branch `e6f8467` đã push, chưa tạo PR.
