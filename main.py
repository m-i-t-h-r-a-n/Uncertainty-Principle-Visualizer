# type: ignore
'''
Entry point for the Uncertainty Principle Visualizer.

Usage:
    python main.py

Controls:
    σ_x slider       — drag to change position uncertainty
    Wavefunction radio — select wavefunction type
    |ψ|² curve button — toggle the probability density curve overlay
'''

import sys
import os

project_root = os.path.abspath(os.path.dirname(__file__))
psi_ops_path = os.path.join(project_root, 'psi-operations')

for _p in [project_root, psi_ops_path]:
    if _p not in sys.path:
        sys.path.insert(0, _p)

import matplotlib.pyplot as plt

from physics.grid import make_grid
from visualization.layout import make_layout
from visualization.hyperbola import draw_hyperbola_reference
from visualization.colorbar import draw_colorbar
from visualization.controls import make_controls
from visualization.update import make_update


def main():
    '''Launch the uncertainty principle visualizer.'''

    x, dx = make_grid(L=10, N=1000)

    fig, ax_main, ax_right = make_layout()

    try:
        fig.canvas.manager.set_window_title('Uncertainty Principle Visualizer')
    except Exception:
        pass

    # Fixed elements — drawn once
    _ref_artists, ax_hyperbola_inset = draw_hyperbola_reference(ax_right)
    draw_colorbar(ax_main)

    # Controls
    slider, radio, toggle_btn, toggle_ax = make_controls(ax_right, ax_main)

    # Update closures
    update, toggle_callback = make_update(
        ax_main,
        ax_right,
        ax_hyperbola_inset,
        x, dx,
        radio,
        toggle_btn
    )

    # Register callbacks
    slider.on_changed(update)
    radio.on_clicked(lambda label: update(slider.val))
    toggle_btn.on_clicked(lambda event: toggle_callback())

    # Initial draw
    update(slider.valinit)

    plt.show()


if __name__ == '__main__':
    main()
