"""Sinh hình Chương 2 (tính toán thuần từ công thức, không dùng dữ liệu thật)."""
import math, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['font.size'] = 11
OUT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'fig')
os.makedirs(OUT, exist_ok=True)
th = [-4 + i * 0.01 for i in range(801)]
# Hình 2.1: ICC và thông tin của câu b = 0 và b = 1.5
fig, ax = plt.subplots(1, 2, figsize=(8.6, 3.2))
for b, ls in ((0.0, '-'), (1.5, '--')):
    p = [1 / (1 + math.exp(-(t - b))) for t in th]
    ax[0].plot(th, p, ls, color='#1f4e79', label=f'b = {b:g}')
    ax[1].plot(th, [x * (1 - x) for x in p], ls, color='#1f4e79', label=f'b = {b:g}')
ax[0].set_title('(a) Đường cong đặc trưng câu hỏi P(θ)'); ax[0].set_xlabel('θ'); ax[0].set_ylabel('P(θ)')
ax[1].set_title('(b) Hàm thông tin I(θ), cực đại 0,25 tại θ = b'); ax[1].set_xlabel('θ'); ax[1].set_ylabel('I(θ)')
ax[1].axhline(0.25, color='grey', lw=0.6, ls=':')
for a in ax: a.grid(alpha=0.3); a.legend(frameon=False)
fig.tight_layout(); fig.savefig(os.path.join(OUT, 'h2_1_icc_info.png'), dpi=200); plt.close(fig)
# Hình 2.2: cận dưới SE theo số câu, 1PL vs 2PL (a=1,5)
n = list(range(1, 36))
se1 = [1 / math.sqrt(1 + k * 0.25) for k in n]
se2 = [1 / math.sqrt(1 + k * 0.25 * 1.5 ** 2) for k in n]
fig, ax = plt.subplots(figsize=(7.2, 3.4))
ax.plot(n, se1, color='#1f4e79', label='Rasch 1PL (I_max = 0,25)')
ax.plot(n, se2, '--', color='#c55a11', label='2PL, a = 1,5 (I_max ≈ 0,5625)')
ax.axhline(0.45, color='#1f4e79', lw=0.8, ls=':'); ax.text(30.5, 0.455, 'SE = 0,45', fontsize=9)
ax.axhline(0.35, color='#c55a11', lw=0.8, ls=':'); ax.text(30.5, 0.355, 'SE = 0,35', fontsize=9)
ax.axvline(25, color='grey', lw=0.8); ax.text(25.3, 0.8, 'trần 25 câu', fontsize=9)
ax.set_xlabel('Số câu đã trả lời n'); ax.set_ylabel('Cận dưới SE (xấp xỉ Laplace)')
ax.grid(alpha=0.3); ax.legend(frameon=False)
fig.tight_layout(); fig.savefig(os.path.join(OUT, 'h2_2_se_bound.png'), dpi=200); plt.close(fig)
print('ok')
