from common_imports import *
"""
Newton's method for root finding using the formula
x_k+1 = x_k - f(x_k)/f`(x_k)
"""
tol = 0.01
xk = 2  # starting point
s_x = sympy.symbols("x") 
s_f = sympy.exp(s_x) - 2 # symbolic function

f = lambda x: sympy.lambdify(s_x, s_f, 'numpy')(x) # f(x)
fp = lambda x: sympy.lambdify(s_x, sympy.diff(s_f, s_x), 'numpy')(x) # f`(x)

x = np.linspace(-1, 2.1, 1000)

fig, ax = plt.subplots(1, 1, figsize=(12, 4))
ax.plot(x, f(x))
ax.axhline(0, ls=':', color='k')

# iterate Newton's method until convergence.
n = 0
while f(xk) > tol:
    xk_new = xk - f(xk) / fp(xk)
    ax.plot([xk, xk], [0, f(xk)], color='k', ls=':')
    ax.plot(xk, f(xk), 'ko')
    ax.text(xk, -.5, r'$x_%d$' %n, ha='center')
    ax.plot([xk, xk_new], [f(xk), 0], 'k-')

    xk = xk_new
    n += 1
ax.plot(xk, f(xk), r"*", markersize=15)
ax.annotate("Root approximately at %.3f" % xk,
            fontsize=14, family="serif",
            xy=(xk, f(xk)), xycoords='data',
            xytext=(-150, +50), textcoords='offset points',
            arrowprops=dict(arrowstyle="->",
            connectionstyle="arc3, rad=-.5"))
ax.set_title("Newtown's method")
ax.set_xticks([-1, 0, 1, 2])
