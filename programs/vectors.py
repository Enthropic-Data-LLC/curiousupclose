# Vectors and Arrows: https://curiousupclose.com/vectors
from math import hypot, atan2, degrees
east, north = 4, 3
print(hypot(east, north), "km")
print(round(degrees(atan2(north, east))), "degrees")
