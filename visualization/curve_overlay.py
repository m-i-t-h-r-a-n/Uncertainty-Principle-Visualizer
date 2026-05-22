# type: ignore
'''
Draws the |ψ|² probability density curve over the dot cloud in ax_main.

draw_curve_overlay(ax, x, psi_norm) → list of artists

The curve is scaled so its peak sits at y=0.35 in data coordinates.
Default alpha values are intentionally subtle so the cloud stays primary.
'''

import numpy as np
import matplotlib.pyplot as plt
from visualization.style import *

DISPLAY_HEIGHT = 0.35  # peak of scaled curve in data coordinates (ax_main ylim [-1,1])


def draw_curve_overlay(ax, x, psi_norm):
    '''
    Plot |ψ(x)|² as a thin line curve scaled to fit in ax_main.

    Parameters
    ----------
    ax       : matplotlib Axes — ax_main
    x        : np.ndarray — spatial grid
    psi_norm : np.ndarray — normalized wavefunction

    Returns
    -------
    artists : list of two artists [line, fill_poly]
    '''

    prob_x = np.abs(psi_norm) ** 2
    peak   = prob_x.max()
    if peak > 0:
        prob_scaled = prob_x / peak * DISPLAY_HEIGHT
    else:
        prob_scaled = prob_x

    line, = ax.plot(
        x, prob_scaled,
        color=COLOR_POSITION,
        linewidth=0.8,
        alpha=0.3,
        zorder=3
    )

    fill = ax.fill_between(
        x, 0, prob_scaled,
        color=COLOR_POSITION,
        alpha=0.03,
        zorder=2
    )

    return [line, fill]


if __name__ == '__main__':
    import os
    import sys

    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    psi_ops_path = os.path.join(project_root, 'psi-operations')
    for p in [project_root, psi_ops_path]:
        if p not in sys.path:
            sys.path.insert(0, p)

    from physics.grid import make_grid
    from physics.wavefunctions import gaussian
    from normalize import normalize
    from visualization.layout import make_layout
    from visualization.cloud import draw_cloud

    x, dx = make_grid(L=10, N=1000)
    psi_norm = normalize(gaussian(x, sigma_x=2.0, a=0), dx)

    fig, ax_main, ax_right = make_layout()
    draw_cloud(ax_main, x, psi_norm)
    draw_curve_overlay(ax_main, x, psi_norm)
    plt.show()
