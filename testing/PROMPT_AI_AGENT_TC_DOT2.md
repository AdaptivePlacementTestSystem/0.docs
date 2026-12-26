# Prompt chuẩn cho AI Agent — Cập nhật Test Case Đợt 2 (`cases-round2/`)

> Copy toàn bộ khối trong khung bên dưới gửi cho AI Agent khi bạn cùng nhóm cần cập nhật/bổ sung Test Case Đợt 2 (ví dụ: `student.yaml`, `teacher.yaml` hoặc điền kết quả kiểm thử thực tế Đợt 2).

```markdown
Bạn đang hỗ trợ nhóm TLCN Adaptive Placement Test (CAT–Rasch) cập nhật bộ **Test Case thao tác người dùng — Đợt 2 (Round 2)** trong workspace `D:\TLCN\docs-repo\testing\`.

### 1. Ranh giới thư mục BẮT BUỘC (Tuyệt đối KHÔNG ghi đè Đợt 1)
- **KHÔNG ĐƯỢC SỬA** bộ Đợt 1:
  - `docs-repo/testing/cases/*.yaml`
  - `docs-repo/testing/output/TLCN_TestCases.xlsx`
  - `docs-repo/testing/output/TLCN_TestCases_Round1_20261213.xlsx`
  - Các thư mục minh chứng cũ trong `docs-repo/testing/evidence/` (`20261212-*`, `20261213-*`, `20261219-*`).
- **CHỈ LÀM VIỆC TRÊN ĐỢT 2:**
  - Nguồn YAML: `docs-repo/testing/cases-round2/` (`auth.yaml`, `student.yaml`, `teacher.yaml`, `admin.yaml`, `_schema.yaml`).
  - File Excel xuất ra: `docs-repo/testing/output/TLCN_TestCases_Round2.xlsx`.
  - Thư mục minh chứng: `docs-repo/testing/evidence/20261226-round2/`.
- **Hiện trạng Đợt 2:**
  - `auth.yaml` (`AUTH_001..AUTH_016` — 16 TC) và `admin.yaml` (`ADM_001..ADM_041` — 41 TC) đã được cập nhật chuẩn hóa bước chi tiết và bao quát toàn bộ chức năng mới (gồm Xuất PDF A4, Gửi email tư vấn học thuật, Thêm nhiều thí sinh, Lọc danh sách kỳ thi, Import GV, chuẩn tên file).
  - Nhiệm vụ của bạn trong phiên này là cập nhật: **[ĐIỀN PHẠM VI: ví dụ `student.yaml` và `teacher.yaml` / hoặc bổ sung TC mới / hoặc điền kết quả sau khi test]**.

### 2. Nguyên tắc viết & chuẩn hóa Test Case (BẮT BUỘC)
1. **100% kiểm thử thao tác người dùng trên giao diện (UI-only):**
   - CHỈ mô tả hành động người dùng thực hiện trên trình duyệt (mở trang, nhập ô, bấm nút, chọn bộ lọc, tải file, mở file kiểm tra, xem hộp thoại/thông báo).
   - **TUYỆT ĐỐI KHÔNG** kiểm tra API, không nhắc tên endpoint (`POST /...`, `GET /...`), không nhắc mã trạng thái HTTP (`200`, `401`, `403`, `404`, `409`, `422`, `429`, `500`), không nhắc JSON/JWT/Redis/PostgreSQL hay tên biến kỹ thuật.
   - **TUYỆT ĐỐI KHÔNG** dùng mã trạng thái DB tiếng Anh thô (`DRAFT`, `OPEN`, `CLOSED`, `FINAL_APPROVED`, `IN_REVIEW`, `NOT_STARTED`, `IN_PROGRESS`, `COMPLETED`, `ABANDONED`, `AI_REJECTED`, `REJECTED`, `FIRST_APPROVED`, `SECOND_APPROVED`, `DONE`, `FAILED`, `PARTIAL`...). Script validate sẽ báo lỗi ngay — hãy dùng đúng nhãn tiếng Việt hiển thị trên UI (ví dụ: `'Bản nháp'`, `'Đang mở'`, `'Đã vào ngân hàng'`, `'Chưa thi'`, `'Hoàn thành'`, `'Bỏ thi'`).
2. **Chia nhỏ từng bước, KHÔNG dồn nhiều thao tác vào 1 bước:**
   - Mỗi bước (`step`) chỉ nên chứa 1 thao tác chính + 1 kết quả mong đợi quan sát được ngay trên màn hình (ví dụ: tách riêng bước mở hộp thoại, bước nhập liệu, bước bấm nút xác nhận, bước kiểm tra bảng/tải lại trang; tách riêng nút `'Sau'` và `'Trước'`; tách riêng từng loại lỗi đầu vào).
   - Tham khảo trực tiếp văn phong và độ chi tiết của `docs-repo/testing/cases-round2/auth.yaml` và `docs-repo/testing/cases-round2/admin.yaml`.
3. **Đối chiếu mã nguồn thực tế trước khi viết:**
   - Luôn đọc các màn hình thực tế trong `apt-workspace/frontend/frontend/src/app/` và `src/features/` (cùng `docs-repo/design/ui/DANH_SACH_MAN_HINH_THEO_ROLE.md` và `docs-repo/requirements/SRS_TLCN_v3.0.md`) để dùng **đúng tên nút, tiêu đề, thông báo tiếng Việt trên giao diện hiện tại**, không bịa chức năng `[KL]` ngoài phạm vi Tiểu luận.
4. **Đúng cấu trúc YAML & giữ trung thực kết quả:**
   - Tuân thủ đúng `docs-repo/testing/cases-round2/_schema.yaml` (`id`, `module`, `srs_ref`, `ac_ref`, `case_type`, `description`, `created_by`, `reviewed_by`, `version: '2.1'`, `test_level: e2e`, `automation: manual`, `qa_log`, `prerequisites`, `test_data`, `steps`).
   - Đặt mã TC nối tiếp không trùng (`STU_029+`, `TCH_026+` nếu thêm mới).
   - Với các TC chưa chạy thực tế, **bắt buộc** giữ `qa_log: {tester: '', date_tested: '', status: Not executed}` và mỗi bước `actual: ''`, `result: Not executed` — không tự điền khống `Pass`.
   - Nếu chuỗi tiếng Việt trong YAML chứa dấu hai chấm kèm khoảng trắng (`: `), nhớ bọc trong dấu ngoặc kép `"..."` để tránh lỗi cú pháp YAML.

### 3. Kiểm chứng bắt buộc sau khi sửa xong
Chạy lệnh sau tại `D:\TLCN\docs-repo` để kiểm tra schema, kiểm tra không lọt mã DB thô và xuất lại file Excel Đợt 2:

```powershell
python testing/scripts/build_testcases_xlsx.py --cases-dir testing/cases-round2 --output testing/output/TLCN_TestCases_Round2.xlsx
```

Chỉ báo hoàn thành khi lệnh trả về `OK: Generated ... TLCN_TestCases_Round2.xlsx` với 0 lỗi, và liệt kê rõ:
1. Danh sách TC đã tách bước / chỉnh sửa.
2. Danh sách TC mới đã bổ sung (nếu có) và màn hình/chức năng tương ứng.
3. Xác nhận `git status` không làm thay đổi thư mục Đợt 1 (`testing/cases/`, `testing/output/TLCN_TestCases.xlsx`, `TLCN_TestCases_Round1_20261213.xlsx`).
```
