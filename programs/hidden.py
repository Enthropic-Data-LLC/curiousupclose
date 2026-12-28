# Hidden Right Triangles: https://curiousupclose.com/hidden
# Borrow two ready-made tools:
# distance and square root.
from math import dist, sqrt

# A TV 48 inches wide and 27 inches
# tall. ** 2 means squared. The
# screen's diagonal is the long side
# of a right triangle.
print("TV", round(sqrt(48**2 + 27**2), 1))

# The longest stick that fits in a 3
# by 4 by 12 box. The theorem works
# in 3D too.
print("box", sqrt(3**2 + 4**2 + 12**2))

# The distance between two points on
# a graph. Inside, dist uses the same
# theorem.
print("points", dist((1, 1), (5, 4)))
