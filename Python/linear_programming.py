from common_imports import *

c = np.array([-1.0, 2.0, -3.0])
A = np.array([[1.0, 1.0, 0.0],
              [-1.0, 3.0, 0.0],
              [0.0, -1.0, 1.0]])
b = np.array([1.0, 2.0, 3.0])
A_ = cvxopt.matrix(A)
b_ = cvxopt.matrix(b)
c_ = cvxopt.matrix(c)

sol = cvxopt.solvers.lp(c_, A_, b_)
x = np.array(sol['x'])
