# type: ignore
'''
PURPOSE
---
Creates the interactive controls for the uncertainty principle visualizer.

Contains a sigma_x slider and a wavefunction selector (RadioButtons).
Both widgets are styled to match the dark aesthetic of the visualizer.

The slider controls position uncertainty sigma_x.
The wavefunction selector switches between available wavefunction types.

Widgets are returned so update.py can register callbacks on them.

INPUT
---
ax_controls : matplotlib Axes — the controls panel (bottom left)

OUTPUT
---
slider      : matplotlib Slider object
radio       : matplotlib RadioButtons object
'''

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, RadioButtons
from matplotlib.collections import PathCollection
from style import *


def make_controls(ax_controls):
    """
    Create and style the sigma_x slider and wavefunction selector.

    Parameters
    ----------
    ax_controls : matplotlib Axes
        The controls panel to draw widgets into.

    Returns
    -------
    slider : matplotlib Slider
        The sigma_x slider widget.
    radio : matplotlib RadioButtons
        The wavefunction selector widget.
    """

    # Hide the controls axes itself — widgets draw into sub-axes 
    ax_controls.set_visible(False)
    fig = ax_controls.get_figure()

    # Get controls panel position in figure coordinates 
    pos = ax_controls.get_position()
    left   = pos.x0
    bottom = pos.y0
    width  = pos.width
    height = pos.height

    # Slider label 
    label_ax = fig.add_axes([left, bottom + height * 0.72, width * 0.65, 0.03])
    label_ax.set_visible(False)

    # Slider axes 
    slider_ax = fig.add_axes(
        [left + width * 0.05, bottom + height * 0.55, width * 0.60, 0.02],
        facecolor=COLOR_BACKGROUND
    )
    for spine in slider_ax.spines.values():
        spine.set_visible(False)

    # Create slider 
    slider = Slider(
        ax=slider_ax,
        label='',
        valmin=0.5,
        valmax=5.0,
        valinit=2.0,
        color=COLOR_POSITION,
    )

    # Style slider 
    slider.poly.set_visible(False)
    slider.track.set_color(COLOR_AXIS)
    slider.track.set_linewidth(1.5)
    slider.valtext.set_visible(False)

    # Slider annotations 
    fig.text(
        left + width * 0.03,
        bottom + height * 0.63,
        r'$\sigma_x$ — position uncertainty',
        color=COLOR_TEXT_DIM,
        fontsize=FONT_TICK,
        fontfamily=FONT_FAMILY,
        va='bottom'
    )

    fig.text(
        left + width * 0.03,
        bottom + height * 0.48,
        'narrow',
        color=COLOR_TEXT_DIM,
        fontsize=FONT_TICK,
        fontfamily=FONT_FAMILY,
        ha='left',
        va='top'
    )

    fig.text(
        left + width * 0.68,
        bottom + height * 0.48,
        'broad',
        color=COLOR_TEXT_DIM,
        fontsize=FONT_TICK,
        fontfamily=FONT_FAMILY,
        ha='right',
        va='top'
    )

    # Wavefunction selector label
    fig.text(
        left + width * 0.03,
        bottom + height * 0.38,
        'wavefunction',
        color=COLOR_TEXT_DIM,
        fontsize=FONT_TICK,
        fontfamily=FONT_FAMILY,
        va='top'
    )

    # RadioButtons axes
    radio_ax = fig.add_axes(
        [left + width * 0.03, bottom, width * 0.65, height * 0.35],
        facecolor=COLOR_BACKGROUND
    )
    for spine in radio_ax.spines.values():
        spine.set_visible(False)

    # Create RadioButtons 
    radio = RadioButtons(
        radio_ax,
        labels=['Gaussian', 'Square Pulse', 'Superposed Gaussian'],
        active=0,
    )

    # Style RadioButtons 
    buttons = getattr(radio, 'circles', None) or getattr(radio, '_buttons', [])
    n_labels = len(radio.labels)

    if isinstance(buttons, PathCollection):
        # New matplotlib API: circles is a PathCollection (scatter-based)
        fcolors = [COLOR_BACKGROUND] * n_labels
        ecolors = [COLOR_TEXT_DIM] * n_labels
        fcolors[0] = COLOR_POSITION
        ecolors[0] = COLOR_POSITION
        buttons.set_facecolors(fcolors)
        buttons.set_edgecolors(ecolors)
        buttons.set_linewidth(0.8)
    else:
        for btn in buttons:
            if hasattr(btn, 'set_radius'):
                btn.set_radius(0.06)
            btn.set_facecolor(COLOR_BACKGROUND)
            btn.set_edgecolor(COLOR_TEXT_DIM)
            btn.set_linewidth(0.8)
        # Active button styling
        if buttons:
            buttons[0].set_edgecolor(COLOR_POSITION)
            buttons[0].set_facecolor(COLOR_POSITION)

    for label in radio.labels:
        label.set_color(COLOR_TEXT_DIM)
        label.set_fontsize(FONT_TICK)
        label.set_fontfamily(FONT_FAMILY)

    return slider, radio


if __name__ == "__main__":
    import os
    import sys

    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    psi_ops_path = os.path.join(project_root, 'psi-operations')

    if project_root not in sys.path:
        sys.path.append(project_root)
    if psi_ops_path not in sys.path:
        sys.path.append(psi_ops_path)

    from layout import make_layout

    fig, ax_main, ax_hyperbola, ax_curves, ax_controls = make_layout()

    slider, radio = make_controls(ax_controls)

    plt.show()