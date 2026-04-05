# type: ignore
'''
PURPOSE
---
Draws the sigma_x vs sigma_p hyperbola plot in the data panel.

The hyperbola sigma_x * sigma_p = hbar/2 represents the universal
lower bound of the uncertainty principle. No quantum state can sit
below this curve. The Gaussian saturates it exactly.

A moving dot shows the current state's (sigma_x, sigma_p) position.
For a Gaussian the dot sits exactly on the hyperbola. For other
wavefunctions it sits above it.

INPUT
---
ax : matplotlib Axes — the hyperbola panel (top left)
sigma_x : float — current position uncertainty
sigma_p : float — current momentum uncertainty

OUTPUT
---
artists : list of matplotlib Artist objects
    returned so update.py can remove and redraw on slider change
'''

import numpy as np
import matplotlib.pyplot as plt
from style import *

# Hyperbola is fixed — draw it once at setup
def draw_hyperbola_reference(ax):
    """
    Draw the fixed hyperbola reference curve and axis labels.

    This is called once at setup, not on every update, since the
    hyperbola itself never changes.

    Parameters
    ----------
    ax : matplotlib Axes
        The hyperbola panel to draw into.
    """

    # Hyperbola curve: sigma_p = (hbar/2) / sigma_x 
    sigma_x_vals = np.linspace(0.1, 5.0, 500)
    sigma_p_vals = (HBAR / 2) / sigma_x_vals

    ax.plot(
        sigma_x_vals,
        sigma_p_vals,
        color=COLOR_NEUTRAL,
        linewidth=1.2,
        alpha=0.8,
        zorder=2
    )

    # Shade forbidden region below hyperbola 
    ax.fill_between(
        sigma_x_vals,
        0,
        sigma_p_vals,
        color=COLOR_NEUTRAL,
        alpha=0.1,
        zorder=1
    )

    # Axis labels 
    ax.set_xlabel(
        r'$\sigma_x$',
        color=COLOR_TEXT_DIM,
        fontsize=FONT_LABEL,
        fontfamily=FONT_FAMILY
    )
    ax.set_ylabel(
        r'$\sigma_p$',
        color=COLOR_TEXT_DIM,
        fontsize=FONT_LABEL,
        fontfamily=FONT_FAMILY,
        rotation=0,
        labelpad=15
    )

    # Axis limits
    ax.set_xlim(0, 5.0)
    ax.set_ylim(0, 5.0)

    # Tick styling
    ax.tick_params(colors=COLOR_TEXT_DIM, labelsize=FONT_TICK)
    for spine in ax.spines.values():
        spine.set_edgecolor(COLOR_AXIS)

    # hbar/2 annotation
    ax.text(
        4.5, 0.2,
        r'$\sigma_x \sigma_p = \frac{\hbar}{2}$',
        color=COLOR_NEUTRAL,
        fontsize=FONT_TICK,
        fontfamily=FONT_FAMILY,
        ha='right',
        va='bottom',
        zorder=3
    )


def draw_hyperbola_dot(ax, sigma_x, sigma_p):
    """
    Draw the moving dot showing current (sigma_x, sigma_p) state.

    Called on every slider update. Returns artists for removal.

    Parameters
    ----------
    ax : matplotlib Axes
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

    # Glow layer
    glow = ax.scatter(
        sigma_x, sigma_p,
        s=120,
        color=COLOR_POSITION,
        alpha=0.15,
        linewidths=0,
        zorder=4
    )
    artists.append(glow)

    # Sharp dot 
    dot = ax.scatter(
        sigma_x, sigma_p,
        s=40,
        color=COLOR_POSITION,
        alpha=0.95,
        linewidths=0,
        zorder=5
    )
    artists.append(dot)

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

    # Set up physics
    x, dx = make_grid(L=10, N=1000)
    psi = gaussian(x, sigma_x=2.0, a=0)
    psi_norm = normalize(psi, dx)
    phi, p, dp = psi_to_phi(psi_norm, dx)
    sx = compute_sigma_x(x, psi_norm, dx)
    sp = compute_sigma_p(p, phi, dp)

    # Set up layout
    fig, ax_main, ax_hyperbola, ax_curves, ax_controls = make_layout()

    # Draw hyperbola reference (fixed)
    draw_hyperbola_reference(ax_hyperbola)

    # Draw moving dot
    artists = draw_hyperbola_dot(ax_hyperbola, sx, sp)

    print(f'sigma_x = {sx:.4f}')
    print(f'sigma_p = {sp:.4f}')
    print(f'product = {sx * sp:.4f}')
    print(f'hbar/2  = {HBAR/2:.4f}')

    plt.show()