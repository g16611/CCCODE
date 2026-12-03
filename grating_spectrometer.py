# -*- coding: utf-8 -*-
"""
平行光管 — 光栅 — 望远镜（分光计）光路示意图
运行: python3 grating_spectrometer.py
输出: grating_spectrometer.jpg
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Arc

plt.rcParams['font.sans-serif'] = ['Noto Sans CJK SC', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['mathtext.fontset'] = 'dejavusans'

# ---------------- 基本参数 ----------------
O = np.array([6.2, 0.0])            # 光栅中心（望远镜旋转中心）
THETA = np.deg2rad(30.0)            # 衍射角
DARK = '#222222'
C_INC = '#e39b2f'                   # 入射平行光
C0 = '#d64545'                      # 0 级
CP = '#2a9d8f'                      # +1 级
CM = '#3d6fb5'                      # -1 级

fig, ax = plt.subplots(figsize=(14, 8.4))
ax.set_xlim(-4.9, 14.0)
ax.set_ylim(-4.4, 4.6)
ax.set_aspect('equal')
ax.axis('off')
ax.set_title('平行光管—光栅—望远镜（分光计）光路示意图', fontsize=16, pad=14)


# ---------------- 工具函数 ----------------
def biconvex_lens(xc, h, w, fc='#cfe6ff', ec='#2b6cb0', lw=2.2):
    """双凸透镜：两段余弦曲线围成的透镜形"""
    y = np.linspace(-h, h, 300)
    xr = w * np.cos(np.pi * y / (2 * h))
    pts = np.concatenate([np.column_stack([xc + xr, y]),
                          np.column_stack([xc - xr[::-1], y[::-1]])])
    ax.add_patch(Polygon(pts, closed=True, facecolor=fc, edgecolor=ec,
                         lw=lw, zorder=6))


def draw_telescope(ang, r0=2.9, L=3.2, hw=0.35, face='#eaf1f8',
                   edge='#33608f', lw=1.5, ls='-', z=6, lens_lines=True):
    """沿 ang 方向画一个望远镜：镜筒 + 目镜 + 物镜/目镜线"""
    u = np.array([np.cos(ang), np.sin(ang)])
    n = np.array([-np.sin(ang), np.cos(ang)])
    P = O + r0 * u
    M = P + 0.84 * L * u
    Q = P + L * u
    ew = hw * 0.52
    tube = np.array([P + hw * n, M + hw * n, M - hw * n, P - hw * n])
    eye = np.array([M + ew * n, Q + ew * n, Q - ew * n, M - ew * n])
    ax.add_patch(Polygon(tube, closed=True, facecolor=face, edgecolor=edge,
                         lw=lw, ls=ls, zorder=z))
    ax.add_patch(Polygon(eye, closed=True, facecolor=face, edgecolor=edge,
                         lw=lw, ls=ls, zorder=z))
    if lens_lines:
        for pt, half, wdt in ((P, hw, 2.6), (Q, ew, 2.0)):
            a = pt - half * n
            b = pt + half * n
            ax.plot([a[0], b[0]], [a[1], b[1]], color='#2b6cb0',
                    lw=wdt, solid_capstyle='round', zorder=z + 1)


def draw_ray(ang, r_end, color, lw=1.9, ls='-', z=7, start=0.14):
    u = np.array([np.cos(ang), np.sin(ang)])
    p0 = O + start * u
    p1 = O + r_end * u
    ax.annotate('', xy=p1, xytext=p0,
                arrowprops=dict(arrowstyle='-|>', color=color, lw=lw, ls=ls,
                                mutation_scale=16, shrinkA=0, shrinkB=0),
                zorder=z)


# ---------------- 光轴 / 中心法线 ----------------
ax.plot([6.35, 13.6], [0, 0], color='#8a8a8a', lw=1.0,
        ls=(0, (6, 4)), zorder=1)
ax.text(8.45, -0.80, '中心法线', fontsize=9.5, color='#6f6f6f', zorder=9)

# ---------------- 平行光管（镜筒 + 凸透镜） ----------------
ax.add_patch(Rectangle((-3.6, -0.9), 3.5, 1.8, facecolor='#fbfbfb',
                       edgecolor=DARK, lw=1.5, zorder=3))
# 光源狭缝
ax.plot([-3.48, -3.48], [-0.18, 0.18], color='#ffb703', lw=4.5,
        solid_capstyle='round', zorder=5)
biconvex_lens(0.0, 0.9, 0.24)
ax.plot([-0.02, -0.02], [-0.9, -0.86], color=DARK, lw=1.5, zorder=5)

# 平行光束
for yy in (-0.6, -0.3, 0.0, 0.3, 0.6):
    ax.annotate('', xy=(6.0, yy), xytext=(0.26, yy),
                arrowprops=dict(arrowstyle='-|>', color=C_INC, lw=1.6,
                                mutation_scale=11, shrinkA=0, shrinkB=0),
                zorder=4)
ax.text(3.0, 1.02, '平行光', fontsize=11, color='#a86a12',
        ha='center', zorder=9)

ax.annotate('平行光管', xy=(-2.4, 0.9), xytext=(-2.6, 1.95),
            fontsize=12, ha='center', color=DARK,
            arrowprops=dict(arrowstyle='-|>', lw=1.2, color=DARK,
                            shrinkA=2, shrinkB=2))
ax.annotate('凸透镜', xy=(-0.05, -0.62), xytext=(-0.7, -1.95),
            fontsize=11.5, ha='center', color='#2b6cb0',
            arrowprops=dict(arrowstyle='-|>', lw=1.2, color='#2b6cb0',
                            shrinkA=2, shrinkB=2))
ax.annotate('光源（狭缝）', xy=(-3.05, -0.2), xytext=(-3.35, -1.5),
            fontsize=9.5, ha='center', color='#8a5a00',
            arrowprops=dict(arrowstyle='-|>', lw=1.0, color='#8a5a00',
                            shrinkA=2, shrinkB=2))

# ---------------- 光栅 ----------------
ax.add_patch(Rectangle((6.05, -1.85), 0.30, 3.70, facecolor='#e6e6e6',
                       edgecolor='#333333', lw=1.2, hatch='////', zorder=5))
for xx in (6.05, 6.35):
    ax.plot([xx, xx], [-1.85, 1.85], color='#333333', lw=1.6, zorder=6)
ax.plot(*O, marker='o', ms=4, color=DARK, zorder=9)

ax.annotate('光栅', xy=(6.2, 1.86), xytext=(5.30, 2.50),
            fontsize=12, ha='center', color=DARK,
            arrowprops=dict(arrowstyle='-|>', lw=1.2, color=DARK,
                            shrinkA=2, shrinkB=2))

# 光栅常数 d：相邻两缝的间距
y1, y2 = 1.24, 1.56
for yy in (y1, y2):
    ax.plot([6.00, 6.52], [yy, yy], color='#111111', lw=2.2, zorder=7)
ax.annotate('', xy=(6.72, y1), xytext=(6.72, y2),
            arrowprops=dict(arrowstyle='<|-|>', color=DARK, lw=1.2,
                            mutation_scale=10), zorder=7)
ax.text(6.86, 0.5 * (y1 + y2), r'$d$', fontsize=14, va='center', zorder=9)
ax.text(7.16, 0.5 * (y1 + y2), '光栅常数', fontsize=10,
        va='center', color='#444444', zorder=9)

# ---------------- 望远镜（0° 虚影 + θ 实位） ----------------
draw_telescope(0.0, face='none', edge='#9a9a9a', ls=(0, (5, 3)),
               lw=1.3, z=3, lens_lines=False)
ax.text(12.55, -0.72, '望远镜 0° 位置', fontsize=9, color='#8a8a8a',
        zorder=9)
draw_telescope(THETA, face='#eaf1f8', edge='#33608f', lw=1.6, z=6)
ax.annotate('望远镜', xy=(10.05, 2.44), xytext=(9.05, 2.95),
            fontsize=12, ha='center', color='#33608f',
            arrowprops=dict(arrowstyle='-|>', lw=1.2, color='#33608f',
                            shrinkA=2, shrinkB=2))

# ---------------- 衍射光线 ----------------
draw_ray(0.0, 13.55, C0, lw=2.1)                 # 0 级
draw_ray(THETA, 7.35, CP, lw=1.9)                # +1 级
draw_ray(-THETA, 7.35, CM, lw=1.9)               # -1 级
ax.text(13.45, 0.30, r'$k=0$（直射）', fontsize=11, color=C0,
        ha='right', zorder=9)
ax.text(12.60, 3.82, r'$k=+1$', fontsize=12, color=CP, ha='left', zorder=9)
ax.text(12.75, -3.98, r'$k=-1$', fontsize=12, color=CM, ha='left', zorder=9)

# ---------------- 衍射角 θ（与中心法线夹角） ----------------
r_ang = 1.55
ax.add_patch(Arc(O, 2 * r_ang, 2 * r_ang, theta1=0, theta2=30,
                 color='#444444', lw=1.3, zorder=8))
ax.add_patch(Arc(O, 2 * r_ang, 2 * r_ang, theta1=-30, theta2=0,
                 color='#444444', lw=1.3, zorder=8))
for a in (15.0, -15.0):
    ar = np.deg2rad(a)
    ax.text(O[0] + 1.92 * np.cos(ar), O[1] + 1.92 * np.sin(ar),
            r'$\theta$', fontsize=14, ha='center', va='center', zorder=9)

# 望远镜旋转弧
r_rot = 2.45
ax.add_patch(Arc(O, 2 * r_rot, 2 * r_rot, theta1=0, theta2=30,
                 color='#7a7a7a', lw=1.2, ls=(0, (4, 3)), zorder=4))
a_end = np.deg2rad(30.0)
a_pre = np.deg2rad(26.0)
ax.annotate('', xy=O + r_rot * np.array([np.cos(a_end), np.sin(a_end)]),
            xytext=O + r_rot * np.array([np.cos(a_pre), np.sin(a_pre)]),
            arrowprops=dict(arrowstyle='-|>', color='#7a7a7a', lw=1.2,
                            mutation_scale=12), zorder=5)
ax.text(8.98, 0.62, '绕光栅中心旋转', fontsize=9.5, color='#6f6f6f',
        ha='left', zorder=9)

# ---------------- 公式与图注 ----------------
ax.text(-4.65, -2.95,
        '光栅方程：$d\\sin\\theta = k\\lambda$    （$k = 0,\\ \\pm1,\\ \\pm2,\\ \\cdots$）\n'
        '$\\theta$：衍射角      $d$：光栅常数      $k$：衍射级次',
        fontsize=11, ha='left', va='center', color='#333333',
        bbox=dict(boxstyle='round,pad=0.45', facecolor='#fffbe8',
                  edgecolor='#e0c97f', lw=1.0), zorder=9)

fig.subplots_adjust(left=0.01, right=0.99, top=0.93, bottom=0.01)
fig.savefig('/workspace/grating_spectrometer.jpg', dpi=220,
            facecolor='white', format='jpg', pil_kwargs={'quality': 95})
print('saved: /workspace/grating_spectrometer.jpg')
