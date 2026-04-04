# This file sets up a grid function to define the range on which the wavefunction is defined. 
# type: ignore

import numpy as np

def make_grid(
        L = float,
        N = int):
    
    '''
    Generate a uniform grid on range [-L, L]

    Parameters
    ---
    L : length of range
    N : number of points sampled

    Returns
    ---

    x : np.ndarray
        Array of evenly spaced points from -L to L

    dx : float
        Grid spacing (distance between consecutive sampled points)
    '''

    x = np.linspace(-L, L, N)
    dx = x[1] - x[0] 

    # a small error check
    if L <= 0:
        raise ValueError(f'Range length L must be positive, got {L}')
    if N < 2:
        raise ValueError(f'Must sample >= 2 points along range, got {N}')

    return x, dx

# Short Test

if __name__ == "__main__":
    x, dx = make_grid(L = 10, N = 1024)
    print(f'Grid: {len(x)} points from {x[0]:.2f} to {x[-1]:.2f}')
    print(f'Spacing dx = {dx:.6f}')
    print(f'Expected dx: {20/1024:.6f}')


