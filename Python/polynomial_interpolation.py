from common_imports import *

# data points (1,1),(2,3),(3,5) and (4,4)
x = np.array([1, 2, 3, 4])
y = np.array([1, 3, 5, 4])

"""deg = len(x) - 1
# find the vandermond matrix for the power basis
A = P.polynomial.polyvander(x, deg)
c = la.solve(A, y) 
# create a polynomial representation for the solved coefficients
f1 = P.Polynomial(c)

# Chebyshev basis 
C = P.chebyshev.chebvander(x, deg)
k = la.solve(C, y)
f2 = P.Chebyshev(k)

xx = np.linspace(x.min(), x.max(), 100)
fig, ax = plt.subplots(1, 1, figsize=(12, 4))
ax.plot(xx, f1(xx), 'b', lw=2, label='Power basis interp.')
ax.plot(xx, f2(xx), 'r--', lw=2, label='Chebyshev basis interp.')
ax.scatter(x, y, label='data points')
ax.legend(loc=4)
ax.set_xticks(x)
ax.set_ylabel(r"$y$", fontsize=18)
ax.set_xlabel(r"$x$", fontsize=18)
#plt.show()"""

# we can use the Polynomial.fit(x, y, deg) / Chebyshev.fit

# Runge function and higher order polynomials
def runge(x):
    return 1/(1 + 25 * x**2)
def runge_interpolate(n):
    x = np.linspace(-1, 1, n+1)
    p = P.Polynomial.fit(x, runge(x), deg=n)
    return x, p

xx = np.linspace(-1, 1, 250)
fig, ax = plt.subplots(1, 1, figsize=(8, 4))
ax.plot(xx, runge(xx), 'k', lw=2, label="Runge's function")
# 13th order interpolation of the Runge function
n = 13
x, p = runge_interpolate(n)
ax.plot(x, runge(x), 'ro')
ax.plot(xx, p(xx), 'r', label="interp. order %d" %n)
# 14th order interpolation of the Runge function
n = 14
x, p = runge_interpolate(n)
ax.plot(x, runge(x), 'go')
ax.plot(xx, p(xx), 'g', label="interp. order %d" %n)

ax.legend(loc=8)
ax.set_xlim(-1.1, 1.1)
ax.set_ylim(-1, 2)
ax.set_xticks([-1, -0.5, 0, 0.5, 1])
ax.set_ylabel(r"$y$", fontsize=18)
ax.set_xlabel(r"$x$", fontsize=18)
plt.show()
