from numpy import polynomial as P
import numpy as np

# create a representation of the polynomial 1+2x+3x^2
p1 = P.Polynomial([1, 2, 3])

# create a polynomial representation by its roots.
p2 = P.Polynomial.fromroots([-1, 1])

# roots of polynomial
p1.roots()

# properties of a Polynomial
p1.coef     # coefficient
p1.domain   # input space
p1.window   # output space

# evalute p1 at points x = {1.5, 2.5, 3.5}
p1(np.array([1.5, 2.5, 3.5]))

# polynomial divison by // 
# Chebyshev polynomial
c1 = P.Chebyshev([1, 2, 3])
#print(c1)
# roots
c1.roots
# Legendre polynomial
l1 = P.Legendre.fromroots([-1, 1])
print(l1)
