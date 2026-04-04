# type: ignore

'''
PURPOSE
---
In quantum mechanics, the function phi(p) represents the wavefunction dependent on momentum p, as opposed to
psi(x) which represents it dependent on position x. 

phi(p) is the Fourier Transform of psi(x). More accurately, it does need to be normalized. 

This file sets up the Fourier transform using Numpy's FFT to convert psi(x) to phi(p).

INPUT
---
psi_norm: np.ndarray
    The normalized wavefunction.

OUPUT
---
phi: np.ndarray
    The momentum-space wavefunction. 
    This function is automatically normalized if psi is normalized. 

FUNCTION
---    

- Take fft of psi 
- Take fftshift() and reorder the frequencies correctly to obtain phi_raw
- Obtain phi by multiplying phi_raw with the correct coefficient
- Build a frequency axis - p through fft.fftfreq()
- Define dx
- Check normalization
- Return a normalized phi

'''

import numpy as np

HBAR = 1 # since this is a visualization without real units, we can take hbar = 1

def psi_to_phi(
        psi,
        dx
):
    """
    Compute the momentum-space wavefunction phi(p) from psi(x) via FFT.

    Uses numpy's FFT: fft.fft() and fft.fftshift() to approximate the continuous Fourier transform.
    Applies the 1/sqrt(2*pi*hbar) coefficient and constructs the corresponding momentum axis p.

    Parameters
    ----------
    psi : np.ndarray
        Normalized wavefunction evaluated on a spatial grid.
    dx : float
        Grid spacing from make_grid().

    Returns
    -------
    phi : np.ndarray
        Momentum-space wavefunction.
    p : np.ndarray
        Momentum axis corresponding to phi.
    dp : float
        Grid spacing on the momentum-space axis.
    """
    
    # This computes the Fourier Transform and reorders the array [-ve, 0, +ve]
    phi_raw = np.fft.fftshift(np.fft.fft(psi)) * dx

    p = np.fft.fftshift(np.fft.fftfreq(len(psi), dx / (2 * np.pi * HBAR)))

    # Define dp just like dx

    dp = p[1] - p[0]

    # normalize phi_raw to find phi

    normalization_factor = np.sqrt(np.sum(np.abs(phi_raw)**2 * dp))
    phi = phi_raw / normalization_factor

    # Check the normalization

    test_phi_norm_integral = np.sum((np.abs(phi)**2) * dp)

    if np.abs(test_phi_norm_integral - 1) > 1e-6:
        print(f'Warning: phi normalization integral = {test_phi_norm_integral:.6f}, expected 1.0')
        print(f'Consider increasing N or L.')

    return phi, p, dp

if __name__ == "__main__":

    import sys
    sys.path.append('..')
    from physics.grid import make_grid
    from physics.wavefunctions import gaussian
    from normalize import normalize

    # Set up grid
    x, dx = make_grid(L=20, N=1000)
    sigma_x = 2.0

    # Create and normalize a Gaussian
    psi = gaussian(x, sigma_x=sigma_x, a=0)
    psi_norm = normalize(psi, dx)

    phi, p, dp = psi_to_phi(psi_norm, dx)

    # Test - I: Check normalization

    test_phi_norm_integral = np.sum((np.abs(phi)**2) * dp)

    if np.abs(test_phi_norm_integral - 1) < 1e-6:
        print(f'Phi normalized correctly. Integral evaluates to {test_phi_norm_integral}\n')
    
    # Test - II: Check peak
    # Since psi is gaussian, phi should also be Gaussian and so |phi|^2 should have a peak at 0.
    # The maximum value of phi obtained over p should be at p = 0

    peak_index = np.argmax(np.abs(phi)**2)
    print(f'Peak of |phi|^2 is at {p[peak_index]}, expected ~0.0\n')

    # Test - II: Quick Uncertainty Principle Test

    prob_p = (np.abs(phi)**2)
    prob_p = prob_p / (np.sum(prob_p) * dp)
    exp_p = np.sum((p * prob_p) * dp)
    exp_p2 = np.sum((p**2 * prob_p) * dp)

    prob_x = np.abs(psi_norm)**2
    prob_x = prob_x / (np.sum(prob_x) * dx)
    mean_x = np.sum(x * prob_x) * dx
    mean_x2 = np.sum(x**2 * prob_x) * dx

    sigma_p = np.sqrt(exp_p2 - exp_p**2)
    sigma_x_calculated = np.sqrt(mean_x2 - mean_x**2)

    print(f'sigma_x = {sigma_x_calculated:.4f}')
    print(f'sigma_p = {sigma_p:.4f}')
    print(f'sigma_x * sigma_p = {(sigma_x_calculated * sigma_p):.4f} (expected >= {(HBAR/2):.4f})')
    print(f'For Gaussian, expected exactly {(HBAR/2):.4f}')
    