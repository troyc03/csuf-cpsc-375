import numpy as np

def bisection(f, a, b, tol=1e-4, max_iter=100):
    # Bug 1 Fixed: Standard bisection requires f(a) and f(b) to have opposite signs
    if f(a) * f(b) >= 0:
        raise ValueError("f(a) and f(b) must have opposite signs.")
    
    iteration = 0
    # Bug 2 Fixed: Introduced a loop to iterate until tolerance or max iterations are met
    while (b - a) / 2 > tol and iteration < max_iter:
        m = (a + b) / 2
        
        # Check if the midpoint is the exact root
        if f(m) == 0:
            return m, iteration
        
        # Bug 3 Fixed: Correctly update the interval boundaries
        if f(a) * f(m) < 0:
            b = m
        else:
            a = m
            
        iteration += 1
        
    return (a + b) / 2, iteration

f = lambda x: x**2 - 4
a = 1
b = 4

root, iterations = bisection(f, a, b)
print(f'Approximated root after {iterations} iterations: {root}')
