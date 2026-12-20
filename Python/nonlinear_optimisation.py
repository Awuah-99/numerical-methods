from common_imports import *

def f(X):
    x, y = X
    return (4*np.sin(np.pi * x) + 6*np.sin(np.pi * y)) + (x - 1)**2 + (y - 1)**2

# use brute-force to pick suitable initial point for the non-linear problem.
x_start = scipy.optimize.brute(f, (slice(-3, 5, 0.5),
                             slice(-3, 5, 0.5)), finish=None)

# use the initial point in an iterative solver
x_opt = scipy.optimize.fmin_bfgs(f, x_start)

def func_X_Y_to_XY(f, X, Y):
    """
    Wrapper for f(X, Y) -> f([X, Y])
    """
    s = np.shape(X)
    return f(np.vstack([X.ravel(), Y.ravel()])).reshape(*s)

fig, ax = plt.subplots(figsize=(6, 4))
x_ = y_ = np.linspace(-3, 5, 100)
X, Y = np.meshgrid(x_, y_)
c = ax.contour(X, Y, func_X_Y_to_XY(f, X, Y), 25)
ax.plot(x_opt[0], x_opt[1], 'r*', markersize=15)
ax.set_xlabel(r"$x_1$", fontsize=18)
ax.set_ylabel(r"$x_2$", fontsize=18)
plt.colorbar(c, ax=ax)
plt.show()
