# Solving with Matrices: https://curiousupclose.com/matrices
# The puzzle: 2x + 1y = 8 and 1x + 3y
# = 9. These are the numbers in front
# of x and y.
a, b, c, d = 2, 1, 1, 3

# These are the answers on the right
# side.
p, q = 8, 9

# The determinant. If it were 0,
# there wouldn't be exactly one
# answer.
det = a*d - b*c

# Cramer's rule: swap the answers in
# for one column, then divide by the
# determinant.
x = (p*d - b*q) / det
y = (a*q - c*p) / det

# Check it yourself: put x and y back
# into both lines of the puzzle.
print("det =", det)
print("x =", x)
print("y =", y)
