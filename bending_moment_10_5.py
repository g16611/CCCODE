"""习题 10.5  AB 横梁（No.14 工字钢）强度校核与内力图
模型：A 铰支座，CD 为 45° 压杆，F=12 kN 竖直向下作用于 B。
AC 段：轴压 + 竖直平面内弯曲（M_z）
CB 段：仅竖直平面内弯曲
水平平面内弯矩 M_y 处处为零（没有侧向力）
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

# ===== 截面特性（No.14 工字钢）=====
A_cm2 = 21.516            # 截面面积 cm²
Wz_cm3 = 102              # 绕强轴（竖直弯曲）截面系数 cm³
Wy_cm3 = 16.1             # 绕弱轴（水平弯曲）截面系数 cm³
Wz_m3 = Wz_cm3 * 1e-6     # m³
A_m2 = A_cm2 * 1e-4       # m²

# ===== 载荷与反力 =====
F = 12                     # kN
L_AC = 1.0                 # m
L_CB = 1.0                 # m
R_Ax = -24                 # kN（负号表示向左）
R_Ay = -12                 # kN（负号表示向下）
F_C = 24 * np.sqrt(2)      # kN，CD 压杆轴力

# ===== 沿梁轴计算内力 =====
x = np.linspace(0, L_AC + L_CB, 1001)
# 轴力 N（压为负，拉为正）
N = np.where(x <= L_AC, -24.0, 0.0)          # kN
# M_z：绕工字钢强轴（竖直平面内弯曲），kN·m
Mz = np.where(x <= L_AC,
              R_Ay * x,                      # -12x
              R_Ay * x + 24 * (x - L_AC))    # 12x - 24
# M_y：绕工字钢弱轴（水平平面内弯曲），kN·m
My = np.zeros_like(x)

# ===== 应力校核 =====
# 危险截面：C 点 x = 1 m
M_max = 12e3                               # N·m
N_max = 24e3                               # N（压）
sigma_bend = M_max / Wz_m3                  # Pa
sigma_axial = N_max / A_m2                  # Pa（压）
sigma_max_MPa = (sigma_bend + sigma_axial) / 1e6   # MPa（下边缘压应力叠加）
sigma_top_MPa = (sigma_bend - sigma_axial) / 1e6   # MPa（上边缘：弯曲拉 - 轴压）
sigma_axial_MPa = sigma_axial / 1e6
sigma_bend_MPa = sigma_bend / 1e6

print(f"=== 强度校核 ===")
print(f"弯曲正应力  σ_b  = M/Wz = {sigma_bend_MPa:.1f} MPa  （下侧压/上侧拉）")
print(f"轴向压应力  σ_a  = N/A  = {sigma_axial_MPa:.1f} MPa")
print(f"下边缘最大压应力 σ_max = σ_b + σ_a = {sigma_max_MPa:.1f} MPa")
print(f"上边缘净拉应力   σ_top = σ_b - σ_a = {sigma_top_MPa:.1f} MPa")
print(f"许用应力 [σ] = 160 MPa, σ_max = {sigma_max_MPa:.1f} MPa < [σ]  → 安全 ✓")

# ===== 作图 =====
plt.rcParams["font.sans-serif"] = ["Noto Sans CJK SC", "Microsoft YaHei",
                                   "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

fig, axes = plt.subplots(3, 1, figsize=(10, 10), sharex=True)
fig.suptitle(
    r"习题 10.5  AB 横梁内力图（No.14 工字钢，$F=12\ \mathrm{kN}$）",
    fontsize=16, fontweight="bold")

# --- 轴力图 N ---
ax = axes[0]
ax.plot(x, N, color="#2563EB", linewidth=2.6)
ax.fill_between(x, 0, N, color="#93C5FD", alpha=0.3, label="轴压力")
ax.hlines(0, 0, 2, color="black", linewidth=1)
ax.scatter([0, 1, 2], [-24, -24, 0], color="#2563EB", zorder=3)
ax.annotate("−24 kN\n（压）", xy=(0.5, -24), xytext=(0.65, -22.5),
            arrowprops=dict(arrowstyle="->", color="#2563EB"),
            color="#1D4ED8", fontsize=11, fontweight="bold")
ax.annotate("0", xy=(2, 0), xytext=(1.86, 2), color="#1D4ED8", fontsize=10)
ax.set_title(r"(a) 轴力图 $N$", fontsize=13, loc="left")
ax.set_ylabel("N（kN）", fontsize=12)
ax.legend(loc="upper right")
ax.set_ylim(-30, 5)
ax.grid(axis="y", linestyle=":", alpha=0.45)

# --- M_z 图（绕强轴，竖直平面内弯曲）---
ax = axes[1]
ax.plot(x, Mz, color="#DC2626", linewidth=2.8, label=r"$M_z$")
ax.fill_between(x, 0, Mz, where=Mz < 0, color="#FCA5A5", alpha=0.35,
                label="上侧受拉区")
ax.fill_between(x, 0, Mz, where=Mz > 0, color="#FECACA", alpha=0.3)
ax.hlines(0, 0, 2, color="black", linewidth=1)
ax.scatter([0, 1, 2], [0, -12, 0], color="#DC2626", zorder=3)
ax.text(0.62, 0.18,
        r"$M_z(x)$:" "\n"
        r"  $0\leq x\leq1$ :  $-12x$ kN·m" "\n"
        r"  $1\leq x\leq2$ :  $12x-24$ kN·m",
        transform=ax.transAxes, fontsize=11,
        color="#991B1B", fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#FEF2F2",
                  edgecolor="#FCA5A5", alpha=0.95))
ax.annotate("-12 kN·m\n（C点最大）", xy=(1, -12), xytext=(0.2, -11.5),
            fontsize=10, color="#991B1B",
            arrowprops=dict(arrowstyle="->", color="#991B1B"))
ax.set_title(r"(b) $M_z$ 图（绕强轴，竖直平面内弯曲）", fontsize=13, loc="left")
ax.set_ylabel(r"$M_z$（kN·m）", fontsize=12)
ax.legend(loc="upper right")
ax.set_ylim(-16, 4)
ax.grid(axis="y", linestyle=":", alpha=0.45)

# --- M_y 图（绕弱轴，水平平面内弯曲）---
ax = axes[2]
ax.plot(x, My, color="#059669", linewidth=2.2)
ax.hlines(0, 0, 2, color="black", linewidth=1)
ax.text(0.5, 0.04,
        r"$M_y \equiv 0$   （无侧向力，水平平面内无弯曲）",
        transform=ax.transAxes, ha="center", fontsize=12,
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#ECFDF5",
                  edgecolor="#6EE7B7", alpha=0.95))
ax.set_title(r"(c) $M_y$ 图（绕弱轴，水平平面内弯曲）", fontsize=13, loc="left")
ax.set_ylabel(r"$M_y$（kN·m）", fontsize=12)
ax.set_xlabel("截面位置 x（m）", fontsize=12)
ax.set_ylim(-1, 1)
ax.grid(axis="y", linestyle=":", alpha=0.45)

# ===== 公共标注 =====
for ax in axes:
    ax.axvline(L_AC, color="#64748B", linestyle="--", linewidth=1, alpha=0.7)
    ax.set_xlim(-0.05, 2.05)
    ax.spines[["top", "right"]].set_visible(False)

axes[2].set_xticks([0, 1, 2])
axes[2].set_xticklabels(["0\nA(铰)", "1\nC\n(CD作用点)", "2\nB\n(F作用点)"])

# ===== 底部应力标注 =====
fig.text(0.5, 0.005,
         f"强度校核：σ_max = |M|/W_z + |N|/A = "
         f"M_max(12 kN·m)/102 cm³ + N(24 kN)/21.5 cm² = "
         f"{sigma_max_MPa:.1f} MPa < [σ] = 160 MPa  → 安全  ✓",
         ha="center", fontsize=11,
         bbox=dict(boxstyle="round,pad=0.5", facecolor="#FEF3C7",
                   edgecolor="#F59E0B", alpha=0.95))

fig.tight_layout(rect=[0, 0.04, 1, 0.95])
out = Path(__file__).with_name("diagram_10_5.png")
fig.savefig(out, dpi=200, bbox_inches="tight")
print(f"\n已保存图像：{out}")
