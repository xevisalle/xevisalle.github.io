#!/usr/bin/env python3
"""Plot the 2D lattice example used in the PQC math notes.

Run with:
    python3 scripts/plot_lattice_examples.py -o images/pqc-svp-example-centered.png

Without -o, the figure is saved as ``pqc-svp-example-centered.png`` in the current directory.
"""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D


def lattice_points(b1: np.ndarray, b2: np.ndarray, radius: int) -> np.ndarray:
    """Return points a*b1 + b*b2 for integer coefficients in the given range."""
    coefficients = np.arange(-radius, radius + 1)
    return np.array(
        [a * b1 + b * b2 for a in coefficients for b in coefficients]
    )


def draw_vector(ax, vector: np.ndarray, color: str) -> None:
    ax.annotate(
        "",
        xy=vector,
        xytext=(0, 0),
        arrowprops={"arrowstyle": "->", "color": color, "lw": 2.2},
    )


def format_axes(ax, points: np.ndarray) -> None:
    ax.scatter(points[:, 0], points[:, 1], s=23, color="#475569", zorder=2)
    ax.axhline(0, color="#94a3b8", lw=0.8, zorder=1)
    ax.axvline(0, color="#94a3b8", lw=0.8, zorder=1)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(True, color="#e2e8f0", lw=0.6)


def make_figure(output: Path) -> None:
    fig, skew_ax = plt.subplots(figsize=(5.5, 4.5), constrained_layout=True)

    # b1 - b2 = (2, -2) is shorter than either basis vector.
    b1 = np.array([4, 1])
    b2 = np.array([2, 3])
    # Inverting the basis gives a=(3x-2y)/10 and b=(4y-x)/10.
    # For |x| <= 14 and |y| <= 12, both integer coefficients are at most 6 in magnitude.
    skew_points = lattice_points(b1, b2, radius=6)
    format_axes(skew_ax, skew_points)
    draw_vector(skew_ax, b1, "#ea580c")
    draw_vector(skew_ax, b2, "#2563eb")
    shortest = b1 - b2
    draw_vector(skew_ax, shortest, "#059669")
    skew_ax.legend(
        handles=[
            Line2D([0], [0], color="#ea580c", lw=2, label=r"$b_1=(4,1)$"),
            Line2D([0], [0], color="#2563eb", lw=2, label=r"$b_2=(2,3)$"),
            Line2D([0], [0], color="#059669", lw=2, label=r"$b_1-b_2=(2,-2)$"),
        ],
        loc="lower center",
        bbox_to_anchor=(0.5, 1.01),
        ncol=3,
        columnspacing=1.2,
        handlelength=1.4,
        frameon=False,
        fontsize=9,
    )
    skew_ax.set_xlim(-14.5, 14.5)
    skew_ax.set_ylim(-12.5, 12.5)

    fig.savefig(output, dpi=160, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("pqc-svp-example-centered.png"),
        help="output image path (default: ./pqc-svp-example-centered.png)",
    )
    args = parser.parse_args()
    make_figure(args.output)
    print(f"Saved figure to {args.output}")


if __name__ == "__main__":
    main()
