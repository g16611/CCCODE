# -*- coding: utf-8 -*-
"""
悬臂梁 剪力图(SFD) 与 弯矩图(BMD)
左端固定, 右端自由, 长度 l = 3 m
全梁均布荷载 q = 5 kN/m (向下)
自由端集中力 F = 21.5 kN (向下)
坐标 X: 从固定端(左)指向自由端(右), X in [0, l]
"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib

# 中文字体
matplotlib.rcParams['font.sans-serif'] = ['Noto Sans CJK SC', 'WenQuanYi Micro Hei', 'DejaVu Sans']
matplotlib.rcParams['axes.unicode_minus'] = False

# ---- 参数 ----
q = 5.0      # kN/m
F = 21.5     # kN
l = 3.0      # m

X = np.linspace(0, l, 400)          # 从固定端到自由端
a = l - X                            # 截面到自由端的距离

# 剪力 (右侧隔离体向下荷载之和)
V = F + q * a
# 弯矩 (上部受拉 -> 按"下部受拉为正"取负)
M = -(F * a + 0.5 * q * a**2)

# ---- 关键值 ----
V_fix, V_free = F + q * l, F          # 36.5, 21.5
M_fix = -(F * l + 0.5 * q * l**2)    # -87
print(f"固定端剪力 V(0) = {V_fix:.2f} kN")
print(f"自由端剪力 V(l) = {V_free:.2f} kN")
print(f"固定端弯矩 M(0) = {M_fix:.2f} kN·m (上部受拉)")
print(f"自由端弯矩 M(l) = 0")

# ---- 绘图 ----
fig, axes = plt.subplots(3, 1, figsize=(10, 9), sharex=True,
                         gridspec_kw={'height_ratios': [1, 1.2, 1.4]})

# ===== 1. 梁示意图 =====
ax0 = axes[0]
ax0.plot([0, l], [0, 0], color='black', lw=4, solid_capstyle='butt')
# 固定端符号 (左)
for i in range(6):
    ax0.plot([0, -0.18], [-0.5 + i*0.2, -0.5 + i*0.2 - 0.12], color='black', lw=1.2)
ax0.plot([0, 0], [-0.6, 0.6], color='black', lw=2)
# 均布荷载箭头
nq = 12
for xi in np.linspace(0.05, l - 0.05, nq):
    ax0.annotate('', xy=(xi, -0.45), xytext=(xi, 0.15),
                 arrowprops=dict(arrowstyle='->', color='tab:blue', lw=1.4))
ax0.text(l/2, -0.62, f'q = {q:g} kN/m', ha='center', color='tab:blue', fontsize=12)
# 集中力 F (自由端)
ax0.annotate('', xy=(l, -0.7), xytext=(l, -0.05),
             arrowprops=dict(arrowstyle='->', color='tab:red', lw=2))
ax0.text(l + 0.05, -0.45, f'F = {F:g} kN', color='tab:red', fontsize=12, va='center')
ax0.text(l/2, 0.25, f'悬臂梁  l = {l:g} m', ha='center', fontsize=12)
ax0.set_xlim(-0.5, l + 0.7)
ax0.set_ylim(-1.0, 0.8)
ax0.axis('off')
ax0.set_title('梁的计算简图', fontsize=13)

# ===== 2. 剪力图 =====
ax1 = axes[1]
ax1.plot(X, V, color='tab:blue', lw=2)
ax1.fill_between(X, 0, V, color='tab:blue', alpha=0.15)
ax1.axhline(0, color='black', lw=0.8)
ax1.set_ylabel('剪力 V (kN)', fontsize=12)
ax1.set_title('剪力图 (SFD)', fontsize=13)
# 标注端点值
ax1.plot(0, V_fix, 'ko'); ax1.plot(l, V_free, 'ko')
ax1.annotate(f'{V_fix:.1f}', xy=(0, V_fix), xytext=(0.08, V_fix + 1.2), fontsize=11)
ax1.annotate(f'{V_free:.1f}', xy=(l, V_free), xytext=(l - 0.35, V_free + 1.2), fontsize=11)
ax1.set_ylim(0, max(V) * 1.25)
ax1.grid(True, alpha=0.3)

# ===== 3. 弯矩图 =====
ax2 = axes[2]
ax2.plot(X, M, color='tab:red', lw=2)
ax2.fill_between(X, 0, M, color='tab:red', alpha=0.15)
ax2.axhline(0, color='black', lw=0.8)
ax2.set_ylabel('弯矩 M (kN·m)', fontsize=12)
ax2.set_xlabel('X  (m)', fontsize=12)
ax2.set_title('弯矩图 (BMD) — 上部受拉画在基线下方', fontsize=13)
ax2.plot(0, M_fix, 'ko'); ax2.plot(l, 0, 'ko')
ax2.annotate(f'{M_fix:.1f}', xy=(0, M_fix), xytext=(0.08, M_fix - 4), fontsize=11, color='tab:red')
ax2.annotate('0', xy=(l, 0), xytext=(l - 0.12, 3), fontsize=11)
ax2.text(l/2, M_fix/2, '上部受拉', ha='center', fontsize=11, color='tab:red',
         bbox=dict(boxstyle='round', fc='white', ec='tab:red', alpha=0.8))
ax2.set_ylim(M_fix * 1.25, max(M) * 1.4 + 4)
ax2.grid(True, alpha=0.3)

plt.tight_layout()
out = '/workspace/sfd_bmd.png'
plt.savefig(out, dpi=150, bbox_inches='tight')
print(f'图已保存: {out}')
plt.show()
