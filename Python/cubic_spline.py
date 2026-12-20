from common_imports import *

# evaluate the Runge function with cubic spline
def runge(x):
    return 1 / (1 + 25 * x**2) 
x = np.linspance(-1, 1, 11)  
y = runge(x)
f_i = interpolate.interp1d(x, y, kind=3)

xx = np.linspance(-1, 1, 100)
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(xx, runge(xx), 'k', lw=1, label="Runge's function")
ax.plot(x, y, 'ro', label='sample points')
ax.plot(xx, f_i(xx), 'r--', lw=2, label="spline order 3")
ax.legend()
ax.set_xticks([-1, 0.5, 0, 0.5, 1])
ax.set_ylabel(r"$y$", fontsize=18)
ax.set_xlabel(r"$x$", fontsize=18)
plt.show()
