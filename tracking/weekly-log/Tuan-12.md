# Tuần 12 (30/11 – 06/12/2026)

## Thành viên tham gia & vai trò tuần này
- **Phương:** Thiết lập/đồng bộ GitHub Actions CI/CD kết nối triển khai lên môi trường Staging và Production (VPS); sửa lỗi kết nối AI Gateway (chốt kiến trúc lai Gemini + Groq, nâng giới hạn sinh lô lên 50 câu, gom nhóm & resume G5); hoàn thiện và chạy kiểm thử UAT phân hệ Auth & Admin (`AUTH_001..AUTH_012`, `ADM_001..ADM_035`), bổ sung UI popup quản lý lô và so sánh câu nghi trùng.
- **Đăng:** Thực hiện kiểm thử UAT phân hệ Student & Teacher (`STU_001..STU_025`, `TCH_001..TCH_022`, tổng 47 TC) và ghi nhận/sửa các defect phát sinh (`DEF-021..DEF-026`); nghiên cứu, mô phỏng và tối ưu lại thuật toán CAT–Rasch 1PL (chốt `DC-46`: điều chỉnh ngưỡng dừng `CAT_SE_THRESHOLD` từ `0.35` lên `0.45`, bổ sung điều kiện hội tụ `ΔSE < 0.01` trong 3 câu liên tiếp cho Outlier Early Stop).

## Công việc đã hoàn thành
- [x] **CI/CD & Kết nối môi trường Staging / Production (Phương):** Đồng bộ GitHub Actions CI & deploy VPS (`caf73b7`, `3590718` trên BE; `ce40c9f` / PR `#15` trên FE); cấu hình `JWT_SECRET >= 32` ký tự, biến E2E PostgreSQL/Redis, vá lỗ hổng critical `cross-spawn` trong lockfile.
- [x] **Sửa lỗi kết nối AI API, bổ sung Groq & nâng lô sinh câu hỏi lên 50 câu (Phương):**
  - Nối `ai-explainer` (`GeminiFlashProvider`) qua `llm-gateway` thật (bỏ stub, `DG-02`), gỡ khung "Ghi chú sư phạm" giả trên UI (`DG-01`, `bd8537d` / PR `#17`).
  - Chốt kiến trúc AI lai **Gemini** (`gemini-3.5-flash-lite` + `gemini-embedding-001`) + **Groq** (`GROQ_API_KEY`, `GROQ_MODEL=openai/gpt-oss-20b`) cho kiểm tra độc lập G5, gom nhóm G5 tối đa 5 câu/lượt, nâng giới hạn sinh lô AI lên **50 câu/lô** (`AI_GENERATION_MAX_ITEMS=50`, chia đợt 10 câu/lượt) (`d86c7d9` / PR `#18`, `e6b2f97` / PR `#19`, `1e4a5ca` trên BE; `e98f266` / PR `#16` trên FE).
  - Sửa lỗi 429 OTPM ở G5 bằng cơ chế resume câu đã check + giãn nhịp `AI_CHECK_DELAY_MS`, chuẩn hóa nhãn `skill`/`cefrTarget`, chuyển 4 form quản lý lô sang popup modal, dịch 20 mã kết quả kiểm tra C1/C2/C3 sang tiếng Việt, phân trang chi tiết lô 10 câu/trang và bổ sung popup so sánh song song 2 câu nghi trùng cho cả Admin và GV A/B (`b2da8fc` / PR `#17`, `b14d918` trên FE; thay đổi popup so sánh 06/12 đang ở local chờ commit).
- [x] **Kiểm thử phân hệ Auth & Admin (Phương):**
  - Chạy bộ kiểm thử đơn vị local đạt **497/497 unit tests PASS** trên BE (02/12, Lines **69,13%** / Branches **56,31%**, `lint` 0 lỗi, `typecheck` 0 lỗi).
  - Thực hiện kiểm thử UAT **47 TC** thuộc luồng Auth (12/12 Pass) và Admin (33/35 Pass, 2 Fail: `ADM_029`, `ADM_035` tương ứng các defect đang theo dõi `DEF-004`, `DEF-005` trong `docs-repo/testing/DEFECT_LOG.md`), cập nhật `docs-repo/testing/cases/admin.yaml` và xuất `TLCN_TestCases.xlsx` (`bc2be37`, `949ef4c`).
- [x] **Kiểm thử phân hệ Student & Teacher (Đăng):**
  - Chuẩn hóa và chạy UAT thực tế **47 TC** gồm 25 TC Student (`STU_001..STU_025`) và 22 TC Teacher (`TCH_001..TCH_022`) (`e78d806`, `0e74e20`, `18a4607`, `ee5eaa7` / PR `#19` trên `docs-repo`).
  - Ghi nhận và khắc phục các defect phát sinh trên BE/FE (`DEF-021..DEF-026`, gồm sửa trùng khi edit item, session timeout, mã lỗi `403 NOT_IN_ROUND`, đồng bộ UI `SE < 0.45`, route `/student/results/[sessionId]/review` — `e5fe8bf`, `f6fd787`, unit test local đạt BE 520/520, FE 326/326; chờ review/merge PR vào `develop`).
- [x] **Tối ưu thuật toán CAT–Rasch 1PL (Đăng):**
  - Chứng minh toán học và mô phỏng `N = 200` thí sinh ảo (Randomized Top-5, max 25 câu): ở Rasch 1PL, ngưỡng cũ `SE < 0.35` kích hoạt `0%` trong trần 25 câu; điều chỉnh sang `SE < 0.45` giúp số câu TB còn **17,29–17,64 câu** (đạt `M6 ≤ 20`), tỉ lệ dừng `SE < ngưỡng` đạt **91,5%–96,5%** (đạt `M7 ≥ 85%`), độ chính xác `CEFR ±1` đạt **100%**.
  - Chốt quyết định `DC-46` (`20261203_QUYET_DINH_CHOT_NGUONG_SE_045.md`, PR `#18` trên `docs-repo`), đồng thời bổ sung điều kiện hội tụ `ΔSE < 0.01` trong 3 câu liên tiếp cho nhánh **Outlier Early Stop** trong `CheckStoppingCriterionUseCase` khớp SRS Mục 4.5 và kiểm chứng thực tế qua `STU_015` (`DEF-026`).

## Đối chiếu với khối lượng cam kết (Bước 3 / `tracking/COMMITMENT_BASELINE.md`)
- % hoàn thành tuần này so với kế hoạch: N/A (chưa đo định lượng % tổng thể vì `COMMITMENT_BASELINE.md` chưa ký chính thức; các hạng mục trọng tâm tuần 12 về CI/CD Staging/Prod, ổn định AI Gateway, tối ưu CAT và UAT 4 luồng Auth/Admin/Teacher/Student đều đã triển khai).
- Lệch kế hoạch (nếu có) & lý do: Một số nhánh sửa lỗi UAT và popup so sánh nghi trùng (06/12) còn chờ review chéo / merge vào `develop` và re-test trên Staging; còn 2 TC Admin Fail (`ADM_029`, `ADM_035`).

## Vướng mắc / rủi ro phát sinh
- **Giới hạn Free Tier AI API (đã xử lý bằng phương án lai):** `gemini-2.5-flash` trả 404 với tài khoản AI Studio mới và `gemini-flash-latest` giới hạn chặt (~5 RPM/20 RPD), phát sinh 429 OTPM ở G5 → đã chuyển sang kiến trúc lai Gemini + Groq (`openai/gpt-oss-20b`), gom nhóm G5 (5 câu/lượt) và cơ chế resume khi retry.
- **Defect UAT còn mở / chờ verify:** Còn 2 TC Admin đang Fail (`ADM_029`, `ADM_035`; các defect `DEF-004`, `DEF-005` trạng thái Open trên nhánh `feat/auth-admin-testcases`) và các bản vá Student/Teacher (`DEF-021..DEF-026`) đang ở trạng thái Fixed chờ review/merge PR và re-test tổng thể trên Staging.
- **Cảnh báo Gate G1 & hồ sơ xác nhận GVHD:** `COMMITMENT_BASELINE.md` trong tracking vẫn ghi trạng thái chưa ký; các báo cáo tuần cần có xác nhận chính thức từ GVHD.
- **Nợ đồng bộ tài liệu cuối kỳ:** Các bản Word (`SRS_TLCN_v3.0.docx`, `20261016_MoHinhHoaYeuCau.docx`) và sơ đồ XMI/ảnh PNG cần hoàn thiện đồng bộ cuối cùng trước khi nộp báo cáo Tiểu luận.

## Thay đổi thiết kế & lý do
- **02/12/2026 (`DG-01` → `DG-04`, `DECISIONS_LOG.md`):** Gỡ khung "Ghi chú sư phạm" giả trên UI (ngoài phạm vi SRS Tiểu luận); nối `ai-explainer` qua `llm-gateway` thật; hoãn nhật ký kiểm toán nâng/thu hồi Admin (`UCADM09`) sang Khóa luận; chốt ngưỡng lọc trùng T2 (`0.65`/`0.85`) và T3 (`0.90`).
- **03/12/2026 (`DC-46`, `docs-repo/decisions/20261203_QUYET_DINH_CHOT_NGUONG_SE_045.md`):** Điều chỉnh ngưỡng dừng `CAT_SE_THRESHOLD` từ `0.35` lên `0.45` cho giai đoạn Tiểu luận (Rasch 1PL, giữ `CAT_MAX_ITEMS = 25`), bảo toàn ngưỡng `0.35` cho Khóa luận (IRT 2PL); bổ sung điều kiện hội tụ `ΔSE < 0.01` trong 3 câu liên tiếp cho Outlier Early Stop.
- **04/12/2026 (`DECISIONS_LOG.md`):** Chốt kiến trúc AI lai **Gemini + Groq**, nâng giới hạn sinh lô AI lên **50 câu/lô** (chia đợt 10 câu), gom nhóm G5 tối đa 5 câu/lượt và bổ sung resume + `AI_CHECK_DELAY_MS` để vượt giới hạn Free Tier và ngưỡng timeout 100s ở C3.
- **06/12/2026 (`DECISIONS_LOG.md`):** Bổ sung popup so sánh song song 2 câu nghi trùng cho cả Admin và GV A/B; bổ sung ngoại lệ đọc trong `TeacherItemAccess.assertAllowed` cho câu được tham chiếu làm `suspectedDuplicateId` của câu được giao (giữ nguyên BR-16 ở `allowedIds`).

## Nợ đồng bộ tài liệu
- Cập nhật đồng bộ bản chính `SRS_TLCN_v3.0.docx`, `20261016_MoHinhHoaYeuCau.docx` (gồm `DC-46` ngưỡng `SE < 0.45`, kiến trúc AI lai Gemini/Groq, giới hạn 50 câu/lô, ngoại lệ đọc câu nghi trùng BR-16) và xuất lại các ảnh sơ đồ UML/Class/Sequence cần thiết.
- Hợp nhất kết quả UAT từ nhánh `feat/auth-admin-testcases` và `develop` vào 1 bản `TLCN_TestCases.xlsx` & `DEFECT_LOG.md` thống nhất sau khi re-test xong các defect.
- Cập nhật bảng tổng hợp `0.docs/tracking/TRACKING.md` sau khi chạy CI trên `develop`/`main`.

## Cập nhật AI Usage Log tuần này?
- [x] Đã cập nhật `0.docs/tracking/AI_USAGE_LOG.md` cho các phiên làm việc trong tuần (02/12, 04/12, 06/12/2026) và `docs-repo/tracking/AI_USAGE_LOG.md` (03/12/2026).
- Tóm tắt phạm vi AI hỗ trợ tuần này: Hỗ trợ sửa lỗi kết nối AI Gateway (Gemini + Groq, G5 batching/resume), nâng lô 50 câu, UI popup & tiếng Việt hóa mã kiểm tra, popup so sánh nghi trùng, kiểm thử UAT và đồng bộ tài liệu/quyết định `DC-46`.

## Kế hoạch tuần tiếp theo (Tuần 13)
- Re-test và đóng toàn bộ các defect còn mở / chờ verify sau UAT (Auth, Admin, Teacher, Student); merge hoàn tất các nhánh sửa lỗi vào `develop` và xác minh chạy ổn định trên Staging/Production.
- Hoàn thiện đồng bộ bộ tài liệu thiết kế cuối kỳ (`SRS_TLCN_v3.0.docx`, `20261016_MoHinhHoaYeuCau.docx`, sơ đồ UML/Class/Sequence), tổng hợp báo cáo Tiểu luận chuyên ngành và chuẩn bị slide bảo vệ.

## Xác nhận
- Sinh viên: _____________ Ngày: _______
- GVHD (chữ ký/email xác nhận): _____________ Ngày: _______
