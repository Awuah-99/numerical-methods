from common_imports import*

# compute eigenvalues and eigenvectors with symbolic elements
eps, delta = sympy.symbols("epsilon, Delta")
H = sympy.Matrix([[eps, delta], [delta, -eps]])

# return value of eigenvals is a dictionary with multiplicity as values
H.eigenvals()
# eigenvects returns a tuple containing an eigenvalue, multiplicity and a list of vectors.
(eval1, _, evec1), (eval2, _, evec2) = H.eigenvects()
# verify that the two eigenvectors are orthogonal.
#dot_product = sympy.simplify(evec1[0].T * evec2[0])
dot_product = sympy.simplify(evec1[0].dot(evec2[0]))
print(dot_product)




