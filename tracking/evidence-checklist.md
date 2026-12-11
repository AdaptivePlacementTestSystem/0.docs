# Checklist hồ sơ minh chứng bắt buộc (Mục 8 rubric)

> Thiếu minh chứng nào → tiêu chí tương ứng **không được xếp từ Mức 4 trở lên**, chỉ chấm theo trình bày/vấn đáp.

| # | Hồ sơ / minh chứng | Phục vụ tiêu chí | File/nơi lưu trong dự án | Trạng thái |
|---|---|---|---|---|
| 1 | Phiếu đăng ký đề tài (GV + SV) + bảng phân công công việc | Bước 1, 2 | `tracking/COMMITMENT_BASELINE.md` §1, §5 | ⬜ |
| 2 | Sổ theo dõi tiến độ hằng tuần có xác nhận GVHD | Bước 3, gate G2 | `tracking/weekly-log/Tuan-XX.md` | ⬜ (tiếp diễn) |
| 3 | Bản cam kết sản phẩm cuối + bộ metric, chốt trước 50% thời gian | Bước 3, gate G1, TC1, TC2.2 | `tracking/COMMITMENT_BASELINE.md` | ⬜ chưa ký (nội dung đã đồng bộ 10/12, chờ MSSV/GVHD/ngày và chữ ký — Gate `G1`) |
| 4 | Link repository Git đầy đủ lịch sử, cấp quyền cho hội đồng | TC2.2, TC2.4, gate G8 | GitHub org `AdaptivePlacementTestSystem`: `0.docs`, `backend`, `frontend`, `shared-types` (nhánh `develop`, PR có review). Còn thiếu: cấp quyền cho hội đồng | 🟡 (thiếu cấp quyền) |
| 5 | AI Usage Log hoặc bản cam kết không dùng AI | TC2.3, gate G3/G4 | `tracking/AI_USAGE_LOG.md` | ⬜ (tiếp diễn) |
| 6 | SRS/SDD kèm sơ đồ thiết kế (≥4 loại cho Mức 5) | TC2.1 | `requirements/SRS_TLCN_v3.0.md/.docx`; Use Case `design/usecase/`; Class `design/class/`; 15 Sequence `design/sequence/SD_01–SD_15`; Component + Deployment `design/component-deployment/` | 🟡 (2 `.docx` Final và ảnh `.drawio` còn nợ đồng bộ — `T-W4-01`, `T-W4-02`) |
| 7 | Báo cáo phân tích tĩnh, báo cáo quét secret, coding convention | TC2.4 | `.github/workflows/codeql.yml`, `pipeline.yml` (BE/FE); BE oxlint 0 lỗi (`backend#27`). Chưa lưu artifact SonarCloud/gitleaks vào hồ sơ (`T-W4-05`) | 🟡 |
| 8 | Kế hoạch kiểm thử, test case, mã test tự động, coverage report, danh sách defect | TC2.5 | `testing/KE_HOACH_KIEM_THU_TLCN.md`, 101 TC (`testing/cases/*.yaml` → `TLCN_TestCases.xlsx`), `testing/DEFECT_LOG.md` (11 Fixed), unit test BE 738 / FE 378, coverage `T-W0-03` | 🟡 (chờ chạy 7 TC hồi quy + re-test defect trên Staging) |
| 9 | Cấu hình pipeline, lịch sử chạy/deploy, link môi trường triển khai | TC2.6 | `.github/workflows/{pipeline,rollback,devkit-checks,codeql}.yml` (BE/FE) | 🟡 (chưa có link Staging nghiệm thu, deploy log — `T-W3-06`) |
| 10 | Báo cáo thực nghiệm người dùng: kịch bản, danh sách ẩn danh, dữ liệu, chỉ số, cải tiến | TC2.7 | `tracking/user-testing/` (chưa tạo — chờ Gate `G7`, ≥5–10 SV thật) | ⬜ |
| 11 | Báo cáo kiểm tra trùng lặp luận văn + danh mục TLTK có đánh dấu tài liệu ngoại ngữ | TC4 | Nộp kèm luận văn cuối kỳ | ⬜ |
| 12 | Minh chứng kết quả nổi bật (bài báo, giải thưởng, xác nhận đơn vị dùng thật, IP...) | TC6 | Tuỳ phát sinh | ⬜ (không bắt buộc) |

> Cập nhật 2026-12-11 (`T-W4-04`): 🟡 = có minh chứng một phần. Tick ✅ khi đủ minh chứng sau nghiệm thu Staging, G1, G7.
