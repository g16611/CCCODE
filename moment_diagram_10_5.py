"""习题 10.5  AB 横梁弯矩图（No.14 工字钢，F = 12 kN）
取 A 为原点，x 向右（单位 m）。
C 点为 CD 压杆作用点（x = 1 m），B 点为自由端（x = 2 m）。

由平衡求得 CD 杆对梁的竖向分力为 24 kN（向上），
由此得各段弯矩（下侧受拉为正，即正弯矩）：
    AC 段：M_z(x) = -12x          (0 ≤ x ≤ 1)
    CB 段：M_z(x) = 12x - 24      (1 ≤ x ≤ 2)
梁内只有竖直平面内的弯矩 M_z，水平平面内 M_y ≡ 0。
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.sans-serif"] = ["Noto Sans CJK SC", "Microsoft YaHei",
                                    "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

# ===== 弯矩函数 =====
x = np.linspace(0, 2, 1001)
Mz = np.where(x <= 1, -12 * x, 12 * x - 24)   # kN·m

M_max = 12.0                                   # |M|max，kN·m（C 点）

# ===== 绘图 =====
fig, ax = plt.subplots(figsize=(10, 5.6))

ax.plot(x, Mz, color="#DC2626", linewidth=3, label=r"$M_z(x)$")
ax.fill_between(x, 0, Mz, color="#FCA5A5", alpha=0.35)
ax.axhline(0, color="black", linewidth=1.2)

# 关键点
ax.scatter([0, 1, 2], [0, -12, 0], color="#B91C1C", s=60, zorder=4)
ax.annotate("C 点  $M_z=-12$ kN·m\n（最大负弯矩）",
            xy=(1, -12), xytext=(1.10, -6.2),
            arrowprops=dict(arrowstyle="->", color="#991B1B", lw=1.4),
            color="#991B1B", fontsize=12, fontweight="bold")
ax.annotate("A 处 $M=0$", xy=(0, 0), xytext=(0.06, 0.8),
            color="#374151", fontsize=11)
ax.annotate("B 处 $M=0$", xy=(2, 0), xytext=(1.72, 0.8),
            color="#374151", fontsize=11)

# 函数表达式（放左下空白处）
ax.text(0.02, 0.03,
        r"AC 段:  $M_z=-12x$   $(0\leq x\leq1)$" "\n"
        r"CB 段:  $M_z=12x-24$   $(1\leq x\leq2)$" "\n"
        r"（单位 kN·m，$x$ 单位 m）",
        transform=ax.transAxes, fontsize=11, va="bottom",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#FEF2F2",
                  edgecolor="#FCA5A5", alpha=0.95))

# 受拉侧说明
ax.text(0.99, 0.97, "全梁为负弯矩（上侧受拉）",
        transform=ax.transAxes, ha="right", va="top", fontsize=12,
        color="#7F1D1D", fontweight="bold")

# My 说明
ax.text(0.985, 0.04,
        r"$M_y \equiv 0$（无侧向力，水平面内无弯曲）",
        transform=ax.transAxes, ha="right", fontsize=11,
        color="#065F46",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#ECFDF5",
                  edgecolor="#6EE7B7", alpha=0.95))

# 轴、辅助线
ax.axvline(1, color="#64748B", linestyle="--", linewidth=1, alpha=0.7)
ax.set_xlim(-0.05, 2.05)
ax.set_ylim(-16, 4)
ax.set_xticks([0, 1, 2])
ax.set_xticklabels(["0\nA(铰支座)", "1\nC(CD杆作用点)", "2\nB(F=12kN)"])
ax.set_xlabel("截面位置 x（m）", fontsize=12)
ax.set_ylabel(r"弯矩 $M_z$（kN·m）", fontsize=12)
ax.set_title("习题 10.5  弯矩图（No.14 工字钢，$F=12\\ \\mathrm{kN}$）",
             fontsize=15, fontweight="bold")
ax.grid(axis="y", linestyle=":", alpha=0.45)
ax.spines[["top", "right"]].set_visible(False)

fig.tight_layout()
out = Path(__file__).with_name("moment_diagram_10_5.png")
fig.savefig(out, dpi=200, bbox_inches="tight")
print(f"|M|max = {M_max} kN·m（C 点）")
print(f"已保存：{out}")
