# Uncertainty Principle Visualizer

An interactive visualization of Heisenberg's Uncertainty Principle built in Python with NumPy and Matplotlib — no physics libraries.

![Screenshot](assets/screenshot.png)

---

## Physics

Heisenberg's uncertainty principle states that for any quantum state,

    σ_x · σ_p ≥ ℏ/2

where σ_x and σ_p are the standard deviations of position and momentum measurements. This is not a statement about measurement precision — it is a fundamental property of quantum states encoded in the structure of the Fourier transform.

The momentum-space wavefunction φ(p) is the Fourier transform of ψ(x):

    φ(p) = (1/√(2πℏ)) ∫ ψ(x) e^{-ipx/ℏ} dx

A narrow ψ(x) forces a broad φ(p), and vice versa. The product σ_x · σ_p cannot be pushed below ℏ/2.

The Gaussian saturates the bound — it achieves σ_x · σ_p = ℏ/2 exactly, making it the minimum-uncertainty state. The square pulse and superposed Gaussian violate neither the bound nor common sense, but sit strictly above it.

This visualizer computes σ_x and σ_p numerically from the expectation values ⟨x⟩, ⟨x²⟩, ⟨p⟩, ⟨p²⟩ using rectangle-rule integration at N = 1000 grid points. φ(p) is computed via NumPy's FFT with the correct 1/√(2π) prefactor and frequency axis. Natural units ℏ = 1 are used throughout.

---

## Features

- **Interactive slider** — drag to change σ_x and watch all panels update in real time
- **Wavefunction selector** — Gaussian, Square Pulse, Superposed Gaussian
- **Color-encoded probability cloud** — dots sampled from |ψ(x)|², colored by local probability (cyan = high, yellow = low)
- **Momentum arrows** — sampled from |φ(p)|², length and opacity encode probability
- **Toggleable |ψ|² curve overlay** — plots the probability density as a thin line above the cloud
- **σ_x vs σ_p hyperbola** — live dot on the σ_xσ_p = ℏ/2 curve
- **Live numerical readouts** — σ_x, σ_p, their product, and the ℏ/2 lower bound
- **Verification script** — cross-checks σ_p via two independent routes (FFT and momentum operator)

---

## Implementation

The physics pipeline runs entirely on NumPy:

```
σ_x_param →
  get_wavefunction(label, σ_x_param)
    normalize(ψ, dx)
      psi_to_phi(ψ_norm, dx)   ← FFT
        σ_x(x, ψ_norm, dx)     ← ⟨x⟩, ⟨x²⟩
        σ_p(p, φ, dp)          ← ⟨p⟩, ⟨p²⟩
```

No Qiskit, no QuTiP, no physics libraries. The only non-standard dependency is SciPy, used solely for `gaussian_filter1d` smoothing in the cloud rendering.

The verification script (`verify.py`) computes σ_p by two independent routes — FFT and the -iℏ ∂/∂x momentum operator applied via central finite differences — and checks that they agree to within 1e-3.

---

## Installation

```bash
pip install numpy matplotlib scipy
```

Python 3.10+ recommended.

---

## Usage

```bash
python main.py
```

To run the physics verification independently:

```bash
python verify.py
```

---

## Controls

| Control | Action |
|---|---|
| Slider | Change position uncertainty σ_x (0.5 → 5.0) |
| Radio buttons | Switch wavefunction type |
| \|ψ\|² curve button | Toggle the probability density curve overlay |

---

## Project Structure

```
uncertainty-principle/
│
├── physics/
│   ├── grid.py               — make_grid(L, N) → x, dx
│   └── wavefunctions.py      — gaussian(), square_pulse(), superposed_gaussian()
│
├── psi-operations/
│   ├── normalize.py          — normalize(psi, dx) → psi_norm
│   ├── momentum.py           — psi_to_phi(psi, dx) → phi, p, dp
│   └── expectation_vals.py   — sigma_x(), sigma_p()
│
├── visualization/
│   ├── style.py              — all visual constants
│   ├── layout.py             — make_layout() → fig, ax_main, ax_right
│   ├── cloud.py              — probability dot cloud
│   ├── arrow.py              — momentum arrows
│   ├── curve_overlay.py      — |ψ|² curve overlay
│   ├── colorbar.py           — gradient colorbar
│   ├── hyperbola.py          — σ_x vs σ_p reference plot
│   ├── metrics.py            — numerical readout panel
│   ├── controls.py           — slider, radio buttons, toggle button
│   └── update.py             — update closure wiring everything together
│
├── verify.py                 — cross-checks σ_p via two independent routes
└── main.py                   — entry point
```

---

## License

MIT
