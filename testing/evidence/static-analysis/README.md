# Bằng chứng Phân tích Tĩnh, Trùng lặp Mã & Quét Secret (Minh chứng #7 — Rubric TC2.4)

- **Ngày tổng hợp:** `2026-12-16`
- **Phục vụ:** Rubric Mục 8 Hồ sơ #7 & TC2.4 (*"Báo cáo phân tích tĩnh mã nguồn, báo cáo quét secret, tài liệu về coding convention"*).
- **Tài liệu quy ước & nợ kỹ thuật đi kèm:**
  - Backend: `backend/CODING_CONVENTION.md`, `backend/TECH_DEBT.md`
  - Frontend: `frontend/CODING_CONVENTION.md`, `frontend/TECH_DEBT.md`
  - Git/PR: `0.docs/tracking/GIT_CONVENTIONS.md`

## Bảng tổng hợp kết quả kiểm chứng

| Công cụ / Chỉ số | Ngưỡng Mức 5 (Rubric) | Backend (`main@1138825`, run `49069681150`) | Frontend (`main@906c062`, run `49535314345` + fix lint `2026-12-16`) | Nguồn log lưu kèm |
|---|---:|---|---|---|
| **Linter (`oxlint` / `eslint`)** | `0` lỗi / 1000 dòng | `0` lỗi, `0` cảnh báo (`37.522` dòng) | CI `906c062`: `0` lỗi, `2` cảnh báo font → **đã sửa sạch về `0` lỗi, `0` cảnh báo** trên nhánh `fix/eslint-font-warnings` | `backend_main_49069681150_static_security.txt`, `frontend_main_49535314345_static_security.txt`, `frontend_lint_0warn_20261216.txt` |
| **TypeCheck (`tsc --noEmit`)** | Đạt | Đạt (`0` lỗi kiểu) | Đạt (`next typegen && tsc --noEmit`) | Như trên |
| **Phân tích tĩnh bảo mật (`CodeQL`)** | `0` Blocker/Critical | Đạt (`run 49364821432`, `0` open code-scanning alerts) | Đạt (`run 49535314404`, `0` open code-scanning alerts) | `codeql_main_summary.json` |
| **Trùng lặp mã (`jscpd`)** | `≤ 3%` | **`2,85%`** số dòng (`95` đoạn trùng / `339` tệp, `2,98%` token) | **`2,44%`** số dòng (`42` đoạn trùng / `154` tệp, `2,77%` token) | `backend_main_49069681150_static_security.txt`, `frontend_main_49535314345_static_security.txt` |
| **Quét secret (`gitleaks 8.18.4`)** | `0` secret | `no leaks found` (`0` secret) | `no leaks found` (`0` secret) | Như trên |
| **Lỗ hổng phụ thuộc (`npm audit --omit=dev --audit-level=high`)** | `0` High/Critical | `0` High/Critical (`6` moderate; không fail ngưỡng chặn) | `0` High/Critical (`1` moderate ở `next@16.4.3`, đã ghi nợ có chủ đích `ISS-009`) | Như trên |
| **Kiểm thử tự động cuối** | `100%` pass | `771/771` unit + `59/59` E2E (`0` skipped) | `384/384` unit + `6/6` Playwright E2E | Như trên |

---

## Cập nhật 2026-12-26 — Snapshot CI `main` mới nhất

Snapshot lịch sử ngày `2026-12-16` ở trên được giữ nguyên. Bằng chứng CI mới nhất trên nhánh `main` ngày `2026-12-26` được lưu tại [`../20261226-main-ci/`](../20261226-main-ci/README.md):

- **Backend `main@251ef59`** — pipeline run [`51961492471`](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471), CodeQL run [`51961492592`](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492592): `oxlint` `0` lỗi/`0` cảnh báo (`408` tệp), `jscpd` `2.92%` dòng (`109` clones), `typecheck`/`format:check` PASS, `840/840` unit + `59/59` E2E, OpenAPI `97` operations, `gitleaks` `no leaks found`, `npm audit` `2` moderate (`0` High/Critical), CodeQL `0` open alerts, coverage Lines `82.07%` (`4542/5534`) — `7/7` module lõi `>= 70%`.
- **Frontend `main@c7d9d25`** — pipeline run [`51961447048`](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048), CodeQL run [`51961447052`](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447052): `eslint` `0` lỗi/`0` cảnh báo, `jscpd` `2.35%` dòng (`42` clones), `typecheck`/`format:check` PASS, `425/425` unit + `6/6` Playwright, `gitleaks` `no leaks found`, `npm audit` `1` moderate (`0` High/Critical), CodeQL `0` open alerts, coverage Lines `73.87%` (`2551/3453`), Statements `70.7%`, Branches `67.78%`, Functions `58.86%`.

Xem bảng tổng hợp đầy đủ và danh mục tệp tại [`../20261226-main-ci/README.md`](../20261226-main-ci/README.md).
