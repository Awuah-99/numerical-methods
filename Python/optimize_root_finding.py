from common_imports import *

# Bisection method
root = scipy.optimize.bisect(lambda x: np.exp(x) - 2, -2, 2)
print(root)

# Secant method
x_root_guess = 2  # initial guess
f = lambda x: np.exp(x) - 2
fprime = lambda x: np.exp(x)
print("Secant: ", scipy.optimize.newton(f, x_root_guess))
# Newton's method
print("Newton's: ", scipy.optimize.newton(f, x_root_guess, fprime=fprime))

# optimize.brentq/brenth (bisection variant)
print("brentq:", scipy.optimize.brentq(lambda x: np.exp(x) - 2, -2, 2))
print("brenth:", scipy.optimize.brenth(lambda x: np.exp(x) - 2, -2, 2))
