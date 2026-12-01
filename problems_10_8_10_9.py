"""习题 10.8 与 10.9  求解（压弯/拉弯组合变形）
10.8: 立柱偏心受压，求 F2 偏心距 e 使截面不产生拉应力
10.9: 矩形截面偏心拉伸，由上/下表面应变求 F、e 并画正应力分布
"""
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["Noto Sans CJK SC", "Microsoft YaHei",
                                    "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

# ===================== 10.8 =====================
F1 = 100e3          # N
F2 = 45e3           # N
b = 180.0           # mm  (沿偏心方向的“宽度”，即截面宽度)
h = 300.0           # mm  (偏心方向尺寸，弯矩使 h 两侧产生应力)

N = F1 + F2         # 轴向压力 N（压）
A108 = b * h        # mm²
W108 = b * h**2 / 6 # 抗弯截面系数 mm³（绕 z 轴，弯曲使 h 边缘受力）

# 不产生拉应力条件：σ_edge = -N/A + M/W <= 0  →  M/W <= N/A
# M = F2 * e, 所以  F2*e/W <= N/A  →  e <= N*W/(A*F2)
e_max = N * W108 / (A108 * F2)
# 注意 W/A = h/6，故 e_max = (F1+F2)*h/(6*F2)
print("===== 习题 10.8 =====")
print(f"轴力 N = F1+F2 = {N/1e3:.0f} kN（压）")
print(f"截面 A = b*h = {A108:.0f} mm²,  W_z = b*h²/6 = {W108:.0f} mm³")
print(f"不产生拉应力条件:  F2*e / W_z <= N / A")
print(f"  →  e <= N*W_z/(A*F2) = (F1+F2)*h/(6*F2) = {e_max:.2f} mm")
print(f"结论: e = {e_max:.0f} mm 时截面恰好不出现拉应力\n")

# ===================== 10.9 =====================
E = 210e3           # MPa  (=210 GPa)
eps_a = 1000e-6     # 上表面应变
eps_b = 400e-6      # 下表面应变
b9 = 5.0            # mm  截面宽度（垂直于弯曲平面）
h9 = 25.0           # mm  截面高度（弯曲方向）

sigma_a = E * eps_a     # MPa  上表面应力
sigma_b = E * eps_b     # MPa  下表面应力

# 偏心拉伸: σ = F/A ± M/W,  M = F*e,  W = b*h²/6
# σ_a = F/A + 6Fe/(bh²)   (上表面拉应力更大)
# σ_b = F/A - 6Fe/(bh²)
sigma_avg = (sigma_a + sigma_b) / 2     # = F/A
sigma_bend = (sigma_a - sigma_b) / 2    # = 6Fe/(bh²) = M/W

A9 = b9 * h9
F9 = sigma_avg * A9 / 1000      # kN
W9 = b9 * h9**2 / 6
# M/W = sigma_bend → M = sigma_bend * W → F*e = sigma_bend*W
e9 = sigma_bend * W9 / (F9 * 1000)   # mm  (F9 in kN → *1000 N)

print("===== 习题 10.9 =====")
print(f"上表面应力 σ_a = E*ε_a = {sigma_a:.1f} MPa")
print(f"下表面应力 σ_b = E*ε_b = {sigma_b:.1f} MPa")
print(f"截面 A = b*h = {A9:.0f} mm²,  W = b*h²/6 = {W9:.2f} mm³")
print(f"平均应力 F/A = (σ_a+σ_b)/2 = {sigma_avg:.1f} MPa")
print(f"弯曲应力幅 M/W = (σ_a-σ_b)/2 = {sigma_bend:.1f} MPa")
print(f"拉力 F = (σ_avg)*A = {F9:.2f} kN")
print(f"偏心距 e = (M/W)*W / F = {e9:.3f} mm")

# ===== 画 10.9 正应力分布图 =====
y = np.linspace(-h9/2, h9/2, 200)   # y 从下(-h/2)到上(+h/2)
sigma = sigma_avg + (sigma_bend / (h9/2)) * y   # 线性分布

fig, ax = plt.subplots(figsize=(8, 6))
ax.plot(sigma, y, color="#2563EB", linewidth=2.5)
ax.fill_betweenx(y, 0, sigma, where=sigma >= 0, color="#93C5FD", alpha=0.4,
                 label="拉应力区")
ax.axvline(0, color="black", linewidth=1)
ax.axhline(0, color="#64748B", linestyle="--", linewidth=1, alpha=0.6,
           label="形心轴")

# 标注上下表面应力
ax.scatter([sigma_a, sigma_b], [h9/2, -h9/2], color="#1D4ED8", s=60, zorder=4)
ax.annotate(f"上表面 σ_a = {sigma_a:.0f} MPa",
            xy=(sigma_a, h9/2), xytext=(sigma_a - 30, h9/2 + 3),
            arrowprops=dict(arrowstyle="->", color="#1D4ED8"),
            fontsize=11, color="#1D4ED8")
ax.annotate(f"下表面 σ_b = {sigma_b:.0f} MPa",
            xy=(sigma_b, -h9/2), xytext=(sigma_b - 25, -h9/2 - 4),
            arrowprops=dict(arrowstyle="->", color="#1D4ED8"),
            fontsize=11, color="#1D4ED8")
ax.text(sigma_avg, 1, "F/A", color="#B91C1C", fontsize=11,
        ha="center", bbox=dict(boxstyle="round,pad=0.3", facecolor="white",
                                edgecolor="#FCA5A5"))

ax.text(0.02, 0.97,
        f"F = {F9:.2f} kN\n"
        f"e = {e9:.3f} mm\n"
        f"截面 b×h = {b9:.0f}×{h9:.0f} mm",
        transform=ax.transAxes, fontsize=11, va="top",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#EFF6FF",
                  edgecolor="#93C5FD"))

ax.set_xlabel("正应力 σ（MPa）", fontsize=12)
ax.set_ylabel("截面高度 y（mm）", fontsize=12)
ax.set_title("习题 10.9  偏心拉伸横截面上正应力分布",
             fontsize=14, fontweight="bold")
ax.legend(loc="lower right")
ax.grid(linestyle=":", alpha=0.4)
ax.spines[["top", "right"]].set_visible(False)
ax.set_xlim(-10, 230)
ax.set_ylim(-h9/2 - 5, h9/2 + 8)

fig.tight_layout()
out = Path(__file__).with_name("stress_distribution_10_9.png")
fig.savefig(out, dpi=200, bbox_inches="tight")
print(f"\n已保存应力分布图: {out}")
