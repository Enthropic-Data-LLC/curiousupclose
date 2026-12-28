# Pendulums: https://curiousupclose.com/pendulum
from math import pi, radians, sin, sqrt
for L in (0.25, 1, 4):
    print(L, round(2 * pi * sqrt(L / 9.8), 1))
turn = 15 * sin(radians(48.9))   # Paris
print(round(turn, 1), "degrees/hour")
