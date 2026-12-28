# What do you call a teapot of boiling water on Mount Everest?: https://curiousupclose.com/hypotenuse
from math import hypot
for a, b in (3, 4), (5, 12), (8, 15):
    print(a, b, "->", hypot(a, b))
