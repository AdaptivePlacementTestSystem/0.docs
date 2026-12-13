# Hồ sơ Kiểm thử & Quản lý Defect (`0.docs/testing/`)

Thư mục này chứa bộ **Test Case thao tác người dùng** (YAML → `TLCN_TestCases.xlsx` theo 4 luồng chức năng: Auth, Student, Teacher, Admin), Kế hoạch kiểm thử, Báo cáo độ phủ mã và Defect Log phục vụ **Rubric TC2.5**.

---

## 1. Cấu trúc thư mục

```text
0.docs/testing/
├── README.md                     # Tài liệu hướng dẫn này
├── KE_HOACH_KIEM_THU_TLCN.md     # Sản phẩm 1: Kế hoạch kiểm thử (Chương 3)
├── BAO_CAO_DO_PHU_MA.md          # Sản phẩm 4: Báo cáo Line Coverage BE & FE (≥ 70% core)
├── DEFECT_LOG.md                 # Sản phẩm 5: Tổng hợp từ GitHub Issues + Phiếu Bảng 6.2
├── cases/                        # 4 file YAML thao tác người dùng (không chứa trường kỹ thuật code/API)
│   ├── _schema.yaml              # Chuẩn cấu trúc khớp 100% mẫu Nhom20_TestCases.xlsx
│   ├── auth.yaml                 # AUTH_001..013 (13 TC — Phương & Đăng làm chung)
│   ├── student.yaml              # STU_001..028  (28 TC — Đăng viết — Phương review)
│   ├── teacher.yaml              # TCH_001..025  (25 TC — Đăng viết — Phương review)
│   └── admin.yaml                # ADM_001..035  (35 TC — Phương viết — Đăng review)
├── scripts/
│   ├── build_testcases_xlsx.py   # Validate 4 file YAML → sinh output/TLCN_TestCases.xlsx
│   └── export_defect_log.py      # Kéo GitHub Issues (gh CLI / JSON) → DEFECT_LOG.md
├── evidence/                     # Log CI BE & FE, ảnh coverage/E2E, SHA commit
└── output/
    └── TLCN_TestCases.xlsx       # Sản phẩm 2: File Excel sinh tự động (Summary + 101 sheet TC 25×11)
```

---

## 2. Sinh file Excel `TLCN_TestCases.xlsx` từ 4 file YAML

Yêu cầu Python 3.10+ có `pyyaml` và `openpyxl` (`pip install pyyaml openpyxl`).

```powershell
python testing/scripts/build_testcases_xlsx.py
```

- Tự động kiểm tra cấu trúc 4 file `auth.yaml`, `student.yaml`, `teacher.yaml`, `admin.yaml` (không trùng ID, đủ điều kiện, dữ liệu và các bước).
- Sinh file `testing/output/TLCN_TestCases.xlsx` gồm 1 sheet đầu tiên **`Summary`** (tổng hợp Pass/Fail/Not executed theo 4 luồng kèm hyperlink) + mỗi Test Case là 1 sheet đúng layout **25 dòng × 11 cột** như mẫu `Nhom20_TestCases.xlsx`.

---

## 3. Quy trình mở & đóng Defect trên GitHub Issues (`AdaptivePlacementTestSystem/0.docs`)

1. **Mở lỗi:** Dùng form **Báo cáo lỗi (Defect — Bảng 6.2)** tại `AdaptivePlacementTestSystem/0.docs/issues/new/choose`.
2. **Sửa lỗi:** PR ở `backend`/`frontend` vào `develop` ghi `Refs AdaptivePlacementTestSystem/0.docs#<id>`. Sau khi merge, chuyển label `status:fixed` và bình luận mẫu `### Resolution & Regression` (`Fix PR / Commit`, `Root Cause`, `Regression Test Ref`, `Verified By & Date`, `CI Run Link`).
3. **Verify & đóng lỗi:** Thành viên còn lại re-test trên giao diện + xác nhận test hồi quy pass → gắn `status:verified` và đóng Issue thủ công.
4. **Xuất `DEFECT_LOG.md`:**
   ```powershell
   python testing/scripts/export_defect_log.py --repo AdaptivePlacementTestSystem/0.docs
   ```
