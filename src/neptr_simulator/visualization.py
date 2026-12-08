import math

import matplotlib.pyplot as plt
from matplotlib.patches import Circle


def draw_simulation(trajectory, wheel_base=0.30):
    
    xs = [state[0] for state in trajectory]
    ys = [state[1] for state in trajectory]

    x, y, theta = trajectory[-1]

    fig, ax = plt.subplots(figsize=(9, 7))

    ax.plot(
        xs,
        ys,
        label="Robot trajectory",
        linewidth=2,
    )

    ax.scatter(
        xs[0],
        ys[0],
        color="green",
        label="Start",
        zorder=3,
    )

    body = Circle(
        (x, y),
        radius=0.12,
        fill=False,
        linewidth=2,
    )
    ax.add_patch(body)

    half_base = wheel_base / 2

    axle_x = -half_base * math.sin(theta)
    axle_y = half_base * math.cos(theta)

    ax.plot(
        [x - axle_x, x + axle_x],
        [y - axle_y, y + axle_y],
        linewidth=6,
        solid_capstyle="round",
        label="Wheels",
    )

    ax.arrow(
        x,
        y,
        0.3 * math.cos(theta),
        0.3 * math.sin(theta),
        head_width=0.08,
        length_includes_head=True,
    )

    ax.set_title("NEPTR")
    ax.set_xlabel("X position (m)")
    ax.set_ylabel("Y position (m)")

    ax.grid(True)
    ax.legend()
    ax.set_aspect("equal", adjustable="datalim")
    ax.margins(0.15)

    plt.show()

