# type: ignore
'''
Creates the figure layout for the uncertainty principle visualizer.

make_layout() → fig, ax_main, ax_right

Two-column design:
  - ax_main  (~62%): probability cloud, arrows, curve overlay, colorbar
  - ax_right (~38%): metrics, hyperbola, controls (all via transAxes)

A topbar strip sits above both panels. A vertical line separates them.
A dot grid background is drawn on ax_main.
'''

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from visualization.style import *


def make_layout():
    '''
    Create the figure and return the two main axes.

    Returns
    -------
    fig      : matplotlib Figure
    ax_main  : Axes — left panel for the visualization
    ax_right : Axes — right panel for metrics, hyperbola, controls
    '''

    fig = plt.figure(figsize=FIGURE_SIZE, dpi=FIGURE_DPI, facecolor=COLOR_BACKGROUND)

    gs = GridSpec(
        1, 2,
        figure=fig,
        width_ratios=[0.62, 0.38],
        left=0.0, right=1.0,
        top=0.955, bottom=0.0,
        wspace=0.0
    )

    ax_main  = fig.add_subplot(gs[0, 0])
    ax_right = fig.add_subplot(gs[0, 1])

    for ax in [ax_main, ax_right]:
        ax.set_facecolor(COLOR_BACKGROUND)
        ax.set_xticks([])
        ax.set_yticks([])
        for spine in ax.spines.values():
            spine.set_visible(False)

    ax_main.set_xlim(-10, 10)
    ax_main.set_ylim(-1, 1)

    # Topbar text
    fig.text(
        0.015, 0.975,
        'HEISENBERG UNCERTAINTY PRINCIPLE  ·  INTERACTIVE VISUALIZER',
        fontsize=FONT_SIZE_FOOTER,
        color=COLOR_TEXT_DEAD,
        fontfamily=FONT_FAMILY,
        va='center'
    )
    fig.text(
        0.985, 0.975,
        'ℏ = 1  ·  NATURAL UNITS  ·  N = 1000',
        fontsize=FONT_SIZE_FOOTER,
        color=COLOR_TEXT_DEAD,
        fontfamily=FONT_FAMILY,
        va='center',
        ha='right'
    )

    # Separator below topbar
    fig.add_artist(plt.Line2D(
        [0, 1], [0.955, 0.955],
        transform=fig.transFigure,
        color='#0f0f14',
        linewidth=0.8
    ))

    # Vertical panel separator
    fig.add_artist(plt.Line2D(
        [0.62, 0.62], [0, 1],
        transform=fig.transFigure,
        color=COLOR_BORDER_DIM,
        linewidth=0.8
    ))

    # Dot grid on ax_main
    x_dots = np.arange(-10, 10.5, 0.5)
    y_dots = np.arange(-1, 1.05, 0.1)
    gx, gy = np.meshgrid(x_dots, y_dots)
    ax_main.scatter(
        gx.ravel(), gy.ravel(),
        s=1,
        color=COLOR_GRID,
        zorder=0,
        linewidths=0
    )

    # Reference line at y=0
    ax_main.axhline(y=0, color=COLOR_BORDER, linewidth=0.8, alpha=0.6, zorder=0)

    return fig, ax_main, ax_right


if __name__ == '__main__':
    fig, ax_main, ax_right = make_layout()
    plt.show()
