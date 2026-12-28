# Vectors and Arrows: https://curiousupclose.com/vectors
from math import hypot, atan2, degrees

# Walk 4 km east, then 3 km north.
east, north = 4, 3

# How far are you from the start, in
# a straight line? It's a 3-4-5
# triangle!
print(hypot(east, north), "km")

# Which way did you go? The angle is
# measured up from east.
print(round(degrees(atan2(north, east))), "degrees")
