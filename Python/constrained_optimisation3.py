from common_imports import *


Constrained optimization with Lagrangian function.
"""
"""# maximize the volume of a cuboid constrained a unit total surface area.
x = x0, x1, x2, l = sympy.symbols("x_0, x_1, x_2, lambda")
f = x0 * x1 * x2 # volume
g = 2 * (x0*x1 + x1*x2 + x2*x0) - 1
# Lagrangian
L = f + l * g
grad_L = [sympy.diff(L, x_) for x_ in x]
sols = sympy.solve(grad_L)


# ============= Sequential Least Squaes Programming ======
def f(X):
    return -X[0] * X[1] * X[2]

def g(X):
    return 2 * (X[0]*X[1] + X[1]*X[2] + X[2]*X[0]) - 1

constraint = dict(type='eq', fun=g)
result = optimize.minimize(f, [0.5, 1, 1.5], method='SLSQP',
                           constraints=[constraint])

# ===== constraint inequality ===========
def func_X_Y_to_XY(f, X, Y):
    s = np.shape(X)
    return f(np.vstack([
            X.ravel(), Y.ravel()])).reshape(*s) 
def f(X):
    return (X[0] - 1)**2 + (X[1] - 1)**2
def g(X):
    return X[1] - 1.75 - (X[0] - 0.75)**4
constraints = [dict(type='ineq', fun=g)]
x_opt = optimize.minimize(f, (0, 0), method='BFGS').x # unconstrained for comparison
x_cons_opt = optimize.minimize(f, (0, 0), method='SLSQP',
                               constraints=constraints).x

fig, ax = plt.subplots(figsize=(6, 4))
x_ = y_ = np.linspace(-1, 3, 100)
X, Y = np.meshgrid(x_, y_)
c = ax.contour(X, Y, func_X_Y_to_XY(f, X, Y), 50)
ax.plot(x_opt[0], x_opt[1], 'b*', markersize=15)
ax.plot(x_, 1.75 + (x_ - 0.75)**4, 'k-', markersize=15)
ax.fill_between(x_, 1.75 + (x_ - 0.75)**4, 3, color='grey')
ax.plot(x_cons_opt[0], x_cons_opt[1], 'r*', markersize=15)

ax.set_ylim(-1, 3)
ax.set_xlabel(r"$x_0$", fontsize=18)
ax.set_ylabel(r"$x_1$", fontsize=18)
plt.colorbar(c, ax=ax)
plt.show()
