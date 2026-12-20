from common_imports import *

def f(x):
    """ define a vector valued function. """
    return [x[1] - x[0]**3 - 2*x[0]**2 + 1,
            x[1] + x[0]**2 - 1]

#pprint(scipy.optimize.fsolve(f, [1, 1]))

# find the Jacobian
x, y = sympy.symbols("x, y")
f_mat = sympy.Matrix([y - x**3 - 2*x**2 + 1, y + x**2 - 1])
#pprint(f_mat.jacobian(sympy.Matrix([x, y])))

def f_jacobian(x):
    return [[-3*x[0]**2 - 4*x[0], 1], [2*x[0], 1]]

#print(scipy.optimize.fsolve(f, [1, 1], fprime=f_jacobian))
 
#=================================================
x = np.linspace(-3, 2, 5000)
y1 = x**3 + 2*x**2 - 1
y2 = -x**2 + 1

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(x, y1, 'b', lw=1.5, label=r'$y = x^3 + 2x^2 -1$')
ax.plot(x, y2, 'g', lw=1.5, label=r'$y = -x^2 + 1$')

x_guesses = [[-2, 2], [1, -1], [-2, -5]]
for x_guess in x_guesses:
    sol = scipy.optimize.fsolve(f, x_guess)
    ax.plot(sol[0], sol[1], 'r*', markersize=15)
    ax.plot(x_guess[0], x_guess[1], 'ko')
    ax.annotate("", xy=(sol[0], sol[1]), xytext=(x_guess[0],x_guess[1]),
            arrowprops=dict(arrowstyle="->", linewidth=2.5))
ax.legend(loc=0)
ax.set_xlabel(r'$x$', fontsize=18)

#=================================================
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(x, y1, 'k', lw=1.5)
ax.plot(x, y2, 'k', lw=1.5)

sol1 = scipy.optimize.fsolve(f, [-2, 2])
sol2 = scipy.optimize.fsolve(f, [1, -1])
sol3 = scipy.optimize.fsolve(f, [-2, -5])
sols = [sol1, sol2, sol3]
colors = ['r', 'b', 'g']
for idx, s in enumerate(sols):
    ax.plot(s[0], s[1], colors[idx]+'*', markersize=15)


for m in np.linspace(-4, 3, 80):
    for n in np.linspace(-15, 15, 40):
        x_guess = [m, n]
        sol = scipy.optimize.fsolve(f, x_guess)
        idx = (abs(sols - sol)**2).sum(axis=1).argmin() # measure error distance.
        ax.plot(x_guess[0], x_guess[1], colors[idx]+'.')

ax.set_xlabel(r'$x$', fontsize=18)
plt.show()
