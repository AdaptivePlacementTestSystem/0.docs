# Feature plan: Triển khai cập nhật sau audit (2026-12-11)

Nguồn: `drafts/20261211_KE_HOACH_TRIEN_KHAI_CAP_NHAT_SAU_AUDIT.md`. Nhánh BE: `fix/audit-import-c3-cat-config` (từ `develop`, chưa commit).

## Đã code (BE) — test thực tế: `vitest run` 121 file / 753 test pass; tsc/oxlint không báo lỗi
| Mã | Thay đổi |
|---|---|
| F-01/D-01 | `ImportBatchUseCase`: trong transaction Serializable, `count(DRAFT/FIRST_APPROVED) > 0` → 409; thêm test (DRAFT, FIRST_APPROVED) |
| F-02/D-02 | `FinalCheckBatchUseCase`: tính lại `contentFingerprint` từ nội dung hiện tại; trùng câu ngoài lô (không `REJECTED/AI_REJECTED`, loại chính các câu đang kiểm) hoặc trùng trong lô → HARD `DUPLICATE_EXACT` + `suspectedDuplicateId`; dùng lại chuẩn chuẩn hóa NFKC/trim/lower sẵn có |
| F-05/D-05 | Hằng số `shared/constants/eap-grid.ts`; `ComputeEap`, `ComputeResult`, `ExportForEduz` không đọc `cat.quadraturePoints`; Joi `CAT_QUADRATURE_POINTS` chỉ nhận 41; thêm `compute-eap.use-case.spec.ts` (toàn đúng/toàn sai/xen kẽ/khóa 41) |
| F-04/D-04 (nhẹ) | KHÔNG migration/xóa enum. `assertAccountRole` chặn `EDUZ_SERVICE` ở `save`/`createAccount`/`createAccounts`; sửa chú thích `roles.guard.ts` |

## Đã chốt thêm (người dùng, 2026-12-11) và đã code
| Mã | Quyết định | Thay đổi |
|---|---|---|
| F-03 G5 | **Fail-closed**: thiếu/lỗi Groq → 503, không fallback Gemini | BE `resolveCheckGatewayConfig`: bỏ fallback Gemini; chỉ dùng `AI_CHECK_*`/`GROQ_API_KEY`, hoặc LiteLLM khi `LITELLM_BASE_URL` đặt tường minh; còn lại trả rỗng → `CheckIndependentAnswerUseCase` ném 503. Test cập nhật (141 test llm-gateway + item-generation pass) |
| F-03 embedding | **Fail-closed** | Giữ nguyên: C3 ném `T3_UNAVAILABLE` → 503 (không đổi code) |
| F-03 timeout/retry | **Giữ giá trị code hiện tại** | Ghi nhận: chat sinh/kiểm G5 `timeoutMs=90000`, giải thích `30000`, embedding `60000`; retry ở mức job (bảng `item_batch_jobs`, `maxAttempts` + lease), không retry trong client. Chưa đổi code |
| F-07 | **PA-A xóa dead code** | FE nhánh `fix/audit-remove-legacy-items`: xóa `item-form.tsx`, `createItem`, `updateItem`, `generateExplanation` + endpoint, import thừa. `tsc` sạch; `vitest` 52 file/380 test pass. BE `POST /items/generate-explanation` còn trong OpenAPI (ngoài phạm vi, cần quyết riêng nếu muốn gỡ) |

## Tài liệu đã đồng bộ (11/12/2026)
SRS `.md` + `.docx` (đầy đủ theo `.md`; bản cũ ở `_ARCHIVE_20261211/`), `SD_09` (G5 fail-closed, LiteLLM tường minh) và `SD_12` (T1 ở C3, guard `DRAFT`/`FIRST_APPROVED`, T3/G5 fail-closed) dựng bằng `design/sequence/_tools/build_sd_20261211_audit.py` + `render_sd.py`, `Mo_ta_So_do_Lop_ClassDiagram.md`, `Luong_Hoat_Dong_CATEngine.md`, `design/structure/*`, `DECISIONS_LOG.md`, `AI_USAGE_LOG.md`, `weekly-log/Tuan-13.md`. F-06 (`SD_02/04/05`) và F-08 (BullMQ) đã được Wave 4/5 đồng bộ trước đó; đặc tả UC `.docx` đã có gate import. Không đổi `schema.prisma` (giữ enum `EDUZ_SERVICE`).

## Trạng thái
- [x] Đang lên kế hoạch
- [x] Đang code (`D-01..D-05`, `F-03`, `F-07`)
- [x] Test pass (`backend#29` & CI E2E Postgres/Redis `backend#31` `59/59` pass; `frontend#24`)
- [x] Đã merge vào `develop` — `backend#29` (`6be9317`), `frontend#24` (`3d5378f`), `0.docs@7729455` (`2026-12-11`)
- [x] Đã cập nhật `tracking/AI_USAGE_LOG.md` và `tracking/weekly-log/Tuan-13.md`

## Còn lại (cập nhật 13/12/2026)
- Mở `SRS_TLCN_v3.0.docx` bằng Word soát bố cục lần cuối.
- BE route `POST /items/generate-explanation` đã được gỡ ở `Q5` (`backend#30` `50eebc2`); allowlist OpenAPI đã cập nhật ở đợt Phương án 1B (`13/12/2026`).
