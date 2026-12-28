# Solving with Matrices: https://curiousupclose.com/matrices
a, b, c, d = 2, 1, 1, 3
p, q = 8, 9
det = a*d - b*c
x = (p*d - b*q) / det
y = (a*q - c*p) / det
print("det =", det)
print("x =", x)
print("y =", y)
