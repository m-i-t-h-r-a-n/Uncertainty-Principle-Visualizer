# type: ignore
'''
Central update closure for the uncertainty principle visualizer.

make_update(...) → (update, toggle_callback)

  update(sigma_x_val)  : called by the slider on every change
  toggle_callback()    : called by the toggle button to show/hide |ψ|² curve
'''

import os
import sys

import numpy as np
import matplotlib.pyplot as plt

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
psi_ops_path = os.path.join(project_root, 'psi-operations')

for _p in [project_root, psi_ops_path]:
    if _p not in sys.path:
        sys.path.insert(0, _p)

from physics.wavefunctions import gaussian, square_pulse, superposed_gaussian
from normalize import normalize
from momentum import psi_to_phi
from expectation_vals import sigma_x as compute_sigma_x
from expectation_vals import sigma_p as compute_sigma_p

from visualization.cloud import draw_cloud
from visualization.arrow import draw_arrows
from visualization.curve_overlay import draw_curve_overlay
from visualization.metrics import draw_metrics
from visualization.hyperbola import draw_hyperbola_dot
from visualization.style import *


def make_update(ax_main, ax_right, ax_hyperbola_inset, x, dx, radio, toggle_btn):
    '''
    Factory — creates the update and toggle_callback closures.

    Parameters
    ----------
    ax_main            : matplotlib Axes — main visualization panel
    ax_right           : matplotlib Axes — right panel
    ax_hyperbola_inset : matplotlib Axes — inset returned by draw_hyperbola_reference
    x                  : np.ndarray — spatial grid
    dx                 : float — grid spacing
    radio              : RadioButtons — wavefunction selector
    toggle_btn         : Button — curve overlay toggle

    Returns
    -------
    update          : callable — register with slider.on_changed()
    toggle_callback : callable — register with toggle_btn.on_clicked()
    '''

    current_artists = {'main': [], 'right': [], 'curve': []}
    curve_visible   = [True]
    current_state   = {'psi_norm': None, 'x': x}

    # Corner info text — created once, updated with set_text()
    corner_wf = ax_main.text(
        0.02, 0.96,
        '',
        transform=ax_main.transAxes,
        fontsize=FONT_SIZE_CORNER,
        color=COLOR_TEXT_GHOST,
        fontfamily=FONT_FAMILY,
        va='top',
        ha='left',
        zorder=10
    )
    corner_sx = ax_main.text(
        0.02, 0.90,
        '',
        transform=ax_main.transAxes,
        fontsize=FONT_SIZE_CORNER,
        color=COLOR_TEXT_GHOST,
        fontfamily=FONT_FAMILY,
        va='top',
        ha='left',
        zorder=10
    )

    def _remove_group(key):
        for artist in current_artists[key]:
            try:
                artist.remove()
            except Exception:
                pass
        current_artists[key].clear()

    def _get_wavefunction(sigma_x_val):
        label = radio.value_selected
        if label == 'Gaussian':
            psi = gaussian(x, sigma_x=sigma_x_val, a=0)
        elif label == 'Square Pulse':
            psi = square_pulse(x, sigma_x=sigma_x_val, a=0)
        else:
            psi = superposed_gaussian(
                x,
                sigma_x1=sigma_x_val,
                sigma_x2=sigma_x_val,
                a1=-sigma_x_val,
                a2=sigma_x_val
            )
        return normalize(psi, dx)

    def update(sigma_x_val):
        # Remove dynamic artists
        _remove_group('main')
        _remove_group('right')
        _remove_group('curve')

        # Physics
        psi_norm = _get_wavefunction(sigma_x_val)
        phi, p, dp = psi_to_phi(psi_norm, dx)
        sx = compute_sigma_x(x, psi_norm, dx)
        sp = compute_sigma_p(p, phi, dp)

        current_state['psi_norm'] = psi_norm

        # Main panel
        cloud_artists = draw_cloud(ax_main, x, psi_norm)
        arrow_artists = draw_arrows(ax_main, x, psi_norm, phi, p, dp)
        current_artists['main'].extend(cloud_artists + arrow_artists)

        # Curve overlay
        curve_artists = draw_curve_overlay(ax_main, x, psi_norm)
        current_artists['curve'].extend(curve_artists)
        if not curve_visible[0]:
            for a in curve_artists:
                a.set_alpha(0)

        # Right panel
        metrics_artists = draw_metrics(ax_right, sx, sp)
        dot_artists     = draw_hyperbola_dot(ax_hyperbola_inset, sx, sp)
        current_artists['right'].extend(metrics_artists + dot_artists)

        # Corner info
        wf_label = radio.value_selected.upper()
        corner_wf.set_text(wf_label)
        corner_sx.set_text(f'σₓ = {sx:.4f}')

        ax_main.get_figure().canvas.draw_idle()

    def toggle_callback():
        curve_visible[0] = not curve_visible[0]

        if not curve_visible[0]:
            for a in current_artists['curve']:
                a.set_alpha(0)
            toggle_btn.label.set_color(COLOR_TEXT_GHOST)
        else:
            # Redraw curve at current state
            _remove_group('curve')
            psi_norm = current_state['psi_norm']
            if psi_norm is not None:
                curve_artists = draw_curve_overlay(ax_main, x, psi_norm)
                current_artists['curve'].extend(curve_artists)
            toggle_btn.label.set_color(COLOR_POSITION)

        ax_main.get_figure().canvas.draw_idle()

    return update, toggle_callback
