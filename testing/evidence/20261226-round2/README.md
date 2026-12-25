# Minh chứng kiểm thử — Đợt 2 (Round 2)

- **Ngày khởi tạo:** 2026-12-26
- **Bộ Test Case nguồn:** `testing/cases-round2/*.yaml`
- **File Excel kết quả:** `testing/output/TLCN_TestCases_Round2.xlsx`
- **Bản lưu Đợt 1 (không ghi đè):**
  - YAML gốc: `testing/cases/*.yaml`
  - Excel Đợt 1: `testing/output/TLCN_TestCases_Round1_20261213.xlsx`
  - Minh chứng Đợt 1: `testing/evidence/20261212-final-acceptance/`, `testing/evidence/20261212-staging-verify/`, `testing/evidence/20261213-local-verify/`

## Quy ước lưu minh chứng Đợt 2

Lưu ảnh chụp màn hình, log API/SQL, file CSV/PDF tải xuống của đợt test lại vào thư mục này theo mã Test Case (ví dụ: `AUTH_001_login.png`, `ADM_035_pdf_export.pdf`).

## Lệnh xuất lại file Excel sau khi cập nhật YAML

```powershell
python testing/scripts/build_testcases_xlsx.py --cases-dir testing/cases-round2 --output testing/output/TLCN_TestCases_Round2.xlsx
```
