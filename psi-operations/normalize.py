# type: ignore
'''
PURPOSE:
---

Wave functions must be normalized so that expectation values are accurate. 

INPUT
--

psi : np.ndarray - unnormalized function set up on a grid
dx : float - grid spacing obtained from make_grid()

OUTPUT
---

psi_norm : np.ndarray - normalized wavefunction


FUNCTION
---

This module sets up a simple normalize() function that:
 - takes a wavefunction defined on a range
 - finds the integral of that wavefunction over the entire range (function must go to zero on each end of range)
 - finds the normalizing factor
 - obtains the normalized psi by dividing from psi the normalizing factor
 - verifies its answer by running the function on the normalized wavefunction

'''

import numpy as np

def normalize(
        psi,
        dx
):
    """
    Normalize a wavefunction using the rectangle rule.

    Divides psi by sqrt(integral of |psi|^2 dx, i.e. alpha) to ensure that
    the resulting wavefunction integrates to 1 over the grid.

    Parameters
    ----------
    psi : np.ndarray
        Unnormalized wavefunction evaluated on a spatial grid.
    dx : float
        Grid spacing from make_grid().

    Returns
    -------
    psi_norm : np.ndarray
        Normalized wavefunction.
    """

    # let alpha be the value of the integral of |psi|**2

    alpha = np.sum((np.abs(psi)**2) * dx)

    # A = sqrt(alpha), so psi / A = psi / sqrt(alpha), giving integral = 1

    A =  np.sqrt(alpha)

    psi_norm = psi / A

    # Verify that the normalization is correct, otherwise give a warning.

    test_normalize_integral = np.sum((np.abs(psi_norm)**2) * dx)

    if np.abs(test_normalize_integral - 1) > 1e-6:
        print(f'Warning: normalization integral = {test_normalize_integral:.6f}, expected {1:.6f}')
        print(f'Consider increasing N or L for better accuracy.')
    
    return psi_norm

# Let's run a test with a gaussian()

if __name__ == "__main__":

    import sys
    sys.path.append('..')
    from physics.grid import make_grid
    from physics.wavefunctions import gaussian

    # Set up the grid and sigma_x
    x_test, dx = make_grid(L = 20, N = 4000)
    sigma_x_test = 3

    # Define psi
    psi = gaussian(
        x = x_test,
        sigma_x = 3,
        a = 1
    )

    psi_norm_test = normalize(psi, dx)

    test_psi_norm_integral = np.sum((np.abs(psi_norm_test)**2) * dx)

    if np.abs(test_psi_norm_integral - 1) < 1e-6:
        print(f'Psi normalized correctly. Integral evaluates to {test_psi_norm_integral}')
    else:
        print(f'Incorrect normalization.')