# What do you call a teapot of boiling water on Mount Everest?: https://curiousupclose.com/hypotenuse
# hypot finds the longest side of a
# right triangle.
from math import hypot

# The two short sides of three
# triangles.
for a, b in (3, 4), (5, 12), (8, 15):
    # It squares both sides, adds
    # them and takes the square root.
    print(a, b, "->", hypot(a, b))
