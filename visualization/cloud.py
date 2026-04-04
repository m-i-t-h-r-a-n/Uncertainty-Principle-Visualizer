# type: ignore
'''
PURPOSE
---
Draws the position probability cloud in the main visualization panel.

The cloud represents |psi(x)|^2 — the probability density of finding
the particle at position x. Dots are sampled randomly according to this
density so high-probability regions appear brighter and more populated.

A glow effect is achieved by layering three scatter plots with increasing
size and decreasing alpha on top of each other.

INPUT
---
ax       : matplotlib Axes — the main visualization panel
x        : np.ndarray — spatial grid from make_grid()
psi_norm : np.ndarray — normalized wavefunction

OUTPUT
---
artists : list of matplotlib Artist objects
          returned so update.py can remove and redraw on slider change
'''

import numpy as np
import matplotlib.pyplot as plt
from style import *


def draw_cloud(ax, x, psi_norm):
    """
    Draw the position probability cloud on ax.

    Samples dot positions randomly from |psi_norm|^2 and renders
    three layered scatter plots to create a glow effect.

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

    # All dots sit on y=0 — this is a 1D visualization
    dot_y = np.zeros(CLOUD_N_POINTS)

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
    # Each layer: larger size, lower alpha — creates soft glow effect
    # Layer definitions: (size, alpha)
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
            c=COLOR_POSITION,
            alpha=alpha,
            linewidths=0,       # no edge lines on dots
            zorder=2
        )
        artists.append(scatter)

    # ── Set axis limits ───────────────────────────────────────────────────────
    ax.set_xlim(x[0], x[-1])
    ax.set_ylim(-1, 1)          # cloud sits at y=0, space above and below

    return artists


if __name__ == "__main__":

    import sys
    sys.path.append('..')
    from physics.grid import make_grid
    from physics.wavefunctions import gaussian
    try:
        from physics.psi_operations.normalize import normalize
    except Exception as e:
        # Fallback: implement a minimal normalize if module path isn't available
        import numpy as _np
        def normalize(psi, dx):
            # simple L2 normalization with spacing dx included if needed
            return psi / (_np.sqrt((_np.abs(psi)**2).sum()) * dx)
    from layout import make_layout

    # Set up physics
    x, dx = make_grid(L=10, N=1000)
    psi = gaussian(x, sigma_x=2.0, a=0)
    psi_norm = normalize(psi, dx)

    # Set up layout
    fig, ax_main, ax_hyperbola, ax_curves, ax_controls = make_layout()

    # Draw cloud
    artists = draw_cloud(ax_main, x, psi_norm)

    plt.show()