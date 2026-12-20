from common_imports import *

""" Symbolic Appraoch for unconstrained multivariate optimization. """
x1, x2 = sympy.symbols("x_1, x_2")
f_sym = (x1 - 1)**4 + 5*(x2 - 1)**2 - 2*x1*x2
# Gradient
fprime_sym = [f_sym.diff(x_) for x_ in (x1, x2)]
gradient = sympy.Matrix(fprime_sym)
# Hessian
fhess_sym = [[f_sym.diff(x1_, x2_) for x1_ in (x1, x2)] for x2_ in (x1, x2)]
hessian = sympy.Matrix(fhess_sym)

# Vectorized functions
f_lmbda = sympy.lambdify((x1, x2), f_sym, 'numpy')
fprime_lmbda = sympy.lambdify((x1, x2), fprime_sym, 'numpy')
fhess_lmbda = sympy.lambdify((x1, x2), fhess_sym, 'numpy')

def func_XY_to_X_Y(f):
    """
    Wrapper for f(X) -> f(X[0], X[1])
    """
    return lambda X: np.array(f(X[0], X[1]), dtype=float)
f = func_XY_to_X_Y(f_lmbda)
fprime = func_XY_to_X_Y(fprime_lmbda)
fhess = func_XY_to_X_Y(fhess_lmbda)

# newton's method
x_opt = scipy.optimize.fmin_ncg(f, (0.0, 0.0), fprime=fprime, fhess=fhess)

# Visualize the objective function and the solution
fig, ax = plt.subplots(figsize=(6, 4))
x_ = y_ = np.linspace(-1, 4, 100)
X, Y = np.meshgrid(x_, y_)
c = ax.contour(X, Y, f_lmbda(X, Y), 50)
ax.plot(x_opt[0], x_opt[1], 'r*', markersize=15)
ax.set_xlabel(r"$x_1$", fontsize=18)
ax.set_ylabel(r"$x_2$", fontsize=18)
plt.colorbar(c, ax=ax)
plt.show()
