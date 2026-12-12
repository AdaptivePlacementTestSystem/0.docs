# TLCN — Tài liệu & tracking (repo `docs`)

Tài liệu thiết kế và hệ thống tracking của đồ án Tiểu luận **Adaptive Placement Test (CAT-Rasch)**. Code nằm ở các repo `backend` và `frontend` trong cùng Organization (Quyết định #34).

> Người mới / AI Agent: đọc `CLAUDE.md`, rồi `process/HUONG_DAN_RUBRIC_VA_TRACKING.md`.

## Cấu trúc

```
docs/
├── README.md, INDEX.md, CLAUDE.md
├── requirements/   SRS v3.0, đặc tả Use Case
├── design/         usecase, class, sequence, component-deployment, structure, ui, catengine
├── plans/          kế hoạch nghiệp vụ, cicd/, item-bank-data/
├── decisions/      bản chốt quyết định
├── process/        hướng dẫn rubric + tracking, playbook, quy trình nhóm
├── tracking/       hệ thống tracking vận hành (DECISIONS_LOG, TRACKING, weekly-log, AI_USAGE_LOG, GIT_CONVENTIONS)
├── drafts/         tài liệu chưa chốt
└── devkit/         git hook + CI + ruleset
```

## Không nằm trong repo (có chủ ý)

| File | Lý do | Lấy ở đâu |
|---|---|---|
| `Rubric_Do_An_Mon_Hoc_CNPM_sinhvien.docx` | Tài liệu nội bộ của Khoa | Bản local của nhóm / GVHD |
| `tracking/status-reports/*.docx` | Nhị phân nặng | Nộp qua kênh của Khoa |
| `PROJECT_STATUS_REPORT_TEMPLATE.docx` (plugin) | Nhị phân 6 MB | Bản local của nhóm |
| `_BACKUP_*` | Sao lưu tạm; git đã giữ lịch sử | — |
| `work/` (kế hoạch, phân tích, sequence diagram theo tuần) | Chỉ lưu máy | Bản local của nhóm |
| `workspace-setup/` (plugin tlcn-devkit) | Công cụ cá nhân của nhóm | Bản local của nhóm |

> *Ghi chú:* Quyết định #37 ("log thật chỉ lưu máy") đã được gỡ bỏ ngày `09/12/2026` (xem `.gitignore` và `tracking/DECISIONS_LOG.md`) để đồng bộ một nguồn sự thật trên `0.docs`.

## Quy ước

Commit, nhánh và PR: `tracking/GIT_CONVENTIONS.md`. Diagram giữ tiếng Anh, tài liệu và tracking giữ tiếng Việt (CLAUDE.md, quy tắc #4).
