from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

# 中文显示
plt.rcParams["font.sans-serif"] = [
    "Noto Sans CJK SC",
    "Microsoft YaHei",
    "SimHei",
    "DejaVu Sans",
]
plt.rcParams["axes.unicode_minus"] = False

# x 从固定端向右，单位：m；弯矩按大小绘制，单位：kN·m
x = np.linspace(0, 2, 1001)
Mz = np.where(x <= 1, 1.65 * (1 - x), 0.0)
My = 0.8 * (2 - x)

fig, axes = plt.subplots(2, 1, figsize=(10, 8), sharex=True)
fig.suptitle("习题 10.4  弯矩图（弯矩大小）", fontsize=18, fontweight="bold")

# Mz：由 F2 引起
ax = axes[0]
ax.plot(x, Mz, color="#2563EB", linewidth=2.8, label=r"$M_z$")
ax.fill_between(x, 0, Mz, color="#60A5FA", alpha=0.28)
ax.scatter([0, 1], [1.65, 0], color="#2563EB", zorder=3)
ax.annotate("1.65 kN·m", xy=(0, 1.65), xytext=(0.12, 1.69),
            arrowprops={"arrowstyle": "->", "color": "#2563EB"},
            color="#1D4ED8", fontsize=12)
ax.text(0.97, 0.88,
        r"$M_z=1.65(1-x)\quad(0\leq x\leq1)$" "\n"
        r"$M_z=0\quad(1\leq x\leq2)$",
        transform=ax.transAxes, ha="right", va="top", fontsize=11,
        bbox={"boxstyle": "round,pad=0.4", "facecolor": "white",
              "edgecolor": "#93C5FD", "alpha": 0.95})
ax.set_title(r"(a) $M_z$ 图（由 $F_2=1.65\ \mathrm{kN}$ 引起）",
             fontsize=14, loc="left")
ax.set_ylabel(r"$M_z$（kN·m）", fontsize=12)
ax.legend(loc="upper right")

# My：由 F1 引起
ax = axes[1]
ax.plot(x, My, color="#EA580C", linewidth=2.8, label=r"$M_y$")
ax.fill_between(x, 0, My, color="#FB923C", alpha=0.25)
ax.scatter([0, 1, 2], [1.6, 0.8, 0], color="#EA580C", zorder=3)
ax.annotate("1.60 kN·m", xy=(0, 1.6), xytext=(0.12, 1.64),
            arrowprops={"arrowstyle": "->", "color": "#EA580C"},
            color="#C2410C", fontsize=12)
ax.annotate("0.80 kN·m", xy=(1, 0.8), xytext=(1.12, 0.98),
            arrowprops={"arrowstyle": "->", "color": "#EA580C"},
            color="#C2410C", fontsize=12)
ax.text(0.97, 0.42, r"$M_y=0.8(2-x)\quad(0\leq x\leq2)$",
        transform=ax.transAxes, ha="right", va="top", fontsize=11,
        bbox={"boxstyle": "round,pad=0.4", "facecolor": "white",
              "edgecolor": "#FDBA74", "alpha": 0.95})
ax.set_title(r"(b) $M_y$ 图（由 $F_1=0.80\ \mathrm{kN}$ 引起）",
             fontsize=14, loc="left")
ax.set_ylabel(r"$M_y$（kN·m）", fontsize=12)
ax.set_xlabel("截面位置 x（m）", fontsize=12)
ax.legend(loc="upper right")

# 公共坐标样式
for ax in axes:
    ax.axhline(0, color="black", linewidth=1)
    ax.axvline(1, color="#64748B", linestyle="--", linewidth=1, alpha=0.75)
    ax.set_xlim(-0.06, 2.06)
    ax.set_ylim(-0.08, 1.88)
    ax.set_yticks([0, 0.4, 0.8, 1.2, 1.6])
    ax.grid(axis="y", linestyle=":", alpha=0.45)
    ax.spines[["top", "right"]].set_visible(False)

axes[1].set_xticks([0, 1, 2])
axes[1].set_xticklabels(["0\n固定端", "1\n$F_2$ 作用点", "2\n自由端"])

fig.tight_layout(rect=[0, 0, 1, 0.96])
output = Path(__file__).with_name("bending_moment_diagrams.png")
fig.savefig(output, dpi=200, bbox_inches="tight")
print(f"已保存：{output}")
