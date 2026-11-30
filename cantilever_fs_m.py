# -*- coding: utf-8 -*-
"""10.3 悬臂梁：竖直方向(y向)剪力图、弯矩图"""
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

mpl.rcParams['font.sans-serif'] = ['Noto Sans CJK SC', 'Noto Sans CJK JP', 'DejaVu Sans']
mpl.rcParams['axes.unicode_minus'] = False

# ---------------- 1. 已知参数 ----------------
l  = 3.0                                  # 梁长 m
q  = 5.0                                  # 均布载荷 kN/m
F  = 25.0                                 # 集中力 kN
Fy = F * np.sin(np.deg2rad(30))           # 竖直分量 = 12.5 kN
RA = q * l + Fy                           # 固定端反力 27.5 kN
MA = q * l**2 / 2 + Fy * l                # 固定端弯矩 60 kN·m

# ---------------- 2. 内力方程 ----------------
x  = np.linspace(0, l, 601)
Fs = RA - q * x                                   # F_S = 27.5 - 5x
M  = -(0.5 * q * (l - x)**2 + Fy * (l - x))       # M = -[2.5(3-x)^2 + 12.5(3-x)]

print(f"RA={RA:.2f} kN, MA={MA:.2f} kN·m")
print(f"Fs(0)={Fs[0]:.2f}, Fs(3-)={Fs[-1]:.2f}")
print(f"M(0)={M[0]:.2f}, M(1.5)={M[np.argmin(abs(x-1.5))]:.2f}, M(3)={M[-1]:.2f}")

# ---------------- 3. 画图 ----------------
fig, axs = plt.subplots(3, 1, figsize=(8, 8.5), sharex=True,
                        gridspec_kw={'height_ratios': [0.75, 1, 1.15], 'hspace': 0.28})

# ---- (1) 受力简图 ----
ax = axs[0]
ax.plot([0, l], [0, 0], 'k', lw=3, solid_capstyle='butt')       # 梁
for yy in np.linspace(-0.35, 0.35, 8):                          # 固定端阴影
    ax.plot([0, -0.12], [yy, yy + 0.06], 'k', lw=1)
ax.plot([0, 0], [-0.4, 0.4], 'k', lw=2)
for xi in np.linspace(0.05, l - 0.05, 11):                      # 均布载荷
    ax.annotate('', xy=(xi, 0.02), xytext=(xi, 0.75),
                arrowprops=dict(arrowstyle='-|>', lw=1, color='C0'))
ax.plot([0, l], [0.75, 0.75], color='C0', lw=1.2)
ax.annotate('', xy=(l, 0.02), xytext=(l, 0.75),
            arrowprops=dict(arrowstyle='-|>', lw=2, color='C3'))
ax.text(l / 2, 0.95, r'$q=5\ \mathrm{kN/m}$', ha='center', color='C0', fontsize=11)
ax.text(l - 0.12, 0.55, r'$F_y=12.5\ \mathrm{kN}$', ha='right', color='C3', fontsize=11)
ax.annotate('', xy=(l, -0.62), xytext=(0, -0.62),
            arrowprops=dict(arrowstyle='<|-|>', lw=1))
ax.text(l / 2, -0.78, r'$l=3\ \mathrm{m}$', ha='center', va='top', fontsize=11)
ax.set_ylim(-1.0, 1.15); ax.set_yticks([])
ax.set_title('10.3 悬臂梁（No.25b）— 竖直方向受力', fontsize=12)

# ---- (2) 剪力图 ----
ax = axs[1]
ax.fill_between(x, Fs, 0, color='C0', alpha=0.25)
ax.plot(x, Fs, 'C0', lw=2)
ax.plot([l, l], [Fs[-1], 0], 'C0--', lw=1.5)      # 自由端集中力引起的突变
ax.plot([l], [0], 'C0o')
ax.axhline(0, color='k', lw=0.8)
ax.annotate(f'{Fs[0]:.1f}', (0, Fs[0]), xytext=(8, 4), textcoords='offset points', fontsize=10)
ax.annotate(f'{Fs[-1]:.1f}', (l, Fs[-1]), xytext=(-26, 6), textcoords='offset points', fontsize=10)
ax.annotate('突变 → 0', (l, Fs[-1] / 2), xytext=(-60, 0), textcoords='offset points',
            fontsize=9, color='C0', va='center')
ax.set_ylabel(r'$F_S$ / kN')
ax.set_title(r'剪力图  $F_S(x)=27.5-5x$  （斜直线，斜率 $-q$）', fontsize=11)
ax.set_ylim(-2, 32); ax.grid(alpha=0.3)

# ---- (3) 弯矩图 ----
ax = axs[2]
ax.fill_between(x, M, 0, color='C3', alpha=0.25)
ax.plot(x, M, 'C3', lw=2)
ax.axhline(0, color='k', lw=0.8)
ax.plot([0], [M[0]], 'C3o')
ax.annotate(f'{M[0]:.0f}', (0, M[0]), xytext=(10, -2), textcoords='offset points', fontsize=10)
ax.annotate(f'{M[np.argmin(abs(x-1.5))]:.1f}', (1.5, M[np.argmin(abs(x-1.5))]),
            xytext=(0, -14), textcoords='offset points', ha='center', fontsize=9)
ax.text(1.5, 8, '上翼缘受拉（负弯矩）', ha='center', fontsize=9, color='C3')
ax.set_ylabel(r'$M$ / kN·m')
ax.set_xlabel(r'$x$ / m  （自固定端量起）')
ax.set_title(r'弯矩图  $M(x)=-[2.5(3-x)^2+12.5(3-x)]$  （抛物线，开口向下）', fontsize=11)
ax.set_ylim(-68, 20); ax.set_xlim(-0.1, l + 0.1); ax.grid(alpha=0.3)

fig.suptitle('10.3 悬臂梁 y 向剪力图与弯矩图', fontsize=13, y=0.995)
fig.savefig('/workspace/10-3_FS_M.png', dpi=180, bbox_inches='tight')
print('saved: /workspace/10-3_FS_M.png')
