"""习题 10.7  正方形截面杆中段切口处的应力
正方形截面 a x a，中段一侧切去宽 a/2（沿杆轴）、深 a/2 的切口，
切口处横截面变为 a（宽） x a/2（高）的矩形，轴力 F 相对该截面形心
偏心 e = a/4，形成压弯组合。
"""
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["Noto Sans CJK SC", "Microsoft YaHei",
                                    "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

# ===== 以具体数值验证（取 a=20 mm, F=10 kN）=====
a = 20.0        # mm
F = 10e3        # N

# 切口处截面：宽 a，高 a/2
A = a * (a / 2)                 # mm²
e = a / 4                       # 偏心距 mm（原轴力相对切口截面形心）
M = F * e                       # N·mm
W = a * (a / 2)**2 / 6          # 抗弯截面系数 mm³

sigma_N = -F / A                # 均匀压应力 MPa
sigma_M = M / W                 # 弯曲应力幅 MPa
sigma_c = sigma_N - sigma_M     # 最大压应力（切口对侧边缘）
sigma_t = sigma_N + sigma_M     # 最大拉应力（切口同侧边缘）

print("===== 习题 10.7（取 a=20 mm, F=10 kN 验证）=====")
print(f"切口处截面 A = a*(a/2) = {A:.0f} mm²")
print(f"偏心距 e = a/4 = {e:.1f} mm,  弯矩 M = F*e = {M/1e3:.2f} N·m")
print(f"W = a*(a/2)^2/6 = {W:.2f} mm³")
print(f"轴向压应力 σ_N = -F/A = {sigma_N:.3f} MPa")
print(f"弯曲应力幅  M/W = {sigma_M:.3f} MPa")
print(f"最大压应力 σ_c,max = σ_N - M/W = {sigma_c:.3f} MPa")
print(f"最大拉应力 σ_t,max = σ_N + M/W = {sigma_t:.3f} MPa")
print()
print("用 F/a² 表达（a=20, F=10 → F/a² = %.4f MPa）：" % (F / a**2))
print(f"  σ_c,max / (F/a²) = {sigma_c / (F/a**2):.2f}  →  -8F/a² ✓")
print(f"  σ_t,max / (F/a²) = {sigma_t / (F/a**2):.2f}  →  +4F/a² ✓")

# ===== 画切口处截面应力分布 =====
# 以切口截面形心为原点，y 轴指向未切除一侧（+y = 远离切口 = 受压侧）
y = np.linspace(-a/4, a/4, 200)      # 截面高度方向从 -a/4 到 +a/4
sigma = sigma_N + (sigma_M / (a/4)) * y    # 线性分布，+y 侧压更大

fig, axes = plt.subplots(1, 2, figsize=(12, 5.5),
                         gridspec_kw={"width_ratios": [1, 1.3]})

# --- 左：切口处截面几何示意 ---
ax = axes[0]
# 原正方形（虚线）
ax.add_patch(plt.Rectangle((0, 0), a, a, fill=False, ec="#94A3B8",
                           ls="--", lw=1.5))
# 切口处实际截面（a 宽 x a/2 高，位于下半部分）
ax.add_patch(plt.Rectangle((0, 0), a, a/2, facecolor="#DBEAFE",
                           edgecolor="#2563EB", lw=2))
# 被切去部分
ax.add_patch(plt.Rectangle((0, a/2), a, a/2, facecolor="#FEE2E2",
                           edgecolor="#DC2626", lw=1.5, ls="--"))
# 原截面形心（轴力作用点）
ax.plot(a/2, a/2, "k*", ms=12)
ax.annotate("原形心\n(轴力 F 作用线)", xy=(a/2, a/2), xytext=(a/2+2, a/2+2),
            fontsize=9, arrowprops=dict(arrowstyle="->", color="black"))
# 切口截面形心
ax.plot(a/2, a/4, "ro", ms=8)
ax.annotate("切口截面形心", xy=(a/2, a/4), xytext=(a/2+2, a/4-3),
            fontsize=9, color="#B91C1C",
            arrowprops=dict(arrowstyle="->", color="#B91C1C"))
# 偏心距标注
ax.annotate("", xy=(a/2, a/2), xytext=(a/2, a/4),
            arrowprops=dict(arrowstyle="<->", color="#059669", lw=2))
ax.text(a/2+1, 3*a/8, "e=a/4", color="#059669", fontsize=10, fontweight="bold")
ax.text(a/2, a+2, "切口（切去）", ha="center", color="#DC2626", fontsize=10)
ax.text(a/2, a/4, "剩余截面 a x a/2", ha="center", va="center",
        color="#1D4ED8", fontsize=10)
ax.set_xlim(-2, a+12)
ax.set_ylim(-3, a+8)
ax.set_aspect("equal")
ax.set_title("切口处截面几何", fontsize=13, fontweight="bold")
ax.axis("off")

# --- 右：应力分布 ---
ax = axes[1]
ax.plot(sigma, y, color="#2563EB", linewidth=2.5)
ax.fill_betweenx(y, 0, sigma, where=sigma <= 0, color="#93C5FD", alpha=0.5,
                 label="压应力区")
ax.fill_betweenx(y, 0, sigma, where=sigma > 0, color="#FCA5A5", alpha=0.5,
                 label="拉应力区")
ax.axvline(0, color="black", linewidth=1)
ax.axhline(0, color="#64748B", ls="--", lw=1, alpha=0.6, label="截面形心")
ax.axhline(a/4, color="#059669", ls=":", lw=1)
ax.axhline(-a/4, color="#059669", ls=":", lw=1)

ax.scatter([sigma_c], [a/4], color="#1D4ED8", s=70, zorder=4)
ax.scatter([sigma_t], [-a/4], color="#B91C1C", s=70, zorder=4)
ax.annotate(f"σ_c,max = {sigma_c:.2f} MPa\n= -8F/a²",
            xy=(sigma_c, a/4), xytext=(sigma_c*0.55, a/4+1.5),
            fontsize=10, color="#1D4ED8",
            arrowprops=dict(arrowstyle="->", color="#1D4ED8"))
ax.annotate(f"σ_t,max = {sigma_t:.2f} MPa\n= +4F/a²",
            xy=(sigma_t, -a/4), xytext=(sigma_t*1.6, -a/4-2.5),
            fontsize=10, color="#B91C1C",
            arrowprops=dict(arrowstyle="->", color="#B91C1C"))

ax.set_xlabel("正应力 σ（MPa）", fontsize=12)
ax.set_ylabel("截面高度 y（mm）", fontsize=12)
ax.set_title(f"切口处应力分布（a={a:.0f} mm, F={F/1e3:.0f} kN）",
             fontsize=13, fontweight="bold")
ax.legend(loc="lower right", fontsize=9)
ax.grid(linestyle=":", alpha=0.4)
ax.spines[["top", "right"]].set_visible(False)

fig.tight_layout()
out = Path(__file__).with_name("stress_10_7.png")
fig.savefig(out, dpi=200, bbox_inches="tight")
print(f"\n已保存：{out}")
