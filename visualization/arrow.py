# type: ignore
'''
PURPOSE
---
Draws the momentum probability arrows in the main visualization panel.

Arrow starting positions are sampled from |psi(x)|^2 — so arrows originate
from where the particle is likely to be found. Arrow lengths are rank-scaled
from |phi(p)|^2 — so the full range of probable momenta is always visible.

All arrows point right. Alpha encodes probability — brighter arrows indicate
more probable momenta. No glow layer — clean solid arrows only.

INPUT
---
ax       : matplotlib Axes — the main visualization panel
x        : np.ndarray — spatial grid from make_grid()
psi_norm : np.ndarray — normalized position-space wavefunction
phi      : np.ndarray — momentum-space wavefunction from psi_to_phi()
p        : np.ndarray — momentum axis from psi_to_phi()
dp       : float — momentum grid spacing from psi_to_phi()

OUTPUT
---
artists : list of matplotlib Artist objects
          returned so update.py can remove and redraw on slider change
'''

import numpy as np
import matplotlib.pyplot as plt
from visualization.style import *


def draw_arrows(ax, x, psi_norm, phi, p, dp):
    """
    Draw momentum probability arrows using matplotlib quiver.

    Starting positions sampled from |psi(x)|^2. Lengths rank-scaled
    from |phi(p)|^2 so full range of arrow lengths always visible.
    All arrows point right. Alpha encodes probability. No glow layer.

    Parameters
    ----------
    ax       : matplotlib Axes
        The main visualization panel to draw into.
    x        : np.ndarray
        Spatial grid from make_grid().
    psi_norm : np.ndarray
        Normalized position-space wavefunction.
    phi      : np.ndarray
        Momentum-space wavefunction from psi_to_phi().
    p        : np.ndarray
        Momentum axis from psi_to_phi().
    dp       : float
        Momentum grid spacing from psi_to_phi().

    Returns
    -------
    artists : list
        List of matplotlib Artist objects for removal on update.
    """

    artists = []

    # ── Sample starting positions from |psi(x)|^2 ────────────────────────────
    prob_x = np.abs(psi_norm)**2
    prob_x = prob_x / prob_x.sum()
    start_indices = np.random.choice(len(x), size=ARROW_N, p=prob_x)
    start_x = x[start_indices]

    # ── Sample momenta from |phi(p)|^2 ───────────────────────────────────────
    prob_p = np.abs(phi)**2
    prob_p = prob_p / (np.sum(prob_p) * dp)

    pos_mask = p > 0
    p_pos = p[pos_mask]
    prob_pos = prob_p[pos_mask]
    prob_pos = prob_pos / prob_pos.sum()

    indices = np.random.choice(len(p_pos), size=ARROW_N, p=prob_pos)
    sampled_p = p_pos[indices]
    sampled_prob = prob_pos[indices]

    # ── Rank-based length scaling ─────────────────────────────────────────────
    x_min, x_max = ax.get_xlim()
    x_range = x_max - x_min

    sorted_idx = np.argsort(sampled_p)
    ranks = np.empty_like(sorted_idx)
    ranks[sorted_idx] = np.arange(ARROW_N)
    arrow_lengths = (ranks / (ARROW_N - 1)) * ARROW_MAX_FRACTION * x_range * 0.5

    arrow_dx = arrow_lengths
    arrow_dy = np.zeros(ARROW_N)

    # ── Alpha from probability ────────────────────────────────────────────────
    prob_min = sampled_prob.min()
    prob_max = sampled_prob.max()
    if prob_max > prob_min:
        alphas = (sampled_prob - prob_min) / (prob_max - prob_min)
    else:
        alphas = np.ones(ARROW_N)
    alphas = ARROW_ALPHA_MIN + alphas * (ARROW_ALPHA_MAX - ARROW_ALPHA_MIN)

    # ── Draw arrows in alpha bins ─────────────────────────────────────────────
    # quiver does not support per-arrow alpha so we bin arrows by alpha value
    n_bins = 3
    alpha_bins = np.linspace(ARROW_ALPHA_MIN, ARROW_ALPHA_MAX, n_bins + 1)

    for b in range(n_bins):
        mask = (alphas >= alpha_bins[b]) & (alphas < alpha_bins[b + 1])
        if not mask.any():
            continue
        bin_alpha = float((alpha_bins[b] + alpha_bins[b + 1]) / 2)

        q = ax.quiver(
            start_x[mask], np.zeros(mask.sum()),
            arrow_dx[mask], arrow_dy[mask],
            color=COLOR_MOMENTUM,
            alpha=bin_alpha,
            scale=1,
            scale_units='xy',
            angles='xy',
            width=ARROW_BODY_WIDTH,
            headwidth=3,
            headlength=4,
            headaxislength=3,
            zorder=4
        )
        artists.append(q)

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
    from visualization.layout import make_layout
    from visualization.cloud import draw_cloud

    # Set up physics
    x, dx = make_grid(L=10, N=1000)
    psi = gaussian(x, sigma_x=0.5, a=0)
    psi_norm = normalize(psi, dx)
    phi, p, dp = psi_to_phi(psi_norm, dx)

    # Set up layout
    fig, ax_main, ax_hyperbola, ax_curves, ax_controls = make_layout()

    # Draw cloud first
    draw_cloud(ax_main, x, psi_norm)

    # Draw arrows
    artists = draw_arrows(ax_main, x, psi_norm, phi, p, dp)

    plt.show()