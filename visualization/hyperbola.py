# type: ignore
'''
Draws the σ_x vs σ_p hyperbola reference plot inside ax_right.

draw_hyperbola_reference(ax_right) → (artists, ax_inset)
draw_hyperbola_dot(ax_inset, sigma_x, sigma_p) → artists

The inset axes is created once and reused for the moving dot on every update.
'''

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.axes_grid1.inset_locator import inset_axes
from visualization.style import *


def draw_hyperbola_reference(ax):
    '''
    Create the inset axes and draw the fixed σ_x·σ_p = ℏ/2 reference curve.

    Parameters
    ----------
    ax : matplotlib Axes — ax_right

    Returns
    -------
    artists    : list of static artists
    ax_inset   : the inset Axes — pass to draw_hyperbola_dot() on each update
    '''

    # Section label above inset
    section_label = ax.text(
        0.06, 0.535,
        'σₓ vs σₚ',
        transform=ax.transAxes,
        fontsize=FONT_SIZE_SECTION,
        color=COLOR_TEXT_GHOST,
        fontfamily=FONT_FAMILY,
        va='bottom'
    )

    # Inset axes
    ax_inset = ax.inset_axes([0.05, 0.26, 0.90, 0.24])
    ax_inset.set_facecolor(COLOR_BACKGROUND)

    for side in ['top', 'right']:
        ax_inset.spines[side].set_visible(False)
    for side in ['bottom', 'left']:
        ax_inset.spines[side].set_color(COLOR_AXIS)
        ax_inset.spines[side].set_linewidth(0.8)

    ax_inset.set_xticks([])
    ax_inset.set_yticks([])
    ax_inset.set_xlim(0, 5)
    ax_inset.set_ylim(0, 5)

    # Hyperbola curve
    sx_vals = np.linspace(0.1, 5.0, 500)
    sp_vals = (HBAR / 2) / sx_vals

    curve, = ax_inset.plot(
        sx_vals, sp_vals,
        color=COLOR_NEUTRAL,
        linewidth=1.0,
        alpha=0.6
    )

    fill = ax_inset.fill_between(
        sx_vals, 0, sp_vals,
        color=COLOR_NEUTRAL,
        alpha=0.03
    )

    # Axis labels
    ax_inset.text(
        4.9, 0.12,
        'σₓ →',
        fontsize=6.5,
        color=COLOR_TEXT_GHOST,
        fontfamily=FONT_FAMILY,
        ha='right',
        va='bottom'
    )
    ax_inset.text(
        0.08, 4.7,
        'σₚ',
        fontsize=6.5,
        color=COLOR_TEXT_GHOST,
        fontfamily=FONT_FAMILY,
        ha='left',
        va='top'
    )

    # Annotation
    ax_inset.text(
        4.7, 0.35,
        'σₓσₚ = ℏ/2',
        fontsize=6,
        color='#003320',
        fontfamily=FONT_FAMILY,
        ha='right',
        va='bottom'
    )

    artists = [section_label, curve, fill]
    return artists, ax_inset


def draw_hyperbola_dot(ax_inset, sigma_x, sigma_p):
    '''
    Draw the moving dot showing current (σ_x, σ_p) state.

    Parameters
    ----------
    ax_inset : matplotlib Axes — the inset returned by draw_hyperbola_reference
    sigma_x  : float
    sigma_p  : float

    Returns
    -------
    artists : list for removal on next update
    '''

    glow = ax_inset.scatter(
        sigma_x, sigma_p,
        s=80,
        color=COLOR_POSITION,
        alpha=0.07,
        linewidths=0,
        zorder=4
    )

    dot = ax_inset.scatter(
        sigma_x, sigma_p,
        s=25,
        color=COLOR_POSITION,
        alpha=0.85,
        linewidths=0,
        zorder=5
    )

    return [glow, dot]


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
    from momentum import psi_to_phi
    from expectation_vals import sigma_x as compute_sigma_x
    from expectation_vals import sigma_p as compute_sigma_p
    from visualization.layout import make_layout

    x, dx = make_grid(L=10, N=1000)
    psi_norm = normalize(gaussian(x, sigma_x=2.0, a=0), dx)
    phi, p, dp = psi_to_phi(psi_norm, dx)
    sx = compute_sigma_x(x, psi_norm, dx)
    sp = compute_sigma_p(p, phi, dp)

    fig, ax_main, ax_right = make_layout()
    ref_artists, ax_inset = draw_hyperbola_reference(ax_right)
    draw_hyperbola_dot(ax_inset, sx, sp)

    print(f'sigma_x = {sx:.4f}')
    print(f'sigma_p = {sp:.4f}')
    print(f'product = {sx * sp:.4f}')

    plt.show()
