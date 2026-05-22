# type: ignore
'''
Standalone verification script — not imported by main.py.

Cross-checks σ_p via two independent routes for all three wavefunction types:
  Route 1 — FFT:      compute φ(p) via psi_to_phi(), then σ_p from |φ(p)|²
  Route 2 — Operator: compute ⟨p⟩ and ⟨p²⟩ via the -iℏ ∂/∂x operator

Usage:
    python verify.py

Exits with code 0 if all checks pass, code 1 if any check fails.
'''

import os
import sys
import numpy as np

project_root = os.path.abspath(os.path.dirname(__file__))
psi_ops_path = os.path.join(project_root, 'psi-operations')

for _p in [project_root, psi_ops_path]:
    if _p not in sys.path:
        sys.path.insert(0, _p)

from physics.grid import make_grid
from physics.wavefunctions import gaussian, square_pulse, superposed_gaussian
from normalize import normalize
from momentum import psi_to_phi
from expectation_vals import sigma_x as compute_sigma_x
from expectation_vals import sigma_p as compute_sigma_p

HBAR = 1


def sigma_p_operator(psi_norm, dx):
    '''Compute σ_p via the -iℏ ∂/∂x momentum operator (finite differences).'''
    dpsi_dx   = (psi_norm[2:]  - psi_norm[:-2]) / (2 * dx)
    d2psi_dx2 = (psi_norm[2:]  - 2 * psi_norm[1:-1] + psi_norm[:-2]) / dx**2

    psi_inner = psi_norm[1:-1]
    exp_p  = -1j * HBAR * np.sum(psi_inner.conj() * dpsi_dx)   * dx
    exp_p2 =     -HBAR**2 * np.sum(psi_inner.conj() * d2psi_dx2) * dx

    return float(np.sqrt(np.real(exp_p2 - exp_p**2)))


def run_verification(label, psi_norm, x, dx):
    phi, p, dp = psi_to_phi(psi_norm, dx)

    sx    = compute_sigma_x(x, psi_norm, dx)
    sp1   = compute_sigma_p(p, phi, dp)
    sp2   = sigma_p_operator(psi_norm, dx)
    diff  = abs(sp1 - sp2)
    agree = 'PASS' if diff < 1e-3 else 'FAIL'
    prod  = sx * sp1
    bound = HBAR / 2
    check = 'SATISFIED' if prod >= bound - 1e-6 else 'VIOLATED'

    print(f'── {label} ──')
    print(f'  sigma_x            = {sx:.6f}')
    print(f'  sigma_p (FFT)      = {sp1:.6f}')
    print(f'  sigma_p (operator) = {sp2:.6f}')
    print(f'  agreement          = {agree}  (|diff| = {diff:.2e})')
    print(f'  sigma_x * sigma_p  = {prod:.6f}')
    print(f'  hbar/2             = {bound:.4f}')
    print(f'  uncertainty check  = {check}')
    print()

    return agree == 'PASS' and check == 'SATISFIED'


def main():
    x, dx = make_grid(L=10, N=1000)
    sigma_x_param = 2.0

    wavefunctions = [
        ('Gaussian',           normalize(gaussian(x, sigma_x=sigma_x_param, a=0), dx)),
        ('Square Pulse',       normalize(square_pulse(x, sigma_x=sigma_x_param, a=0), dx)),
        ('Superposed Gaussian', normalize(
            superposed_gaussian(
                x,
                sigma_x1=sigma_x_param, sigma_x2=sigma_x_param,
                a1=-sigma_x_param,      a2=sigma_x_param
            ),
            dx
        )),
    ]

    all_pass = True
    print()
    for label, psi_norm in wavefunctions:
        passed = run_verification(label, psi_norm, x, dx)
        all_pass = all_pass and passed

    if all_pass:
        print('All checks passed.')
        sys.exit(0)
    else:
        print('One or more checks failed.')
        sys.exit(1)


if __name__ == '__main__':
    main()
