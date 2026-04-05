# type: ignore
'''
PURPOSE
---
Draws live text readouts of sigma_x, sigma_p, their product,
and hbar/2 in the hyperbola panel.

Called on every slider update. Returns text artists for removal.

INPUT
---
ax      : matplotlib Axes — the hyperbola panel (top left)
sigma_x : float — current position uncertainty
sigma_p : float — current momentum uncertainty

OUTPUT
---
artists : list of matplotlib Artist objects
'''

import numpy as np
from style import *


def draw_readout(ax, sigma_x, sigma_p):
    """
    Draw live sigma readout text in the hyperbola panel.

    Parameters
    ----------
    ax      : matplotlib Axes
        The hyperbola panel to draw into.
    sigma_x : float
        Current position uncertainty.
    sigma_p : float
        Current momentum uncertainty.

    Returns
    -------
    artists : list
        List of matplotlib Artist objects for removal on update.
    """

    artists = []

    product = sigma_x * sigma_p
    bound = HBAR / 2

    # Text content
    lines = [
        (r'$\sigma_x$',              f'= {sigma_x:.4f}',  COLOR_POSITION),
        (r'$\sigma_p$',              f'= {sigma_p:.4f}',  COLOR_MOMENTUM),
        (r'$\sigma_x \sigma_p$',     f'= {product:.4f}',  COLOR_NEUTRAL if abs(product - bound) < 0.01 else COLOR_TEXT),
        (r'$\hbar/2$',               f'= {bound:.4f}',    COLOR_TEXT_DIM),
    ]

    # Draw each line 
    y_start = 0.92
    y_step  = 0.20

    for i, (label, value, color) in enumerate(lines):
        y = y_start - i * y_step

        # Label on left
        t_label = ax.text(
            0.65, y,
            label,
            transform = ax.transAxes,
            color = color,
            fontsize = FONT_READOUT,
            fontfamily = FONT_FAMILY,
            ha='left',
            va='top',
            zorder=5
        )
        artists.append(t_label)

        # Value on right
        t_value = ax.text(
            0.95, y,
            value,
            transform = ax.transAxes,
            color = color,
            fontsize = FONT_READOUT,
            fontfamily = FONT_FAMILY,
            ha='right',
            va='top',
            zorder=5
        )
        artists.append(t_value)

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
    from expectation_vals import sigma_x as compute_sigma_x
    from expectation_vals import sigma_p as compute_sigma_p
    from layout import make_layout
    from hyperbola import draw_hyperbola_reference, draw_hyperbola_dot

    # Set up physics
    x, dx = make_grid(L=10, N=1000)
    psi = gaussian(x, sigma_x=2.0, a=0)
    psi_norm = normalize(psi, dx)
    phi, p, dp = psi_to_phi(psi_norm, dx)
    sx = compute_sigma_x(x, psi_norm, dx)
    sp = compute_sigma_p(p, phi, dp)

    # Set up layout
    import matplotlib.pyplot as plt
    fig, ax_main, ax_hyperbola, ax_curves, ax_controls = make_layout()

    # Draw hyperbola reference
    draw_hyperbola_reference(ax_hyperbola)
    draw_hyperbola_dot(ax_hyperbola, sx, sp)

    # Draw readout
    artists = draw_readout(ax_hyperbola, sx, sp)

    plt.show()