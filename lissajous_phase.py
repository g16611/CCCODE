from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


# 两信号频率相同，仅相位不同；振幅不同可得到椭圆而非圆。
t = np.linspace(0, 2 * np.pi, 1200)
x = np.sin(t)

cases = [
    (0, r"$\Delta\varphi=0$", r"$y=0.65x$"),
    (np.pi / 2, r"$\Delta\varphi=\pi/2$", "clockwise"),
    (np.pi, r"$\Delta\varphi=\pi$", r"$y=-0.65x$"),
    (3 * np.pi / 2, r"$\Delta\varphi=3\pi/2$", "counterclockwise"),
]

fig, axes = plt.subplots(2, 2, figsize=(10, 8), constrained_layout=True)
fig.suptitle(
    "Lissajous Figures: Equal Frequencies, Different Phase Differences",
    fontsize=16,
)

for ax, (phase, title, subtitle) in zip(axes.flat, cases):
    y = 0.65 * np.sin(t + phase)

    ax.plot(x, y, color="#2563eb", linewidth=2.2)
    ax.axhline(0, color="#64748b", linewidth=0.8, alpha=0.6)
    ax.axvline(0, color="#64748b", linewidth=0.8, alpha=0.6)
    ax.set_title(f"{title}\n{subtitle}", fontsize=13)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-0.9, 0.9)
    ax.set_aspect("equal")
    ax.grid(True, linestyle="--", alpha=0.25)

    # 对椭圆标注随时间增大的运动方向。
    if phase in (np.pi / 2, 3 * np.pi / 2):
        start, end = 0.05, 0.18
        ax.annotate(
            "",
            xy=(np.sin(end), 0.65 * np.sin(end + phase)),
            xytext=(np.sin(start), 0.65 * np.sin(start + phase)),
            arrowprops={"arrowstyle": "-|>", "color": "#dc2626", "lw": 2},
        )

output_path = Path(__file__).with_name("lissajous_phase.png")
fig.savefig(output_path, dpi=200, bbox_inches="tight")
print(f"图像已保存至：{output_path}")
plt.show()
