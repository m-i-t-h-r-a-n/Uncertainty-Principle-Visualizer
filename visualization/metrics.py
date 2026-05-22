# type: ignore
'''
Draws the metrics section in the top portion of ax_right.

draw_metrics(ax, sigma_x, sigma_p) → list of artists

Layout (in ax.transAxes coordinates, y from 0.55 to 1.0):
  - Section label "UNCERTAINTY VALUES"
  - σ_x card (left half): value in COLOR_POSITION
  - σ_p card (right half): value in COLOR_MOMENTUM
  - Product row (full width): value in COLOR_NEUTRAL
  - ℏ/2 row: static lower bound with divider line
'''

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from visualization.style import *


def draw_metrics(ax, sigma_x, sigma_p):
    '''
    Draw the uncertainty metrics panel into ax_right.

    Parameters
    ----------
    ax      : matplotlib Axes — the right panel (ax_right)
    sigma_x : float — current position uncertainty
    sigma_p : float — current momentum uncertainty

    Returns
    -------
    artists : list of matplotlib Artist objects for removal on update
    '''

    artists = []
    t = ax.transAxes

    def add(artist):
        artists.append(artist)
        return artist

    # ── Section label ─────────────────────────────────────────────────────────
    add(ax.text(
        0.06, 0.97,
        'UNCERTAINTY VALUES',
        transform=t,
        fontsize=FONT_SIZE_SECTION,
        color=COLOR_TEXT_GHOST,
        fontfamily=FONT_FAMILY,
        va='top',
        ha='left',
        linespacing=1.0
    ))

    # ── σ_x card (left half) ──────────────────────────────────────────────────
    card_pad = 0.03
    card_y   = 0.83
    card_h   = 0.10

    sx_bg = FancyBboxPatch(
        (0.04, card_y), 0.43, card_h,
        boxstyle='square,pad=0',
        facecolor=COLOR_SURFACE,
        edgecolor=COLOR_BORDER,
        linewidth=0.5,
        transform=t,
        zorder=2
    )
    ax.add_patch(sx_bg)
    artists.append(sx_bg)

    add(ax.text(
        0.06, card_y + card_h - card_pad,
        'σₓ  position',
        transform=t,
        fontsize=FONT_SIZE_LABEL,
        color=COLOR_TEXT_DIM,
        fontfamily=FONT_FAMILY,
        va='top'
    ))
    add(ax.text(
        0.06, card_y + card_pad,
        f'{sigma_x:.4f}',
        transform=t,
        fontsize=FONT_SIZE_VALUE,
        color=COLOR_POSITION,
        fontfamily=FONT_FAMILY,
        va='bottom'
    ))

    # ── σ_p card (right half) ─────────────────────────────────────────────────
    sp_bg = FancyBboxPatch(
        (0.53, card_y), 0.43, card_h,
        boxstyle='square,pad=0',
        facecolor=COLOR_SURFACE,
        edgecolor=COLOR_BORDER,
        linewidth=0.5,
        transform=t,
        zorder=2
    )
    ax.add_patch(sp_bg)
    artists.append(sp_bg)

    add(ax.text(
        0.55, card_y + card_h - card_pad,
        'σₚ  momentum',
        transform=t,
        fontsize=FONT_SIZE_LABEL,
        color=COLOR_TEXT_DIM,
        fontfamily=FONT_FAMILY,
        va='top'
    ))
    add(ax.text(
        0.55, card_y + card_pad,
        f'{sigma_p:.4f}',
        transform=t,
        fontsize=FONT_SIZE_VALUE,
        color=COLOR_MOMENTUM,
        fontfamily=FONT_FAMILY,
        va='bottom'
    ))

    # ── Product row (full width) ──────────────────────────────────────────────
    prod      = sigma_x * sigma_p
    prod_y    = 0.70
    prod_h    = 0.10
    prod_color = COLOR_NEUTRAL if abs(prod - HBAR / 2) <= 0.01 else COLOR_TEXT

    prod_bg = FancyBboxPatch(
        (0.04, prod_y), 0.92, prod_h,
        boxstyle='square,pad=0',
        facecolor=COLOR_SURFACE,
        edgecolor=COLOR_BORDER,
        linewidth=0.5,
        transform=t,
        zorder=2
    )
    ax.add_patch(prod_bg)
    artists.append(prod_bg)

    add(ax.text(
        0.06, prod_y + prod_h - card_pad,
        'σₓ · σₚ  product',
        transform=t,
        fontsize=FONT_SIZE_LABEL,
        color=COLOR_TEXT_DIM,
        fontfamily=FONT_FAMILY,
        va='top'
    ))
    add(ax.text(
        0.06, prod_y + card_pad,
        f'{prod:.4f}',
        transform=t,
        fontsize=FONT_SIZE_VALUE_SM,
        color=prod_color,
        fontfamily=FONT_FAMILY,
        va='bottom'
    ))

    # ── ℏ/2 row ───────────────────────────────────────────────────────────────
    divider_y = 0.67

    divider_line, = ax.plot(
        [0.04, 0.96], [divider_y, divider_y],
        color=COLOR_BORDER_DIM,
        linewidth=0.5,
        transform=t,
        zorder=1
    )
    artists.append(divider_line)

    add(ax.text(
        0.06, divider_y - 0.02,
        'ℏ/2  lower bound',
        transform=t,
        fontsize=FONT_SIZE_LABEL,
        color=COLOR_TEXT_GHOST,
        fontfamily=FONT_FAMILY,
        va='top'
    ))
    add(ax.text(
        0.06, divider_y - 0.09,
        '0.5000',
        transform=t,
        fontsize=FONT_SIZE_READOUT,
        color=COLOR_TEXT_DEAD,
        fontfamily=FONT_FAMILY,
        va='top'
    ))

    return artists


if __name__ == '__main__':
    import os
    import sys

    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)

    from visualization.layout import make_layout

    fig, ax_main, ax_right = make_layout()
    draw_metrics(ax_right, sigma_x=1.4142, sigma_p=0.3536)
    plt.show()
