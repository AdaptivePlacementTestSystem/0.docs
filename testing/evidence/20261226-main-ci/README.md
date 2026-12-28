# Bằng chứng CI `main` ngày 2026-12-26 — Static Analysis, Security & Coverage

- **Ngày thu thập:** `2026-12-26` (từ GitHub Actions, `gh` CLI read-only).
- **Phục vụ:** Rubric Mục 8 Hồ sơ #7, TC2.4 (phân tích tĩnh / quét secret) và R-05 / M4 (coverage theo module).
- **Phạm vi:** nhánh `main` của `backend` và `frontend` sau khi merge `develop` ngày `2026-12-26`.

## 1. Pipeline & CodeQL runs

| Repo | Commit `main` | Pipeline run | Kết quả | CodeQL run | Kết quả | Open code-scanning alerts |
|---|---|---|---|---|---|---:|
| `backend` | `251ef59` (`251ef599b319af9feab13cf4297d8b7756ae1cd5`) | [`51961492471`](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492471) | `success` | [`51961492592`](https://github.com/AdaptivePlacementTestSystem/backend/actions/runs/51961492592) | `success` | `0` |
| `frontend` | `c7d9d25` (`c7d9d25c79d4ce7bdceccd974eec7cb3aa7c9986`) | [`51961447048`](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447048) | `success` | [`51961447052`](https://github.com/AdaptivePlacementTestSystem/frontend/actions/runs/51961447052) | `success` | `0` |

## 2. Bảng tổng hợp chỉ số (2026-12-26)

| Công cụ / Chỉ số | Ngưỡng Mức 5 (Rubric) | Backend (`main@251ef59`, run `51961492471`) | Frontend (`main@c7d9d25`, run `51961447048`) | Nguồn lưu kèm |
|---|---:|---|---|---|
| **Linter (`oxlint` / `eslint`)** | `0` lỗi / 1000 dòng | `0` lỗi, `0` cảnh báo (`408` tệp, `111` rules) | `0` lỗi, `0` cảnh báo | `backend_main_51961492471_static_security.txt`, `frontend_main_51961447048_static_security.txt` |
| **TypeCheck (`tsc --noEmit`)** | Đạt | Đạt (`0` lỗi kiểu) | Đạt (`next typegen && tsc --noEmit`) | Như trên |
| **Format (`prettier --check`)** | Đạt | Đạt (`All matched files use Prettier code style!`) | Đạt (`All matched files use Prettier code style!`) | Như trên |
| **Phân tích tĩnh bảo mật (`CodeQL`)** | `0` Blocker/Critical | Đạt (`run 51961492592`, `0` open alerts) | Đạt (`run 51961447052`, `0` open alerts) | `codeql_main_20261226_summary.json` |
| **Trùng lặp mã (`jscpd`)** | `≤ 3%` số dòng | **`2.92%`** dòng (`1218/41770`, `109` clones / `355` tệp; `3.10%` token) | **`2.35%`** dòng (`499/21196`, `42` clones / `157` tệp; `2.68%` token) | `backend_main_51961492471_static_security.txt`, `frontend_main_51961447048_static_security.txt` |
| **Quét secret (`gitleaks 8.18.4`)** | `0` secret | `no leaks found` (`48` commits scanned) | `no leaks found` (`41` commits scanned) | Như trên |
| **Lỗ hổng phụ thuộc (`npm audit --omit=dev --audit-level=high`)** | `0` High/Critical | `0` High/Critical (`2` moderate: `uuid` qua `exceljs`) | `0` High/Critical (`1` moderate: `next@16.0.0–16.4.4`) | Như trên |
| **Kiểm thử tự động** | `100%` pass | `129` file / **`840/840`** unit + `20` file / **`59/59`** E2E (`0` skipped) | `54` file / **`425/425`** unit + **`6/6`** Playwright E2E | Như trên |
| **OpenAPI contract** | Đạt | `97` inventoried operations, `0` deferred; `4/4` kiểm thử độ phủ hợp đồng, `5/5` kiểm thử phát hiện thay đổi phá vỡ, smoke test HTTP `3` luồng (đăng nhập, bắt đầu thi, nộp bài) | `API type check passed` (`30` manual-type calls trong debt baseline) | Như trên |

## 3. Coverage

### Backend (`coverage-backend`, artifact `17916823900`)

Chi tiết: [`m4_coverage_main_251ef59.txt`](m4_coverage_main_251ef59.txt).

| Module | Lines % | LH/LF | Branches % |
|---|---:|---:|---:|
| `auth` | `93.04` | `334/359` | `88.24` |
| `cat-engine` | `92.38` | `97/105` | `86.11` |
| `exam-round` | `81.09` | `416/513` | `79.94` |
| `item-generation` | `74.49` | `1159/1556` | `66.03` |
| `test-session` | `97.17` | `619/637` | `81.23` |
| `user-admin` | `98.16` | `160/163` | `90.79` |
| `user-import` | `88.99` | `291/327` | `75.76` |
| **TOTAL (7 lõi + 6 tham khảo)** | **`83.89`** | **`4400/5245`** | **`72.02`** |
| Toàn bộ 245 file trong `lcov.info` | `82.07` | `4542/5534` | `71.56` |

- Tham khảo: `item-bank 82.29`, `language-profile 78.24`, `llm-gateway 88.20`, `mail 84.62`, `reporting 97.17`, `health 74.29`.
- Kết luận: `7/7` module lõi `>= 70%` Lines → **PASS**.
- Coverage summary CI: Statements `80.66%` (`4744/5881`), Branches `71.56%` (`3173/4434`), Functions `72.81%` (`766/1052`), Lines `82.07%` (`4542/5534`).

### Frontend (`coverage-frontend`, artifact `17916922498`)

Chi tiết: [`frontend_coverage_main_c7d9d25.txt`](frontend_coverage_main_c7d9d25.txt).

| Chỉ số | % | Số liệu |
|---|---:|---:|
| Statements | `70.7%` | `2764/3909` |
| Branches | `67.78%` | `2718/4010` |
| Functions | `58.86%` | `687/1167` |
| Lines | `73.87%` | `2551/3453` |

## 4. Danh mục tệp trong thư mục này

- `m4_coverage_main_251ef59.txt` — coverage backend theo module (từ `lcov.info` của artifact `coverage-backend`).
- `frontend_coverage_main_c7d9d25.txt` — coverage frontend (từ artifact `coverage-frontend` + `lcov.info`).
- `backend_main_51961492471_static_security.txt` — trích xuất sạch từ log CI backend (gitleaks, npm audit, oxlint, jscpd, typecheck, format, vitest unit/E2E, OpenAPI).
- `frontend_main_51961447048_static_security.txt` — trích xuất sạch từ log CI frontend (gitleaks, npm audit, eslint, jscpd, typecheck, format, vitest, Playwright, OpenAPI types).
- `codeql_main_20261226_summary.json` — kết quả CodeQL + số open code-scanning alerts của cả 2 repo.

> Ghi chú: không lưu token, mật khẩu hay giá trị `.env`; các log đã được lọc bỏ phần `env:` của runner.
