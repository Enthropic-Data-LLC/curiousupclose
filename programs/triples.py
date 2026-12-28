# The Triple Machine: https://curiousupclose.com/triples
# A grid of numbers, called a matrix.
# This one turns a right triangle
# into a new right triangle.
M = [[1, -2, 2], [2, -1, 2], [2, -2, 3]]

# Start with the famous 3-4-5
# triangle.
v = [3, 4, 5]

# Go around 4 times. Each new
# triangle is made from the last one.
for step in range(4):
    # Multiply each row of the grid
    # by the three sides, then add.
    # That is matrix multiplication.
    v = [sum(m * n for m, n in zip(row, v))
         for row in M]

    # Pick any line and test it: do
    # the first two squares add up to
    # the third?
    print(v)
