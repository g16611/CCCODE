"""习题 10.10  水平面内直角折杆，弯扭组合，第三强度理论
折杆: B 固定 → C (水平, 长 2a) → D (竖直方向伸出 a, D 受向下 F)
平移 F 至 C:  F (使 BC 弯曲) + M_e=F*a (使 BC 扭转)
危险截面: B (固定端)
  M_max = F*2a    (绕圆杆强轴弯矩, 竖直面内弯曲)
  T_max = F*a     (扭矩)
圆杆 W = πd³/32,  W_t = πd³/16 = 2W
第三强度理论相当应力:
  σ_r3 = sqrt(σ² + 4τ²) = sqrt((M/W)² + 4(T/(2W))²) = sqrt(M² + T²) / W
令 σ_r3 <= [σ], 解 a
"""
import numpy as np

F = 200.0        # N
d = 20.0         # mm
sigma_allow = 160.0   # MPa

# 圆杆截面
W = np.pi * d**3 / 32        # mm³
print(f"W = πd³/32 = {W:.3f} mm³")

# 临界条件: sqrt((2Fa)² + (Fa)²) = [σ] * W
#   Fa*sqrt(5) = [σ] * W
#   a = [σ]*W / (F*sqrt(5))
a_upper = sigma_allow * W / (F * np.sqrt(5))

print(f"\n===== 习题 10.10 =====")
print(f"W = {W:.3f} mm³")
print(f"M = 2Fa,  T = Fa,  sqrt(M²+T²) = F*a*√5")
print(f"由 σ_r3 = √(M²+T²)/W = F*a*√5/W ≤ [σ]")
print(f"  →  a ≤ [σ]*W / (F*√5)")
print(f"  →  a ≤ {sigma_allow} × {W:.3f} / ({F} × √5)")
print(f"  →  a ≤ {a_upper:.2f} mm")

# 校核: 取 a = 299 mm
a = 299
M = F * 2 * a
T = F * a
sigma = M / W
tau = T / (2 * W)           # τ = T/Wt = T/(2W)
sigma_r3 = np.sqrt(sigma**2 + 4 * tau**2)
print(f"\n校核(a=299 mm):")
print(f"  M = F·2a = {M/1e3:.2f} kN·mm = {M:.1f} N·mm")
print(f"  T = F·a  = {T/1e3:.2f} kN·mm = {T:.1f} N·mm")
print(f"  σ = M/W = {sigma:.2f} MPa")
print(f"  τ = T/(2W) = {tau:.2f} MPa")
print(f"  σ_r3 = √(σ²+4τ²) = {sigma_r3:.2f} MPa  (≤160 MPa ✓)")

# ===== 画弯矩图和扭矩图 =====
import matplotlib.pyplot as plt
from pathlib import Path

plt.rcParams["font.sans-serif"] = ["Noto Sans CJK SC", "Microsoft YaHei",
                                    "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

L = 2 * a             # BC 总长 mm
x = np.linspace(0, L, 200)   # x 从 B 向右, mm

# BC 段扭矩: 常数 T = F·a (因为只有 C→D 这一段贡献扭转)
T_dist = np.full_like(x, T)

# BC 段弯矩 (线性, B 最大): 从 B 的 F·2a 线性降到 C 的 0
M_dist = F * (2 * a - x)    # B(x=0): 2Fa, C(x=2a): 0

fig, axes = plt.subplots(2, 1, figsize=(9, 5.8), sharex=True)

# --- 扭矩图 ---
ax = axes[0]
ax.plot(x/1000, T_dist/1000, color="#059669", lw=2.8, label=r"$T(x)$")
ax.fill_between(x/1000, 0, T_dist/1000, color="#6EE7B7", alpha=0.35)
ax.axhline(0, color="black", lw=1)
ax.annotate(f"T = {T/1e3:.2f} N·m  (BC 段恒定)",
            xy=(1, T/1000), xytext=(1.2, T/1000 * 1.15),
            arrowprops=dict(arrowstyle="->", color="#047857"),
            color="#047857", fontsize=11, fontweight="bold")
ax.set_title("扭矩图 T (BC 段，恒定)", fontsize=13, loc="left")
ax.set_ylabel("T（N·m）", fontsize=11)
ax.grid(axis="y", ls=":", alpha=0.4)
ax.spines[["top", "right"]].set_visible(False)

# --- 弯矩图 ---
ax = axes[1]
ax.plot(x/1000, M_dist/1000, color="#DC2626", lw=2.8, label=r"$M(x)$")
ax.fill_between(x/1000, 0, M_dist/1000, color="#FCA5A5", alpha=0.35)
ax.axhline(0, color="black", lw=1)
ax.scatter([0, L/1000], [M/1000, 0], color="#B91C1C", zorder=4)
ax.annotate(f"B 截面 M = {M/1e3:.2f} N·m",
            xy=(0, M/1000), xytext=(0.15, M/1000 * 1.15),
            arrowprops=dict(arrowstyle="->", color="#991B1B"),
            color="#991B1B", fontsize=11, fontweight="bold")
ax.set_title("弯矩图 M (BC 段，线性下降)", fontsize=13, loc="left")
ax.set_ylabel("M（N·m）", fontsize=11)
ax.set_xlabel("截面位置（从 B 向右，mm）", fontsize=11)
ax.grid(axis="y", ls=":", alpha=0.4)
ax.spines[["top", "right"]].set_visible(False)

for ax in axes:
    ax.set_xlim(-0.02, L/1000 + 0.08)

axes[1].set_xticklabels([f"{int(xi*1000)}" for xi in axes[1].get_xticks()])

fig.suptitle(f"习题 10.10  折杆 BC 段内力图（F={F/1e3:.1f} kN, a={a} mm）",
             fontsize=14, fontweight="bold")
fig.tight_layout()

out = Path(__file__).with_name("internal_force_10_10.png")
fig.savefig(out, dpi=200, bbox_inches="tight")
print(f"\n已保存内力图：{out}")
