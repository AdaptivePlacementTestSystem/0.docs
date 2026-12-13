# Quyết định kỹ thuật: Điều chỉnh ngưỡng dừng `CAT_SE_THRESHOLD` từ `0.35` lên `0.45` (CAT–Rasch 1PL)

- **Mã quyết định:** `DC-46` (Tiếp nối hệ thống quyết định trong `0.docs/decisions/`)
- **Ngày chốt:** `2026-12-03`
- **Phạm vi:** `F-03` (CAT Engine), `M6` & `M7` (Cam kết sản phẩm & Metric đánh giá)
- **Trạng thái:** Đã chốt tài liệu (`0.docs` + `NopBai/CAMKET`); phần mã nguồn `backend`/`frontend` sẽ cập nhật ở đợt đồng bộ code tiếp theo.

---

## 1. Bối cảnh & Chứng minh toán học

Khi kiểm chứng định lượng trên hàm ước lượng thực tế `ComputeEapUseCase` (EAP 41 điểm trên `[-4, +4]`, bước `0.2`, prior $N(0, 1)$, mô hình Rasch 1PL $a = 1.0$, $c = 0.0$):
- Thông tin Fisher tối đa của mỗi câu hỏi trong mô hình Rasch 1PL là $I_{\max}(\theta) = P(\theta)[1 - P(\theta)] = 0.25$ (đạt được tại $b_i = \theta$).
- Với prior $N(0, 1)$ (precision $= 1.0$), sai số chuẩn thấp nhất có thể đạt được sau $k$ câu lý tưởng là:
  - $k = 25$ (`CAT_MAX_ITEMS = 25`): $\mathrm{SE} = 0.3771$ (xấp xỉ Laplace: $0.3714$) $> 0.35$.
  - $k = 29$: $\mathrm{SE} = 0.3530 > 0.35$.
  - $k = 30$: $\mathrm{SE} = 0.3475 < 0.35$.
- Khi chạy thực tế với chiến lược chọn câu **Randomized Top-5** để chống lộ đề, đạt `SE < 0.35` đòi hỏi trung bình ~30 câu (tối đa 34–36 câu) — dài gần tương đương bài thi tuyến tính, làm mất lợi thế rút ngắn của CAT và vi phạm cam kết `M6` ($\le 20$ câu, tối đa 25).
- Ngược lại, trong trần 25 câu hiện tại, điều kiện `SE < 0.35` kích hoạt **0%**, ép phần lớn thí sinh phải thi đủ 25 câu.

---

## 2. Kết quả mô phỏng so sánh (`N = 200` thí sinh ảo, Randomized Top-5, max 25 câu)

| Ngân hàng câu hỏi | Ngưỡng `SE` | Số câu TB (`M6 ≤ 20`) | `% SE < ngưỡng` (`M7 ≥ 85%`) | `% Dừng sớm` | `RMSE(θ)` | `CEFR ±1` |
|---|---:|---:|---:|---:|---:|---:|
| 250 câu đều `[-4, +4]` | `0.35` | `24.41` | `0.0%` | `5.5%` | `0.3767` | `100.0%` |
| 250 câu đều `[-4, +4]` | `0.42` | `20.43` | `93.0%` | `100.0%` | `0.4581` | `100.0%` |
| **250 câu đều `[-4, +4]`** | **`0.45`** | **`17.29`** *(cohort chuẩn: `17.80`)* | **`91.5%–96.5%`** | **`100.0%`** | `0.4463` | `100.0%` |
| 237 câu `CLOTH` + `C1_PLUS` | `0.42` | `20.64` | `92.5%` | `100.0%` | `0.4162` | `100.0%` |
| **237 câu `CLOTH` + `C1_PLUS`** | **`0.45`** | **`17.45`** *(cohort chuẩn: `17.64`)* | **`92.5%–96.0%`** | **`100.0%`** | `0.4151` | `100.0%` |

---

## 3. Nội dung quyết định

1. **Giữ `CAT_MAX_ITEMS = 25`**, điều chỉnh ngưỡng dừng sớm **`CAT_SE_THRESHOLD` từ `0.35` lên `0.45`** cho giai đoạn Tiểu luận (Rasch 1PL).
2. **Bảo toàn ngưỡng `SE < 0.35` cho giai đoạn Khóa luận tốt nghiệp** khi nâng cấp sang mô hình **IRT 2PL** (với tham số phân biệt $a \approx 1.5 \Rightarrow I_{\max}(\theta) = 0.25 a^2 \approx 0.5625$, đạt `SE < 0.35` trong ~15 câu).
3. **Bổ sung kỹ thuật còn thiếu:** Khi cập nhật code `backend`, bổ sung đồng thời điều kiện hội tụ `ΔSE < 0.01` trong 3 câu liên tiếp cho Outlier Early Stop trong `CheckStoppingCriterionUseCase` theo đúng `SRS_TLCN_v3.0.md` Mục 4.5.
