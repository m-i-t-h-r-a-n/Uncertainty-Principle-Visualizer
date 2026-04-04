# This file sets up a few basic wavefunctions including the Gaussian 
# type: ignore

import numpy as np

def square_pulse(
        x : np.ndarray,
        sigma_x : float,
        a : float
):
    '''
    Returns unnormalized square pulse. 
    
    Parameters
    ---
    x : np.ndarray made by the grid
    sigma_x : position uncertainty; width of the pulse (w = 2 sqrt3 * sigma_x)
    a : the offest of the function on the x axis

    Returns
    ---
    psi 

    '''

    if sigma_x <= 0:
        raise ValueError(f'sigma_x must be positive, got {sigma_x}')
    if a < x[0] or a > x[-1]:
        raise ValueError(f'Offset a={a} is outside grid range [{x[0]:.3f}, {x[-1]:.3f}]')
    
    width = 2 * np.sqrt(3) * sigma_x

    psi = np.zeros(len(x))
    psi[((x - a) >= -width/2) & ((x - a) <= width/2)] = 1.0

    return psi

def gaussian(
        x : np.ndarray, 
        sigma_x : float,
        a : float
):
    '''
    Returns unnormalized Gaussian function.

    Parameters
    ---
    x : np.ndarray
    sigma_x : positional uncertainty
    a : offset from origin

    Returns
    ---
    psi 

    '''

    # Note – the sigma_x parameter is not equal to the actual postional uncertainty. 
    # In code, ensure to compute sigma_x numerically. 


    if sigma_x <= 0:
        raise ValueError(f'sigma_x must be positive, got {sigma_x}')
    if a < x[0] or a > x[-1]:
        raise ValueError(f'Offset a={a} is outside grid range [{x[0]:.3f}, {x[-1]:.3f}]')
    
    psi = np.exp(-(x - a)**2 / (2 * sigma_x ** 2))
    return psi

def superposed_gaussian(
        x,
        sigma_x1, sigma_x2,
        a1, a2
):
    '''
    Returns a sum of two superposed unnormalized gaussian functions.

    Parameters:
    x : np.ndarray
        The range over which these Gaussians are defined.

    sigma_x1, sigma_x2 : float
        The positional uncertainty

    a1, a2 : float
        Offset of each of these Gaussian functions
    
    Returns
    ---
    psi : np.ndarray

    '''
    if a1 == a2:
        raise ValueError(f'a1 and a2 should be different, got a1 = {a1} = a2.')
    
    psi = gaussian(x, sigma_x1, a1) + gaussian(x, sigma_x2, a2)
    return psi

# Running a few test cases here. 

from physics.grid import make_grid

if __name__ == "__main__":
    
    x_test, dx_test = make_grid(L = 10, N = 1000)
    sigma_x_test = 2
    
    # Square Pulse Test

    w = 2 * np.sqrt(3) * sigma_x_test 

    psi = square_pulse(
        x = x_test,
        sigma_x = sigma_x_test,
        a = 0
    )
    non_zero = x_test[psi > 0]
    print('Square Pulse Test')
    print(f'Non-zero region: {non_zero[0]:.3f} to {non_zero[-1]:.3f}.')
    print(f'Expected: {(- w / 2):.3f} to {(w / 2):.3f}\n')

    center_index = len(x_test) // 2
    print(f'Value at center: {psi[center_index]:.3f}.')
    print(f'Expected: 1.000')

    # Gaussian Function Test

    psi = gaussian(
        x = x_test,
        sigma_x = sigma_x_test,
        a = 0.0
    )

    print('Gaussian Function Test')
    print(f'Value at center: {psi[center_index]:.3f}.')
    print(f'Expected: 1.000\n')

    # Superposed Gaussian Test
    
    sigma_x1_test = 3
    sigma_x2_test = 4

    a1_test = 2
    a2_test = 5

    psi = superposed_gaussian(
        x = x_test,
        sigma_x1 = sigma_x1_test,
        sigma_x2 = sigma_x2_test,
        a1 = a1_test,
        a2 = a2_test
    )

    idx_a1 = np.argmin(np.abs(x_test - a1_test))
    idx_a2 = np.argmin(np.abs(x_test - a2_test))

    expected_a1 = 1 + np.exp(-(a1_test - a2_test)**2 / (2 * sigma_x2_test**2))
    expected_a2 = 1 + np.exp(-(a2_test - a1_test)**2 / (2 * sigma_x1_test**2))


    print('Superposed Gaussian Function Test')
    print(f'Value at x = {a1_test} is {psi[idx_a1]:.3f}.')
    print(f'Expected at x = {a1_test} is {expected_a1:.3f}')
    print(f'Value at x = {a2_test} is {psi[idx_a2]:.3f}.')
    print(f'Expected at x = {a2_test} is {expected_a2:.3f}')



