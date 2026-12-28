# Orbits and Parking Spots: https://curiousupclose.com/orbits
from math import pi, sqrt
GM = 3.986e14          # Earth's gravity

# Distance from Earth's CENTER:
# Earth's radius plus the height of
# the orbit, in meters.
r = 6_371_000 + 420_000   # Space Station

# The speed that makes it fall around
# Earth without getting closer.
v = sqrt(GM / r)

# Time = distance around the circle /
# speed.
trip = 2 * pi * r / v

# Divide by 1000 to turn meters into
# kilometers.
print(round(v / 1000, 1), "km/s")
print(round(trip / 60), "minutes")
