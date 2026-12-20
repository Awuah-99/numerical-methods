from common_imports import *

beta = (0.25, 0.75, 0.5)
def f(x, b0, b1, b2):
    return b0 + b1 *np.exp(-b2 * x**2)

xdata = np.linspace(0, 5, 50)
y = f(xdata, *beta)

# Observations with normal randomness
ydata = y + 0.05*np.random.randn(len(xdata))

# define the residual function
def g(beta):
    return ydata - f(xdata, *beta)

# solve
beta_start = (1, 1, 1)
beta_opt, beta_cov = scipy.optimize.leastsq(g, beta_start)

# Plot
fig, ax = plt.subplots()
ax.scatter(xdata, ydata, label='samples')
ax.plot(xdata, y, 'r', lw=2, label='true model')
ax.plot(xdata, f(xdata, *beta_opt), 'b', lw=2, label='fitted model')
ax.set_xlim(0, 5)
ax.set_xlabel(r"$x$", fontsize=18)
ax.set_ylabel(r"$f(x, \beta)$", fontsize=18)
ax.legend()
plt.show()
