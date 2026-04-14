import matplotlib.pyplot as plt
import numpy as np


def plot_beam(x, y):

    # Auto-scale deformation so bending is always visible
    scale = 150 * max(x)

    y_scaled = y * scale

    fig, ax = plt.subplots(figsize=(14, 4))

    # Fixed support wall
    ax.axvline(0, linewidth=10)

    # Original beam reference
    ax.plot(
        x,
        np.zeros_like(x),
        linestyle="dashed",
        linewidth=2,
        label="Original Beam"
    )

    # Deformed beam shape
    ax.plot(
        x,
        y_scaled,
        linewidth=6,
        label="Deformed Beam"
    )

    # End markers
    ax.scatter(0, 0, s=150)
    ax.scatter(x[-1], y_scaled[-1], s=150)

    ax.set_title("Cantilever Beam Shape (Live Deformation)")

    ax.set_xlabel("Length (m)")
    ax.set_ylabel("Scaled Deflection")

    ax.legend()
    ax.grid(True)

    return fig


def plot_curve(x, y, title):

    fig, ax = plt.subplots(figsize=(10, 4))

    ax.plot(x, y, linewidth=3)

    ax.set_title(title)

    ax.set_xlabel("Length (m)")
    ax.set_ylabel("Value")

    ax.grid(True)

    return fig