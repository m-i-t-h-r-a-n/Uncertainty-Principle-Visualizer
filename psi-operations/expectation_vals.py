# type: ignore
'''
PURPOSE
---

In quantum mechanics the expectation value of a quantity refers to the average value of that quantity for a given system. 
Formally, it's the average of measurements taken on an infinite number of identical systems.

Calculating expectation values is necessary for calculating the standard deviation, sigma_Q, in a particular quantity Q(x, p).
From statistics, we know that sigma_f = sqrt(<f^2> - <f>^2). 

INPUT
---

Both functions below take the following inputs:

 - f : np.ndarray
    The quantity for which expectation value/deviation is to be calculated
 - prob : np.ndarray
    the probability density function obtained as psi_star times psi (i.e. the modulus squared of psi)
 - d_var : float
    the grid spacing obtained from the make_grid() function

OUTPUT
---

 - expectation_value : float
    Expectation value <f>
 - sigma_value : float
    Standard deviation value

FUNCTION
---
 
This file sets up two functions:

 - expectation_value(f, prob, d_var)
 - sigma(f, prob, d_var) --> this one uses the above function and applies 
    
'''

import numpy as np

def expectation_value(
        f : np.ndarray,
        prob : np.ndarray,
        d_var : float
):
    '''
    Compute expectation value of given quantity f.

    Parameters
    ---
    f : np.ndarray
        The quantity for which expectation value/deviation is to be calculated

    prob : np.ndarray
        The probability density function obtained as psi_star times psi (i.e. the modulus squared of psi)

    d_var : float
        The grid spacing obtained from the make_grid() function
    
    Returns
    ---

    expectation_value_f : float

    '''

    # Run a check that the length of both arrays is the same

    if len(f) != len(prob):
        raise ValueError(f"f and prob must have same length, got {len(f)} and {len(prob)}")

    # Expectation value formula: <f> = integral(f*prob*d)

    expectation_value_f = np.sum(f * prob) * d_var

    return expectation_value_f

def sigma_value(
        f : np.ndarray,
        prob : np.ndarray,
        d_var : float
):
    '''
    Compute standard deviuation of given quantity f using expectation_value().

    Parameters
    ---
    f : np.ndarray
        The quantity for which expectation value/deviation is to be calculated

    prob : np.ndarray
        The probability density function obtained as psi_star times psi (i.e. the modulus squared of psi)

    d_var : float
        The grid spacing obtained from the make_grid() function
    
    Returns
    ---

    sigma_f : float

    '''

    # Calculate expectation value of f

    exp_f = expectation_value(f, prob, d_var)

    # Define f^2

    square_f = f ** 2

    # Calculate expectation value of f^2

    exp_f2 = expectation_value(square_f, prob, d_var)

    # Sigma formula sigma = sqrt(<f^2> - <f>^2)

    sigma_f = np.sqrt(exp_f2 - (exp_f)**2)

    return sigma_f

def sigma_x(
        x : np.ndarray,
        psi_norm : np.ndarray,
        dx : float
):
    """
    Compute position uncertainty sigma_x for a normalized wavefunction.

    Computes the standard deviation of the position probability distribution
    |psi_norm|^2 using sigma_value().

    Parameters
    ---
    x : np.ndarray
        Spatial grid from make_grid().
    psi_norm : np.ndarray
        Normalized position-space wavefunction.
    dx : float
        Spatial grid spacing.

    Returns
    ---
    sigma_x : float
        Position uncertainty, i.e. standard deviation of |psi_norm|^2.
    """

    prob_x = np.abs(psi_norm)**2
    return sigma_value(x, prob_x, dx)

def sigma_p(
        p : np.ndarray,
        phi_norm : np.ndarray,
        dp : float
):
    """
    Compute momentum uncertainty sigma_p from momentum-space wavefunction.

    Renormalizes |phi|^2 numerically before computing the standard deviation
    using sigma_value(), to account for FFT normalization convention.

    Parameters
    ---
    p : np.ndarray
        Momentum axis from psi_to_phi().
    phi : np.ndarray
        Momentum-space wavefunction from psi_to_phi().
    dp : float
        Momentum grid spacing from psi_to_phi().

    Returns
    ---
    sigma_p : float
        Momentum uncertainty, i.e. standard deviation of |phi|^2.
    """
    
    prob_p = np.abs(phi_norm)**2
    prob_p = prob_p / (np.sum(prob_p) * dp) # renormalize this
    return sigma_value(p, prob_p, dp)

if __name__ == "__main__":
    
    import sys
    sys.path.append('..')
    from physics.grid import make_grid
    from physics.wavefunctions import gaussian
    from normalize import normalize
    from momentum import psi_to_phi, HBAR

    # Set up grid and wavefunction
    x, dx = make_grid(L=20, N=1000)
    psi = gaussian(x, sigma_x=2.0, a=0)
    psi_norm = normalize(psi, dx)

    # Compute phi
    phi, p, dp = psi_to_phi(psi_norm, dx)

    # Compute sigma values
    sx = sigma_x(x, psi_norm, dx)
    sp = sigma_p(p, phi, dp)
    product = sx * sp

    print(f'sigma_x           = {sx:.6f}')
    print(f'sigma_p           = {sp:.6f}')
    print(f'sigma_x * sigma_p = {product:.6f}')
    print(f'hbar/2            = {HBAR/2:.6f}')

    if product >= HBAR/2 - 1e-6:
        print('Uncertainty principle satisfied.')
    else:
        print('Warning: uncertainty principle violated — check normalization.')