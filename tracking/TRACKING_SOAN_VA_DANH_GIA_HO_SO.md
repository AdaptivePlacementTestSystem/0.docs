# Tracking soạn hồ sơ & Tự đánh giá theo Rubric CNPM V2-1

> **Mục đích:** Theo dõi tiến độ soạn thảo, đóng gói, nộp lên cổng `projects-fit.hcmute.edu.vn` và tự chấm điểm đối chiếu từng tiêu chí/Gate trong `D:\Rubric_Do_An_Mon_Hoc_CNPM_V2-1.docx`.
> **Nguyên tắc:** Chỉ ghi số liệu đã kiểm chứng thực tế; mục chưa diễn ra hoặc chưa đo ghi rõ `Chưa đo` / `Chờ bảo vệ`. Không tự đánh dấu đã duyệt khi chưa thấy xác nhận thực tế trên cổng.
> **Cập nhật lần cuối:** `2026-12-23` (đối chiếu trực tiếp cổng FIT-HCMUTE topic `314`).

---

## 1. Bảng Tracking 15 hạng mục nộp trên cổng FIT-HCMUTE

> **Ký hiệu trạng thái:** ✅ Xong · 🔄 Đang làm · ⬜ Chưa làm · ⚠️ Khẩn / Cần chú ý · ➖ Không áp dụng

| Thứ tự làm | Hạng mục trên cổng | Hạn nộp | Cần GVHD duyệt? | Phụ trách | Soạn Markdown | Đóng gói File (≤ 5 MB) | Đã nộp cổng | GVHD xác nhận | Ghi chú / Rủi ro cần xử lý |
|---|---|---|---|---|---|---|---|---|---|
| *Đã xong* | **BC Tuần 1 → 14** | `16/09–16/12` | Có | Đăng & Phương | ✅ | ✅ | ✅ | ✅ | 14/14 tuần `Đã duyệt` trên cổng |
| *Đã xong* | **Mục 1:** Mục tiêu của đề tài | `16:44 30/12` | Có | Phương / Đăng | ✅ | ✅ | ✅ | ✅ | Đã khóa (`17/12`) |
| *Đã xong* | **Mục 2:** Phạm vi thực hiện của đề tài | `16:46 30/12` | Có | Phương / Đăng | ✅ | ✅ | ✅ | ✅ | Đã khóa (`17/12`) |
| *Đã xong* | **Mục 4:** Bản cam kết sản phẩm & bộ metric | `16:49 30/12` | Có | Đăng / Phương | ✅ | ➖ | ✅ | ✅ | Đã khóa (`17/12`) — Gate `G1` đạt |
| **1 (Khẩn)** | **BC Tuần 15** | **`23/12` (Quá hạn)** | Có | Phương / Đăng | 🔄 | 🔄 (`3,07 MB`) | ⬜ | ⬜ | Tạm pending theo yêu cầu SV (`BC_Tuan15_BaoCaoTienDo_NoiDung.md` & `BC_Tuan15_BaoCaoTienDo_Nhom06.docx`) |
| **2** | **Mục 5:** Link GitHub Public (4 repo) | `16:50 31/12` | Không | Phương & Đăng | ✅ | ➖ | ⬜ | ➖ | 4/4 repo đã `PUBLIC`, `gitleaks` 0 secret thật (`Muc05_LinkRepositoryGitHubPublic_NoiDung.md`) |
| **3** | **Mục 3:** Bảng phân công công việc | `16:48 31/12` | Không | Đăng & Phương | ⬜ | ⬜ | ⬜ | ➖ | Cần kèm link tài liệu & kết quả thực hiện của từng người |
| **4** | **Mục 6:** Nhật ký sử dụng AI (`AI_USAGE_LOG`) | `22:32 31/12` | Không | Phương & Đăng | ⬜ | ⬜ | ⬜ | ➖ | Đã chốt tên **Huỳnh Hoài Phương** cho 6 dòng `20–23/12`; tạm pending đóng gói cuối cùng chờ xong hết các mục |
| **5** | **Mục 12:** Danh mục TLTK (`[Ngoại ngữ]`) + Turnitin | `22:36 31/12` | Không | Đăng / Phương | ✅ | ✅ (`1,44 MB`) | ⬜ | ➖ | Đã xong `Muc12_DanhMucTaiLieuThamKhao_Va_Turnitin_{NoiDung.md, Nhom06.zip}` (`1,44 MB`) |
| **6** | **Mục 7:** SRS/SDD & 6 loại sơ đồ | `22:33 31/12` | Không | Đăng / Phương | ✅ | ✅ (`3,55 MB`) | ⬜ | ➖ | Đã xong `Muc07_DacTaSRS_SDD_Va_6SoDoThietKe_{NoiDung.md, Nhom06.zip}` (`3,55 MB`, 32 tệp) |
| **7** | **Mục 8:** Phân tích tĩnh, quét secret, convention | `22:34 31/12` | Không | Phương | ⬜ | ⬜ | ⬜ | ➖ | Đã đủ 5 file log trong `static-analysis/` + `CODING_CONVENTION.md` + `TECH_DEBT.md` |
| **8** | **Mục 9:** Kiểm thử, 101 TC, coverage, defect | `22:34 31/12` | Không | Đăng & Phương | ✅ | ✅ (`0,30 MB`) | ⬜ | ➖ | Đã xong `Muc09_HoSoKiemThu_TestCase_Coverage_Defect_{NoiDung.md, Nhom06.zip}` (`0,30 MB`, 4 tệp) |
| **9** | **Mục 10:** Pipeline CI/CD, lịch sử deploy, link MT | `22:35 31/12` | Không | Phương | ⬜ | ⬜ | ⬜ | ➖ | Workflows `.yml`, UptimeRobot `73,60h`/`82,75h`, link Prod/Staging, Rollback runs |
| **10** | **Mục 11:** Báo cáo thực nghiệm người dùng (`TC2.7`) | `22:35 31/12` | Không | Đăng & Phương | ✅ | ✅ (`0,06 MB`) | ⬜ | ➖ | Đã xong `Muc11_BaoCaoThucNghiemNguoiDung_TC27_{NoiDung.md, Nhom06.zip}` (`0,06 MB`, 9 tệp) |
| **11 (Nộp sớm)** | **Mục 14:** Báo cáo cuối cùng (`.pdf`) | **`09:54 31/12`** | **Có** | Đăng & Phương | ⬜ | ⬜ | ⬜ | ⬜ | ⚠️ **File hiện tại `7,49 MB` > `5 MB`!** Phải nén ≤ 5 MB & nộp trước `29/12` để GVHD duyệt |
| **12 (Hỏi GVHD)** | **Mục 13:** Minh chứng kết quả nổi bật (`TC6`) | `22:36 31/12` | **Có** | Đăng & Phương | ➖ | ➖ | ⬜ | ⬜ | Nhóm đã bỏ TC6 ngày 22/12; xác nhận GVHD có bỏ trống hay ghi chú đóng mục |

---

## 2. Bảng kiểm soát 10 Quy tắc chặn điểm (Gates G1–G10 — Mục 7 Rubric V2-1)

| Gate | Điều kiện bị chặn | Hệ quả nếu vi phạm | Trạng thái hiện tại (`23/12`) | Hành động khóa Gate |
|---|---|---|---|---|
| **G1** | Chưa chốt bản cam kết sản phẩm & metric trước 50% thời gian / bộ môn đánh giá không đạt | Không đủ điều kiện bảo vệ | ✅ Đạt trên cổng | Mục 4 đã được GVHD xác nhận (`17/12`) |
| **G2** | Tần suất báo cáo tiến độ < 0,5 lần/tuần theo sổ GVHD | Giảm 1 mức TC2.2 & TC2.4 | ✅ Đạt (14/15 đã duyệt) | Nộp nốt BC Tuần 15 ngay `23/12` để đạt `15/15` |
| **G3** | Không nộp `AI_USAGE_LOG` và không nộp bản cam kết không dùng AI | TC2.3 tối đa Mức 2 (≤ 2,75đ) | 🔄 Đã có file, chưa nộp cổng | Nộp lên Mục 6 trước `30/12` |
| **G4** | `AI_USAGE_LOG` mâu thuẫn lịch sử Git hoặc phần trả lời vấn đáp | TC2.3 = 0đ + kích hoạt Mục 6 | ⚠️ Cần hoàn thiện 3 dòng cuối | Điền tên SV & SHA cho dòng `20–23/12`, tập giải thích code AI |
| **G5** | Không có test tự động và không có tài liệu test thủ công | TC2.5 tối đa Mức 1 (≤ 1,75đ) | 🔄 Đã có đủ, chưa nộp cổng | Nộp lên Mục 9 trước `30/12` |
| **G6** | Không có pipeline CI/CD chạy được tại thời điểm bảo vệ | TC2.6 tối đa Mức 2 (≤ 2,75đ) | 🔄 Đang xanh, chưa nộp cổng | Nộp lên Mục 10 + giữ Staging/Prod & CI xanh đến `18/01` |
| **G7** | Không có thực nghiệm với người dùng thực tế | TC2.7 tối đa Mức 1 (≤ 1,75đ) | 🔄 Đã xong `N=10` V1→V2, chưa nộp | Nộp lên Mục 11 trước `30/12` |
| **G8** | Repo không cấp quyền hội đồng hoặc không build được từ mã nguồn nộp | Giảm 1 mức TC2.2 & TC2.4 | ⚠️ **Chưa mở Public** | Mở Public cả 4 repo (gồm `shared-types`) + test build sạch + nộp Mục 5 |
| **G9** | Sản phẩm không tương xứng khối lượng/thời gian/2 SV đã đăng ký | TC2.2 tối đa Mức 2 | ✅ Đạt (`16/16 PASS`) | Minh bạch đóng góp 50/50 ở Mục 3 & demo đủ 5 phân hệ |
| **G10** | Kết luận vi phạm đạo văn từ V2 trở lên (Mục 6) | 0đ TC2 (V2) hoặc 0đ cả đồ án (V3/V4) | ⚠️ Chờ kiểm tra tại buổi bảo vệ | Ôn vấn đáp kỹ cả 2 thành viên (xem Bảng 4 bên dưới) |

---

## 3. Bảng Tự đánh giá & Chấm thử theo Rubric V2-1 (Thang 100 điểm)

> **Quy tắc chấm theo Rubric V2-1:** Thiếu minh chứng cho tiêu chí nào → tiêu chí đó **không được xếp từ Mức 4 trở lên**. Các tiêu chí chưa diễn ra (`TC3`, `TC5`) để trạng thái `Chờ bảo vệ 18/01`.

| Tiêu chí | Điểm tối đa | Điều kiện cốt lõi Mức 5 (90–100%) | Minh chứng & Số đo thực tế hiện có | Mức tự đánh giá (khi nộp đủ cổng) | Điểm dự kiến | Khoảng trống / Việc cần làm để giữ Mức 5 |
|---|---|---|---|---|---|---|
| **TC1.** Tính thực tiễn & hiểu biết vấn đề | **10** | ≥ 3 bên liên quan hoặc ≥ 30 phiếu; ≥ 3 giải pháp so sánh; ≥ 5 KPI chốt Bước 3 | `36` phiếu SV hợp lệ; so sánh `4` giải pháp; `11` KPI (`M1–M11`) đã duyệt ở Mục 1 & 4 | Mức 5 | *Chờ chấm* | Nhớ rõ số liệu khảo sát `N=36` và lý do chọn Rasch 1PL khi hội đồng hỏi |
| **TC2.1.** Phân tích, đặc tả & thiết kế | **10** | 100% UC có AC; ≥ 4 loại sơ đồ khớp 100% mã nguồn; ≥ 5 NFR định lượng; có lý do đổi thiết kế | `30/30` UC có AC; `6` loại sơ đồ đã đồng bộ `main` (16/12); `5+` NFR; `DECISIONS_LOG.md` | Mức 5 | *Chờ chấm* | Nộp đủ Mục 7; kiểm tra lại 5 điểm ngẫu nhiên sơ đồ ↔ code để khớp 100% |
| **TC2.2.** Hoàn thiện sản phẩm & khối lượng | **10** | 100% chức năng cam kết; chạy Prod/Staging công khai có người dùng thật; demo 0 lỗi chặn | `16/16` cam kết `PASS`; `101/101` UAT Pass; Prod `587/587` câu sạch `OBS-03`, `35/35` phiên thật | Mức 5 | *Chờ chấm* | Mở Public repo (G8); diễn tập demo trực tiếp không lỗi trên Prod/Staging |
| **TC2.3.** Làm chủ & kiểm soát AI | **5** | `AI_USAGE_LOG` đối chiếu được SHA; giải thích 100% ≥ 5 vị trí code AI; ≥ 5 lỗi AI kèm phân tích; có quy trình kiểm soát | `408+` dòng log khớp SHA; `32` lỗi AI đã phân tích; quy trình 4 bước | Mức 4–5 *(phụ thuộc vấn đáp)* | *Chờ chấm* | Nộp Mục 6; hoàn thiện tên SV 3 dòng cuối; thuộc lòng ≥ 5 lỗi AI tiêu biểu |
| **TC2.4.** Chất lượng mã nguồn & QLCL | **10** | 0 lỗi lint; 0 Blocker/Critical; trùng lặp ≤ 3%; ≥ 90% tuần có commit; ≥ 90% PR có review; 0 secret | `oxlint`/`eslint` `0/0`; `CodeQL` `0`; `jscpd` BE `2,85%`/FE `2,44%`; `gitleaks` `0`; PR review `99,0%`; tuần có commit `12/15 = 80%` (`100%` từ khi lập Git) | Mức 4–5 | *Chờ chấm* | Nộp Mục 5 & 8; lưu ý giải trình trung thực W37–W39 là giai đoạn khảo sát/SRS trước khi lập Git (không viết lại lịch sử) |
| **TC2.5.** Kiểm thử phần mềm | **5** | ≥ 4 tầng test; coverage lõi ≥ 70%; tự động hóa ≥ 70%; 100% pass CI cuối; 0 Critical/Blocker | `4` tầng test; coverage tổng `80,11%` (`7/7` lõi ≥ 70%); tự động hóa `92,35%` (`1.220` ca); `100%` CI pass; `11/11` defect `Verified` | Mức 5 | *Chờ chấm* | Nộp đủ Mục 9; giữ CI nhánh `main` xanh 100% |
| **TC2.6.** Triển khai CI/CD & vận hành | **5** | ≥ 6 chặng; build xanh ≥ 90%; ≥ 10 lần deploy; ≤ 15 phút; rollback + health check/alert | `5–6` chặng + `rollback.yml` đã chạy thật; `< 10` phút; UptimeRobot `73,60h` Prod & `82,75h` Staging (`100%`); `main` xanh `100%` (toàn lịch sử PR ~`80,8%`) | Mức 4–5 | *Chờ chấm* | Nộp đủ Mục 10; chụp bổ sung bằng chứng cấu hình Alert UptimeRobot (nếu chưa có ảnh) |
| **TC2.7.** Thực nghiệm người dùng & cải tiến | **5** | ≥ 10 người dùng thật; task success ≥ 90%; SUS ≥ 80; ≥ 1 vòng cải tiến có đo lại trước–sau | `N=10` SV thật ghép cặp V1→V2; task success `100%`; dễ dàng `74,0% → 97,5%`; SUS `83,75 → 85,00`; `I1–I5` | Mức 5 | *Chờ chấm* | Nộp đủ Mục 11 |
| **TC3.** Chất lượng bài thuyết trình | **10** | Sai lệch thời gian ≤ 5%; demo trực tiếp trên MT thật 0 lỗi; slide có CI/CD, coverage, TC2.7 | *Chưa thực hiện — chuẩn bị từ `01/01/2027`* | Chờ bảo vệ `18/01` | *Chưa đo* | Làm slide + diễn tập bấm giờ & demo trực tiếp |
| **TC4.** Tổng hợp kiến thức, luận văn & TLTK | **10** | Mạch lập luận chặt; ≥ 5 TLTK ngoại ngữ; trùng lặp ≤ 20%; 0 lỗi chính tả/định dạng; 100% hình/bảng dẫn chiếu | `22/24` TLTK ngoại ngữ (`91,7%`); Turnitin **`9,0%`** (`#DLC-SUB-1003`); `158` trang, `0` lỗi tham chiếu, `0` trang trắng | Mức 5 | *Chờ chấm* | **Nén PDF `7,49 MB → ≤ 5 MB`**, nộp Mục 12 & 14 sớm để GVHD duyệt |
| **TC5.** Trả lời câu hỏi hội đồng | **15** | Đúng trọng tâm ≥ 90%; kỹ thuật ≥ 95%; giải thích được phần AI; nêu được hạn chế & hướng khắc phục | *Chưa thực hiện — bảo vệ `18/01/2027`* | Chờ bảo vệ `18/01` | *Chưa đo* | Ôn tập kỹ theo Bảng 4 bên dưới |
| **TC6.** Các kết quả nổi bật *(không bắt buộc)* | **5** | Bài báo / giải thưởng / đơn vị dùng thật / IP / vượt xa metric... | Nhóm đã thống nhất **không đăng ký TC6** (22/12) | 0 (không đăng ký) | `0` | Xác nhận với GVHD cách đóng Mục 13 |
| **TỔNG ĐIỂM (Chưa gồm TC6)** | **95 / 100** | | | | *Điền sau diễn tập* | |

---

## 4. Checklist tự kiểm tra Chống đạo văn & Vấn đáp (Mục 6 & TC5 Rubric)

> **Quy trình Mục 6 tại buổi bảo vệ:** Hội đồng chọn ngẫu nhiên **≥ 5 nội dung** (≥ 2 trong luận văn, ≥ 3 trong mã nguồn/minh chứng). Mỗi nội dung có tối đa **3 phút** trả lời 4 câu hỏi: *(1) Làm gì? (2) Vì sao có mặt trong đề tài? (3) Dữ liệu/tham số/thư viện từ đâu? (4) Nếu bỏ đi thì sản phẩm bị ảnh hưởng thế nào?*

| # | Chủ đề trọng yếu cần cả 2 thành viên nắm chắc | Đăng tự kiểm | Phương tự kiểm | Tài liệu / Mã nguồn đối chiếu |
|---|---|---|---|---|
| 1 | Thuật toán Rasch 1PL, EAP lưới đều 41 điểm `[-4, +4]` bước `0,2`, Prior `N(0,1)`, sàn `SE ≥ 0,1`, không dùng MLE fallback | ⬜ | ⬜ | `cat-engine/`, `SRS_TLCN_v3.0.md` Mục IV |
| 2 | Luật dừng CAT: `SE < 0,45` (`DC-46`), Outlier Early Stop (`θ > 1,5` hoặc `θ < -2,5` & `ΔSE < 0,01` trong 3 câu sau `minItems = 8`), `maxItems = 25`, `TIMEOUT`, `ITEM_BANK_BOUNDARY` | ⬜ | ⬜ | `cat-engine/`, `20261203_QUYET_DINH_CHOT_NGUONG_SE_045.md` |
| 3 | Chọn câu hỏi: Round-robin `Vocabulary`/`Grammar`, Top-5 b-matching, lọc cứng `FINAL_APPROVED` tại Repository, khóa đồng thời `next-item` & phục hồi state khi Redis mất dữ liệu | ⬜ | ⬜ | `test-session/`, `cat-engine/` |
| 4 | Quy trình sinh & duyệt câu hỏi 2 vòng (Lô `ItemBatch`, C1/C2/C3, GV A được sửa & duyệt, GV B chỉ xác nhận/loại, Admin không sửa nội dung & không làm GV A/B, bảng `ItemReviewEvent`) | ⬜ | ⬜ | `item-generation/`, `item-bank/`, `KE_HOACH_SINH_VA_DUYET_DE_AI.md` |
| 5 | Bảo mật & RBAC: Argon2, mật khẩu tạm bắt buộc đổi, OTP 6 số băm + rate-limit, chống IDOR/Cross-Round Session Injection, M2M EduZ fail-closed | ⬜ | ⬜ | `auth/`, `user-admin/`, `test-session/` |
| 6 | Kiến trúc CI/CD, Docker Compose, Cloudflare Tunnel, Rollback `rollback.yml`, giám sát `/health`, `/ready` & UptimeRobot | ⬜ | ⬜ | `.github/workflows/`, `design/component-deployment/` |
| 7 | Số liệu thực nghiệm: Khảo sát `N=36` (loại `R05`/`R22`), UAT `101/101`, Coverage `80,11%`, TC2.7 `N=10` V1→V2 (`SUS 83,75 → 85,00`), `35/35` phiên Prod (`85,71%` hội tụ SE), Turnitin `9,0%` | ⬜ | ⬜ | `TRACKING.md`, `BAO_CAO_THUC_NGHIEM_TC27.md`, `BAO_CAO_NGHIEM_THU_CAM_KET.md` |
| 8 | **≥ 5 lỗi/ảo giác AI đã tự phát hiện, nguyên nhân và commit sửa** (ví dụ: AI giả định `POST /auth/register`, Cross-Round Session Injection, trùng `data-testid`, `sed` lỗi `&lt;b&gt;`, `simulate-cat.ts` ép `--seed=""` thành `0`, báo cáo viết nhầm Pino/`images.env`) | ⬜ | ⬜ | `AI_USAGE_LOG.md` (bảng 32 lỗi AI) |
| 9 | Hạn chế của Tiểu luận & hướng mở rộng Khóa luận (`[KL]`): `Writing`, IRT 2PL/`SE < 0,35`, EduZ SSO, Multi-tenant, `BullMQ`, thẩm định sư phạm hàng loạt | ⬜ | ⬜ | `COMMITMENT_BASELINE.md` §2, Chương Kết luận báo cáo |
