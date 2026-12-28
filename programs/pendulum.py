# Pendulums: https://curiousupclose.com/pendulum
from math import pi, radians, sin, sqrt

# The length of the string, in
# meters.
for L in (0.25, 1, 4):
    # The time for one swing over and
    # back, in seconds. Make it 4
    # times as long and it takes only
    # twice the time.
    print(L, round(2 * pi * sqrt(L / 9.8), 1))

# A Foucault pendulum seems to turn
# as Earth spins. How fast depends on
# how far you are from the equator.
turn = 15 * sin(radians(48.9))   # Paris
print(round(turn, 1), "degrees/hour")
