# type: ignore
'''
Draws a horizontal colorbar in the bottom-right corner of ax_main.

draw_colorbar(ax) → list of artists

Called once at setup and never redrawn.
Gradient: yellow (#FFE066) → green (#00FF88) → cyan (#9EDBE2)
'''

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from mpl_toolkits.axes_grid1.inset_locator import inset_axes
from visualization.style import *


def draw_colorbar(ax):
    '''
    Render a gradient colorbar in the bottom-right corner of ax.

    Parameters
    ----------
    ax : matplotlib Axes — ax_main

    Returns
    -------
    artists : list — [inset_ax, label_text, low_text, high_text]
    '''

    cmap = LinearSegmentedColormap.from_list(
        'uncertainty',
        [COLOR_MOMENTUM, COLOR_NEUTRAL, COLOR_POSITION]
    )

    cb_ax = ax.inset_axes([0.72, 0.08, 0.24, 0.025])

    cb = plt.colorbar(
        plt.cm.ScalarMappable(cmap=cmap),
        cax=cb_ax,
        orientation='horizontal'
    )
    cb.set_ticks([])
    cb.outline.set_visible(False)
    cb_ax.set_facecolor(COLOR_BACKGROUND)

    label_text = ax.text(
        0.72, 0.115,
        'position probability |ψ|²',
        transform=ax.transAxes,
        fontsize=FONT_SIZE_FOOTER,
        color=COLOR_TEXT_DEAD,
        fontfamily=FONT_FAMILY,
        va='bottom',
        ha='left'
    )

    low_text = ax.text(
        0.72, 0.075,
        'low',
        transform=ax.transAxes,
        fontsize=FONT_SIZE_FOOTER - 0.5,
        color=COLOR_TEXT_DEAD,
        fontfamily=FONT_FAMILY,
        va='top',
        ha='left'
    )

    high_text = ax.text(
        0.96, 0.075,
        'high',
        transform=ax.transAxes,
        fontsize=FONT_SIZE_FOOTER - 0.5,
        color=COLOR_TEXT_DEAD,
        fontfamily=FONT_FAMILY,
        va='top',
        ha='right'
    )

    return [cb_ax, label_text, low_text, high_text]


if __name__ == '__main__':
    import os
    import sys

    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)

    from visualization.layout import make_layout

    fig, ax_main, ax_right = make_layout()
    draw_colorbar(ax_main)
    plt.show()
