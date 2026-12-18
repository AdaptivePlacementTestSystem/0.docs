# Kế hoạch triển khai: Giao diện người dùng (Frontend Next.js)

- Slug: `frontend-ui`
- F-ID (SRS Mục IX) hoặc mô tả vấn đề: **F-08** (Student Result Dashboard), **F-09** (Báo cáo thống kê — Teacher) và giao diện cho **F-01** (đăng nhập), **F-02** (Item Bank CRUD, theo UCGV02–06), **F-03/F-04** (làm bài thi, theo UCSV02–03, 07), **F-05** (xem giải thích, UCSV05). Thêm mới ngoài SRS v2.6: **Đợt thi (`ExamRound`)** — quyết định #55.
- Phạm vi: ☑ Tiểu luận (TL)  ☐ Đặc tả Khóa luận (KL). Không làm: UCADM02/03/07, UCGV10 (quyết định #53); F-11, F-16 là KL.
- Ngày tạo kế hoạch: 2026-10-07
- Người phụ trách: _(chưa điền — người dùng sẽ điền ở `Tuan4/TRACKING_TRIEN_KHAI_FRONTEND.md`)_
- Tuần thực hiện (link): `tracking/weekly-log/Tuan-04.md` _(chưa tồn tại; sẽ tạo ở FE9.2 hoặc khi người dùng yêu cầu)_
- Tài liệu chi tiết: `Tuan4/KE_HOACH_TRIEN_KHAI_FRONTEND.md` (kế hoạch 89 task) và `Tuan4/TRACKING_TRIEN_KHAI_FRONTEND.md` (theo dõi). File này là bản tóm tắt theo mẫu của dự án.

## 1. Tham chiếu bắt buộc

- SRS: Mục III (kiến trúc, Frontend Next.js), IX (F-ID), X (API Contract), XI (stack), XII (lộ trình: Frontend Tuần 9–10), XV.3 (item protection), XV.4 (RBAC), XV.5 (state machine Redis).
- Đặc tả Use Case: `20260922_MoHinhHoaYeuCau.docx` — UCSV01–07, UCGV01–10, UCADM01–07.
- Class Diagram liên quan: `TestSession`, `SessionResponse`, `LanguageProfile`, `ClassReport`, `Item`, `User` (xem `Mo_ta_So_do_Lop_ClassDiagram.md`). `ExamRound` **chưa có** trong Class Diagram ⇒ cần cập nhật diagram khi BE-X19 được làm (hỏi người dùng trước; diagram giữ tiếng Anh).
- Interface/pattern có sẵn cần tuân theo: Frontend **không** tính CAT; BFF proxy; kiểu API sinh từ OpenAPI.
- Tiêu chí rubric bị ảnh hưởng: TC2.1 (đổi thiết kế so với SRS — #55 phải vào weekly-log), TC2.3 (AI_USAGE_LOG), TC2.4 (repo tách ⇒ gom số liệu 2 repo), TC2.5 (test/coverage — chỉ ghi số đo thật).

## 2. Thiết kế OOP dự kiến

- Class/Interface mới hoặc bị sửa: Frontend dùng hàm/kiểu TypeScript, không có lớp domain CAT. Thành phần chính: `ApiClient` (+ `ApiError`), `endpoints.ts`, `CurrentUser`, hook TanStack Query theo tài nguyên, `QuestionCard`, `ExamTimer`. Phía Backend (không làm ở kế hoạch này): `ExamRound` entity và repository (BE-X19).
- Pattern áp dụng và lý do:
  - **Anti-corruption layer** (`lib/api/*`): một nơi duy nhất biết tên route/hình dạng JSON ⇒ đổi route BE chỉ sửa một chỗ.
  - **BFF/Proxy** (Next route handler): giữ token ngoài tầm JS trình duyệt.
  - **Discriminated union** cho `next-item` (`item` / `finished` / `error`).
  - **Feature folders** (`features/{auth,exam,result,history,items,reports,exam-rounds}`) để 4 nhánh FE4–FE7 làm song song không đụng nhau.
- Điểm mở rộng cho KL: i18n (chuỗi gom `messages/vi.ts`); biểu đồ qua một lớp bọc; `Language Profile v2`/radar mở rộng (F-13) và chống gian lận (F-16) **chưa làm**, chỉ không thiết kế chặn đường.
- Rủi ro "khó update về sau" đã lường trước:
  - Lệch hợp đồng FE↔BE khi BE đang sửa nhiều ⇒ mock theo hợp đồng + bảng đối chiếu (FE2.8, FE8.1).
  - Mock chứa dữ liệu thật ⇒ cấm dùng câu hỏi thật từ CLOTH (giấy phép chưa rõ, repo public).
  - Lộ đáp án qua UI ⇒ kiểu `ExamItem` không có trường đáp án; test chặn hồi quy (FE4.12).
  - `ExamRound` làm đổi hành vi "thi kín" ⇒ mặc định tắt, cờ chụp vào phiên (#55).

## 3. Câu hỏi cần chốt & Quyết định

> Toàn bộ quyết định đã chốt ngày 2026-10-07 và ghi tại `DECISIONS_LOG.md` #48–#57. Bảng dưới trỏ lại để đúng mẫu.

| # | Câu hỏi | Phương án đã đưa ra & đánh đổi (trade-off) | Quyết định | Lý do chọn | Ngày chốt | Đã nhắc ở báo cáo tuần nào |
|---|---|---|---|---|---|---|
| 1 | Vị trí repo, trình quản lý gói (Q-F1, Q-F18) | Xem `DECISIONS_LOG` #48 | Repo riêng `D:\TLCN\frontend`, npm | Khớp #34 | 2026-10-07 | _(chưa)_ |
| 2 | Bộ công nghệ giao diện (Q-F2, F5–F9, F14, Nhóm II) | #49 | App Router, Tailwind+shadcn/ui, Recharts, TanStack Query, RHF+zod, tiếng Việt, Vitest+MSW+Playwright | Khớp SRS, nhẹ | 2026-10-07 | _(chưa)_ |
| 3 | Lưu token (Q-F3) | #50 | BFF + cookie httpOnly | Chống XSS lấy token | 2026-10-07 | _(chưa)_ |
| 4 | Nguồn kiểu API (Q-F4) | #51 | Swagger ở BE + openapi-typescript | Một nguồn sự thật | 2026-10-07 | _(chưa)_ |
| 5 | Thời gian còn lại + phiên dở dang (Q-F10, Q-F11) | #52 | `expiresAt` từ server; `GET /sessions/active` | Nguồn sự thật ở server | 2026-10-07 | _(chưa)_ |
| 6 | Phạm vi UC (Q-F12b) | #53 | Bỏ UCADM02/03/07, UCGV10 | Không có endpoint BE; vượt khối lượng | 2026-10-07 | _(chưa)_ |
| 7 | Tiến độ (Q-F13) | #54 | Bắt đầu Tuần 5 với mock | Trải đều việc | 2026-10-07 | _(chưa)_ |
| 8 | Phản hồi từng câu theo đợt thi (Q-F12a, Q-F23–28) | #55 | `ExamRound`; đúng/sai + đáp án + giải thích AI; Teacher+Admin; cờ chụp vào phiên | Nhu cầu của người dùng; **khác khuyến nghị** AI ở nội dung phản hồi | 2026-10-07 | _(chưa)_ — **bắt buộc nhắc** (TC2.1) |
| 9 | Từ chối câu hỏi có lưu lý do không (BE-X18) | #56 | Không lưu lý do (phương án C) | Không đổi schema; chấp nhận lệch UCGV05 4b | 2026-10-07 | _(chưa)_ |
| 10 | Bật/tắt `cacheComponents` & `partialPrefetching` của Next 16.4 (FE1.2) | #57 | Tắt cả hai | Hợp BFF/cookie; giảm độ phức tạp | 2026-10-07 | _(chưa)_ |

## 4. Kế hoạch test

- Unit test: map enum→tiếng Việt, `ApiError`, union `next-item`, định dạng số θ/SE/CI, validator biểu mẫu câu hỏi (biên `irt_b`).
- Component/Integration test (RTL + MSW): từng trang theo kịch bản mock (thi trơn, dừng sớm, hết giờ, 409, mất mạng, hết quyền).
- E2E (Playwright): luồng chính SV; F5 giữa câu; đóng tab rồi "Tiếp tục"; hết giờ; mất mạng; Teacher duyệt câu; xuất CSV.
- Case đặc biệt: cờ phản hồi tắt ⇒ DOM không chứa đúng/sai/đáp án/giải thích; bật ⇒ giải thích chậm/lỗi vẫn đi tiếp được; response `next-item` không chứa khóa `correct*`; double-click nộp chỉ gửi 1 request; 409 không hiện lỗi.
- Không bịa số liệu coverage/Lighthouse; chỉ ghi số đo thật hoặc "N/A".

## 5. Trạng thái

- [x] Đang lên kế hoạch (Mục 1–2 đã điền, mọi câu hỏi mở ở Mục 3 đã được hỏi và chốt)
- [x] Đang code (FE1 xong 2026-10-07)
- [ ] Test pass
- [ ] Đã merge — commit/PR:
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` _(dòng 2026-10-07 phiên 2; cần dòng bổ sung cho phiên thực thi FE0)_
- [ ] Đã nhắc trong `tracking/weekly-log/Tuan-XX.md` tương ứng (bắt buộc: Mục 3 có quyết định, đặc biệt #55)
