from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle
import numpy as np


plt.rcParams["font.family"] = "Noto Sans CJK SC"
plt.rcParams["axes.unicode_minus"] = False

fig, ax = plt.subplots(figsize=(10, 8))
ax.set_xlim(-5.0, 4.4)
ax.set_ylim(-3.8, 3.8)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title("迈克尔逊干涉仪光路原理图", fontsize=21, pad=18)

ray_color = "#d62728"


def ray(start, end):
    ax.plot(
        [start[0], end[0]],
        [start[1], end[1]],
        color=ray_color,
        linewidth=2.0,
        zorder=2,
    )


def arrow(start, end):
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle="-|>",
            mutation_scale=16,
            linewidth=1.8,
            color=ray_color,
            zorder=5,
        )
    )


def plate(center, length=1.0, thickness=0.09):
    """绘制与水平方向成 45° 的平行平面玻璃板。"""
    cx, cy = center
    along = np.array([1.0, 1.0]) / np.sqrt(2)
    normal = np.array([-1.0, 1.0]) / np.sqrt(2)
    c = np.array([cx, cy])
    corners = [
        c - along * length / 2 - normal * thickness / 2,
        c + along * length / 2 - normal * thickness / 2,
        c + along * length / 2 + normal * thickness / 2,
        c - along * length / 2 + normal * thickness / 2,
    ]
    ax.add_patch(
        Polygon(
            corners,
            closed=True,
            facecolor="#bde7f5",
            edgecolor="#176b87",
            linewidth=1.6,
            zorder=4,
        )
    )


# 光路：入射光、两个干涉臂以及汇合后的出射光。
ray((-3.25, 0), (0, 0))
ray((0, 0), (0, 2.9))
ray((0, 0), (3.0, 0))
ray((0, 0), (0, -2.85))

arrow((-2.55, 0), (-1.85, 0))
arrow((0, 1.75), (0, 2.25))
arrow((0, 1.15), (0, 0.65))
arrow((2.10, 0), (2.60, 0))
arrow((1.05, 0), (0.55, 0))
arrow((0, -1.15), (0, -1.75))

# He-Ne 激光器。
ax.add_patch(
    Rectangle(
        (-4.65, -0.5),
        1.4,
        1.0,
        facecolor="#f1f3f5",
        edgecolor="#343a40",
        linewidth=1.7,
        zorder=4,
    )
)
ax.add_patch(Circle((-3.25, 0), 0.09, facecolor="#343a40", zorder=5))
ax.text(-3.95, 0, "He-Ne\n激光器", ha="center", va="center", fontsize=14, zorder=5)

# 分束镜 G1 和补偿镜 G2，二者平行。
plate((0, 0))
plate((1.55, 0))
ax.annotate(
    "分束镜 $G_1$",
    xy=(-0.18, 0.18),
    xytext=(-1.35, 0.95),
    fontsize=14,
    ha="center",
    arrowprops={"arrowstyle": "-", "color": "#495057", "lw": 1.1},
)
ax.annotate(
    "补偿镜 $G_2$",
    xy=(1.68, 0.13),
    xytext=(1.55, 1.0),
    fontsize=14,
    ha="center",
    arrowprops={"arrowstyle": "-", "color": "#495057", "lw": 1.1},
)

# 反射镜 M1（镜面朝向分束镜）。
ax.plot([-0.62, 0.62], [2.9, 2.9], color="#adb5bd", linewidth=7, zorder=3)
ax.plot([-0.62, 0.62], [2.87, 2.87], color="#212529", linewidth=2.0, zorder=4)
for x in np.linspace(-0.58, 0.5, 7):
    ax.plot([x, x + 0.12], [3.0, 3.15], color="#6c757d", linewidth=1.1)
ax.text(0, 3.4, "反射镜 $M_1$", ha="center", va="center", fontsize=14)

# 反射镜 M2（镜面朝向分束镜）。
ax.plot([3.0, 3.0], [-0.62, 0.62], color="#adb5bd", linewidth=7, zorder=3)
ax.plot([2.97, 2.97], [-0.62, 0.62], color="#212529", linewidth=2.0, zorder=4)
for y in np.linspace(-0.58, 0.5, 7):
    ax.plot([3.1, 3.25], [y, y + 0.12], color="#6c757d", linewidth=1.1)
ax.text(3.7, 0, "反射镜 $M_2$", ha="center", va="center", rotation=90, fontsize=14)

# 观察屏。
ax.add_patch(
    Rectangle(
        (-0.65, -2.95),
        1.3,
        0.18,
        facecolor="#dee2e6",
        edgecolor="#343a40",
        linewidth=1.5,
        zorder=4,
    )
)
ax.add_patch(Circle((0, -2.76), 0.055, facecolor=ray_color, zorder=5))
ax.text(0, -3.35, "观察屏", ha="center", va="center", fontsize=14)

output_path = Path(__file__).with_name("michelson_optical_path.png")
fig.savefig(output_path, dpi=220, bbox_inches="tight", facecolor="white")
print(f"图像已保存至：{output_path}")
plt.show()
