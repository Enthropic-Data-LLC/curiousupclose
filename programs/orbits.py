# Orbits and Parking Spots: https://curiousupclose.com/orbits
from math import pi, sqrt
GM = 3.986e14          # Earth's gravity
r = 6_371_000 + 420_000   # Space Station
v = sqrt(GM / r)
trip = 2 * pi * r / v
print(round(v / 1000, 1), "km/s")
print(round(trip / 60), "minutes")
