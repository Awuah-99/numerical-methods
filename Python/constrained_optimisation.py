from common_imports import *

"""
Minimizing area of a cylinder constrained to unit volume of the cylinder 
"""
#====== Symbolic Approach =======

r, h = sympy.symbols("r, h")
Area = 2 * sympy.pi * r**2 + 2 * sympy.pi * r * h 
Volume = sympy.pi * r**2 * h

h_r = sympy.solve(Volume - 1)[0]
Area_r = Area.subs(h_r)
    # optimal radius
rsol = sympy.solve(Area_r.diff(r))[0]
# verify is the minimum
second_eriv = Area_r.diff(r, 2).subs(r, rsol)
minimum_Area = Area_r.subs(r, rsol)
minimum_Area.evalf

# =========== Numerical Approach ==============
def f(r):
    return 2 * np.pi * r**2 + 2 / r

r_min = scipy.optimize.brent(f, brack=(0.1, 4)) # optional brack parameter
f(r_min)

# Alternatively
pprint(scipy.optimize.minimize_scalar(f, bracket=(0.1, 4)))




