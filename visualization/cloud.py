# type: ignore
'''
PURPOSE
---
Draws the position probability cloud in the main visualization panel.

The cloud represents |psi(x)|^2 — the probability density of finding
the particle at position x. Dots are sampled randomly according to this
density so high-probability regions appear brighter and more populated.

Dot color encodes local probability density — cyan at high probability
(well-localized regions), shifting through green to yellow at low
probability (uncertain regions). This encodes position uncertainty
directly in the color of the cloud.

A glow effect is achieved by layering three scatter plots with increasing
size and decreasing alpha on top of each other.

INPUT
---
ax : matplotlib Axes — the main visualization panel
x : np.ndarray — spatial grid from make_grid()
psi_norm : np.ndarray — normalized wavefunction

OUTPUT
---
artists : list of matplotlib Artist objects
          returned so update.py can remove and redraw on slider change
'''

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from visualization.style import *


def draw_cloud(ax, x, psi_norm):
    """
    Draw the position probability cloud on ax.

    Samples dot positions randomly from |psi_norm|^2 and renders
    three layered scatter plots to create a glow effect. Dot color
    encodes local probability density — cyan (high) to yellow (low).

    Parameters
    ----------
    ax : matplotlib Axes
        The main visualization panel to draw into.
    x : np.ndarray
        Spatial grid from make_grid().
    psi_norm : np.ndarray
        Normalized position-space wavefunction.

    Returns
    -------
    artists : list
        List of matplotlib Artist objects for removal on update.
    """

    artists = []

    # ── Compute probability density and normalize to sum to 1 ────────────────
    prob = np.abs(psi_norm)**2
    prob = prob / prob.sum()

    # ── Sample dot x-positions from the probability distribution ─────────────
    indices = np.random.choice(len(x), size=CLOUD_N_POINTS, p=prob)
    dot_x = x[indices]
    dot_y = np.zeros(CLOUD_N_POINTS)

    # ── Compute per-dot color from local probability density ──────────────────
    # Each dot's color maps from its probability value
    # High prob → cyan (#9EDBE2), Low prob → yellow (#FFE066)
    # via green (#00FF88) as midpoint
    dot_prob = prob[indices]
    dot_prob_norm = (dot_prob - dot_prob.min()) / (dot_prob.max() - dot_prob.min() + 1e-10)

    # Build colormap: yellow → green → cyan
    cmap = mcolors.LinearSegmentedColormap.from_list(
        'uncertainty',
        [
            '#FFE066',   # yellow — low probability, high uncertainty
            '#00FF88',   # green — midpoint
            COLOR_POSITION,  # cyan — high probability, well localized
        ]
    )
    dot_colors = cmap(dot_prob_norm)

    # ── Draw reference line ───────────────────────────────────────────────────
    line = ax.axhline(
        y=0,
        color=COLOR_TEXT_DIM,
        linewidth=0.5,
        alpha=0.3,
        zorder=0
    )
    artists.append(line)

    # ── Draw glow layers (outermost to innermost) ─────────────────────────────
    layers = [
        (CLOUD_DOT_SIZE_MAX * 3.0, 0.03),   # outermost — large, almost invisible
        (CLOUD_DOT_SIZE_MAX * 1.5, 0.08),   # middle — medium glow
        (CLOUD_DOT_SIZE_MAX * 0.8, 0.20),   # innermost — sharp and bright
    ]

    for size, alpha in layers:
        scatter = ax.scatter(
            dot_x,
            dot_y,
            s=size,
            c=dot_colors,
            alpha=alpha,
            linewidths=0,
            zorder=2
        )
        artists.append(scatter)

    # ── Set axis limits ───────────────────────────────────────────────────────
    ax.set_xlim(x[0], x[-1])
    ax.set_ylim(-1, 1)

    return artists


if __name__ == "__main__":
    import os
    import sys

    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    psi_ops_path = os.path.join(project_root, 'psi-operations')

    if project_root not in sys.path:
        sys.path.append(project_root)
    if psi_ops_path not in sys.path:
        sys.path.append(psi_ops_path)

    from physics.grid import make_grid
    from physics.wavefunctions import gaussian
    from normalize import normalize
    from visualization.layout import make_layout

    # Set up physics
    x, dx = make_grid(L=10, N=1000)
    psi = gaussian(x, sigma_x=2.0, a=0)
    psi_norm = normalize(psi, dx)

    # Set up layout
    fig, ax_main, ax_hyperbola, ax_curves, ax_controls = make_layout()

    # Draw cloud
    artists = draw_cloud(ax_main, x, psi_norm)

    plt.show()