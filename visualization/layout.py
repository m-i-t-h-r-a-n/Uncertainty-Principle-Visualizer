# type: ignore

from matplotlib.gridspec import GridSpec
import matplotlib.pyplot as plt
from style import *


def make_layout():

    '''
    Create the figure and return all the axes subplots/objects.

    Returns
    ---
    fig, ax_main, ax_hyperbola, ax_curves, ax_controls
    '''

    # Create the figure
    fig = plt.figure(
        figsize = FIGURE_SIZE,
        dpi = FIGURE_DPI,
        facecolor = COLOR_BACKGROUND
    )

    # Define grid with GridSpec
    gs = GridSpec(
        nrows = 3,
        ncols = 2,
        figure = fig,
        width_ratios = [0.30, 0.68],
        hspace = 0.3,
        wspace = 0.05
    )

    # Create axes

    ax_main = fig.add_subplot(gs[:, 1])
    ax_hyperbola = fig.add_subplot(gs[0, 0])
    ax_curves = fig.add_subplot(gs[1, 0])
    ax_controls = fig.add_subplot(gs[2, 0])

    # Make all axes the same color as background

    for ax in [ax_main, ax_hyperbola, ax_curves, ax_controls]:
        ax.set_facecolor(COLOR_BACKGROUND)
        ax.tick_params(colors=COLOR_TEXT_DIM, labelsize=FONT_TICK)
        for spine in ax.spines.values():
            spine.set_edgecolor(COLOR_AXIS)

    # Remove everything from main axes

    ax_main.set_xticks([])
    ax_main.set_yticks([])
    for spine in ax_main.spines.values():
        spine.set_visible(False)

    # Remove everything from controls axes

    ax_controls.set_xticks([])
    ax_controls.set_yticks([])
    for spine in ax_controls.spines.values():
        spine.set_visible(False)

    # Same for the remaining axes

    ax_hyperbola.set_xticks([])
    ax_hyperbola.set_yticks([])
    ax_curves.set_xticks([])
    ax_curves.set_yticks([])

    return fig, ax_main, ax_hyperbola, ax_curves, ax_controls

if __name__ == "__main__":
    fig, ax_main, ax_hyperbola, ax_curves, ax_controls = make_layout()
    plt.show()