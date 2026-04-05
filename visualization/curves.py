# type: ignore
'''
PURPOSE
---
Draws the psi(x) and phi(p) probability density curves in the curves panel.

Two small side-by-side plots showing |psi(x)|^2 and |phi(p)|^2 as clean
line curves. These give the user the mathematical view of what the main
visualization panel shows physically.

Curves are normalized to peak=1 for visual clarity — shapes matter,
not absolute values.

INPUT
---
ax       : matplotlib Axes — the curves panel (middle left)
x        : np.ndarray — spatial grid from make_grid()
psi_norm : np.ndarray — normalized position-space wavefunction
phi      : np.ndarray — momentum-space wavefunction from psi_to_phi()
p        : np.ndarray — momentum axis from psi_to_phi()

OUTPUT
---
artists : list of matplotlib Artist objects
          returned so update.py can remove and redraw on slider change
'''

import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter1d
from style import *


def draw_curves(ax, x, psi_norm, phi, p):
    """
    Draw psi(x) and phi(p) probability density curves.

    Creates two inset axes inside the curves panel — left for |psi(x)|^2,
    right for |phi(p)|^2. Both normalized to peak=1.

    Parameters
    ----------
    ax : matplotlib Axes
        The curves panel to draw into.
    x : np.ndarray
        Spatial grid from make_grid().
    psi_norm : np.ndarray
        Normalized position-space wavefunction.
    phi : np.ndarray
        Momentum-space wavefunction from psi_to_phi().
    p : np.ndarray
        Momentum axis from psi_to_phi().

    Returns
    -------
    artists : list
        List of matplotlib Artist objects for removal on update.
    """

    artists = []

    # ── Compute probability densities normalized to peak = 1 
    prob_x = np.abs(psi_norm)**2
    prob_x = prob_x / prob_x.max()

    prob_p = np.abs(phi)**2
    prob_p = prob_p / prob_p.max()
    prob_p = gaussian_filter1d(prob_p, sigma=5)
    prob_p = prob_p / prob_p.max()

    # Create inset axes 
    ax_psi = ax.inset_axes([0.05, 0.15, 0.40, 0.75])
    ax_phi = ax.inset_axes([0.55, 0.15, 0.40, 0.75])

    for inset in [ax_psi, ax_phi]:
        inset.set_facecolor(COLOR_BACKGROUND)
        for spine in inset.spines.values():
            spine.set_visible(False)
        inset.set_xticks([])
        inset.set_yticks([])

    # Draw psi(x) curve 
    line_psi, = ax_psi.plot(
        x, prob_x,
        color=COLOR_POSITION,
        linewidth=1.2,
        alpha=0.9,
        zorder=2
    )
    artists.append(line_psi)

    # Fill under curve
    fill_psi = ax_psi.fill_between(
        x, prob_x,
        color=COLOR_POSITION,
        alpha=0.15,
        zorder=1
    )
    artists.append(fill_psi)

    # x axis line
    xline_psi = ax_psi.axhline(
        y=0,
        color=COLOR_TEXT_DIM,
        linewidth=0.8,
        alpha=0.6
    )
    artists.append(xline_psi)

    # y axis line
    yline_psi, = ax_psi.plot(
        [0, 0], [0, 1.15],
        color=COLOR_TEXT_DIM,
        linewidth=0.8,
        alpha=0.6
    )
    artists.append(yline_psi)

    # Label
    label_psi = ax_psi.text(
        0.5, 1.05,
        r'$|\psi(x)|^2$',
        transform=ax_psi.transAxes,
        color=COLOR_POSITION,
        fontsize=FONT_TICK,
        fontfamily='CMU Serif',
        ha='center',
        va='bottom'
    )
    artists.append(label_psi)

    # x axis label
    xlabel_psi = ax_psi.text(
        1.02, -0.08,
        r'$x$',
        transform=ax_psi.transAxes,
        color=COLOR_TEXT_DIM,
        fontsize=FONT_TICK,
        fontfamily='CMU Serif',
        ha='left',
        va='top'
    )
    artists.append(xlabel_psi)

    # Draw phi(p) curve 
    line_phi, = ax_phi.plot(
        p, prob_p,
        color=COLOR_MOMENTUM,
        linewidth=1.2,
        alpha=0.9,
        zorder=2
    )
    artists.append(line_phi)

    # Fill under curve
    fill_phi = ax_phi.fill_between(
        p, prob_p,
        color=COLOR_MOMENTUM,
        alpha=0.15,
        zorder=1
    )
    artists.append(fill_phi)

    # x axis line
    xline_phi = ax_phi.axhline(
        y=0,
        color=COLOR_TEXT_DIM,
        linewidth=0.8,
        alpha=0.6
    )
    artists.append(xline_phi)

    # y axis line
    yline_phi, = ax_phi.plot(
        [0, 0], [0, 1.15],
        color=COLOR_TEXT_DIM,
        linewidth=0.8,
        alpha=0.6
    )
    artists.append(yline_phi)

    # Label
    label_phi = ax_phi.text(
        0.5, 1.05,
        r'$|\phi(p)|^2$',
        transform=ax_phi.transAxes,
        color=COLOR_MOMENTUM,
        fontsize=FONT_TICK,
        fontfamily='CMU Serif',
        ha='center',
        va='bottom'
    )
    artists.append(label_phi)

    # p axis label
    xlabel_phi = ax_phi.text(
        1.02, -0.08,
        r'$p$',
        transform=ax_phi.transAxes,
        color=COLOR_TEXT_DIM,
        fontsize=FONT_TICK,
        fontfamily='CMU Serif',
        ha='left',
        va='top'
    )
    artists.append(xlabel_phi)

    # Set axis limits 
    ax_psi.set_xlim(x[0], x[-1])
    ax_psi.set_ylim(-0.05, 1.15)

    # Trim p axis to meaningful range — ignore near-zero tails
    p_range = p[prob_p > 0.01]
    if len(p_range) > 0:
        ax_phi.set_xlim(p_range[0], p_range[-1])
    else:
        ax_phi.set_xlim(p[0], p[-1])
    ax_phi.set_ylim(-0.05, 1.15)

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
    from momentum import psi_to_phi
    from layout import make_layout

    # Set up physics
    x, dx = make_grid(L=10, N=1000)
    psi = gaussian(x, sigma_x=2.0, a=0)
    psi_norm = normalize(psi, dx)
    phi, p, dp = psi_to_phi(psi_norm, dx)

    # Set up layout
    fig, ax_main, ax_hyperbola, ax_curves, ax_controls = make_layout()

    # Draw curves
    artists = draw_curves(ax_curves, x, psi_norm, phi, p)

    plt.show()