# type: ignore
'''
Creates the interactive controls for the uncertainty principle visualizer.

make_controls(ax_right, ax_main) → slider, radio, toggle_btn, toggle_ax

  slider     : σ_x slider (range 0.5–5.0, initial 2.0)
  radio      : wavefunction selector (Gaussian, Square Pulse, Superposed Gaussian)
  toggle_btn : Button widget that toggles the |ψ|² curve overlay
  toggle_ax  : the inset Axes hosting the toggle button

The toggle button callback is registered in update.py via closure.
'''

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, RadioButtons, Button
from matplotlib.collections import PathCollection
from visualization.style import *


def make_controls(ax_right, ax_main):
    '''
    Create and style all interactive widgets.

    Parameters
    ----------
    ax_right : matplotlib Axes — right panel (hosts slider and radio)
    ax_main  : matplotlib Axes — main panel (hosts toggle button)

    Returns
    -------
    slider     : matplotlib Slider
    radio      : matplotlib RadioButtons
    toggle_btn : matplotlib Button
    toggle_ax  : matplotlib Axes hosting the toggle button
    '''

    fig = ax_right.get_figure()
    pos = ax_right.get_position()

    left   = pos.x0
    bottom = pos.y0
    width  = pos.width
    height = pos.height

    # Controls occupy the bottom 22% of ax_right in figure coords
    ctrl_bottom = bottom
    ctrl_height = height * 0.22

    # ── Slider ────────────────────────────────────────────────────────────────
    slider_ax = fig.add_axes(
        [left + width * 0.05, ctrl_bottom + ctrl_height * 0.62, width * 0.88, 0.015],
        facecolor=COLOR_BACKGROUND
    )
    for spine in slider_ax.spines.values():
        spine.set_visible(False)

    slider = Slider(
        ax=slider_ax,
        label='',
        valmin=0.5,
        valmax=5.0,
        valinit=2.0,
        color=COLOR_POSITION,
    )
    slider.poly.set_visible(False)
    slider.track.set_color(COLOR_BORDER)
    slider.track.set_linewidth(1.5)
    slider.valtext.set_visible(False)

    # Slider labels
    fig.text(
        left + width * 0.05,
        ctrl_bottom + ctrl_height * 0.88,
        'σₓ — position uncertainty',
        color=COLOR_TEXT_DIM,
        fontsize=FONT_SIZE_LABEL,
        fontfamily=FONT_FAMILY,
        va='bottom'
    )
    fig.text(
        left + width * 0.05,
        ctrl_bottom + ctrl_height * 0.55,
        'narrow',
        color=COLOR_TEXT_DIM,
        fontsize=FONT_SIZE_LABEL,
        fontfamily=FONT_FAMILY,
        ha='left',
        va='top'
    )
    fig.text(
        left + width * 0.93,
        ctrl_bottom + ctrl_height * 0.55,
        'broad',
        color=COLOR_TEXT_DIM,
        fontsize=FONT_SIZE_LABEL,
        fontfamily=FONT_FAMILY,
        ha='right',
        va='top'
    )

    # ── Wavefunction radio buttons ─────────────────────────────────────────────
    fig.text(
        left + width * 0.05,
        ctrl_bottom + ctrl_height * 0.44,
        'wavefunction',
        color=COLOR_TEXT_DIM,
        fontsize=FONT_SIZE_LABEL,
        fontfamily=FONT_FAMILY,
        va='top'
    )

    radio_ax = fig.add_axes(
        [left + width * 0.05, ctrl_bottom, width * 0.88, ctrl_height * 0.40],
        facecolor=COLOR_BACKGROUND
    )
    for spine in radio_ax.spines.values():
        spine.set_visible(False)

    radio = RadioButtons(
        radio_ax,
        labels=['Gaussian', 'Square Pulse', 'Superposed Gaussian'],
        active=0,
    )

    buttons = getattr(radio, 'circles', None) or getattr(radio, '_buttons', [])
    n_labels = len(radio.labels)

    if isinstance(buttons, PathCollection):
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
        if buttons:
            buttons[0].set_edgecolor(COLOR_POSITION)
            buttons[0].set_facecolor(COLOR_POSITION)

    for label in radio.labels:
        label.set_color(COLOR_TEXT_DIM)
        label.set_fontsize(FONT_SIZE_LABEL)
        label.set_fontfamily(FONT_FAMILY)

    # ── Toggle button on ax_main ──────────────────────────────────────────────
    toggle_ax = ax_main.inset_axes([0.82, 0.88, 0.14, 0.07])
    toggle_ax.set_facecolor(COLOR_SURFACE)
    for spine in toggle_ax.spines.values():
        spine.set_edgecolor(COLOR_BORDER)
        spine.set_linewidth(0.5)

    toggle_btn = Button(toggle_ax, '|ψ|² curve', color=COLOR_SURFACE, hovercolor=COLOR_SURFACE)
    toggle_btn.label.set_color(COLOR_POSITION)
    toggle_btn.label.set_fontsize(FONT_SIZE_LABEL)
    toggle_btn.label.set_fontfamily(FONT_FAMILY)

    return slider, radio, toggle_btn, toggle_ax


if __name__ == '__main__':
    import os
    import sys

    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)

    from visualization.layout import make_layout

    fig, ax_main, ax_right = make_layout()
    slider, radio, toggle_btn, toggle_ax = make_controls(ax_right, ax_main)
    plt.show()
