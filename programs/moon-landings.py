# A Map of the Moon: https://curiousupclose.com/moon-landings
from math import sin, cos, acos, radians

# Where three Apollo missions landed:
# 11, 12 and 17. South and west are
# minus.
sites = {11: (0.67, 23.47), 12: (-3.01, -23.42),
         17: (20.19, 30.77)}    # latitude, longitude

# Type two mission numbers and get
# the distance between them.
def km(a, b):
    # Look up both places. Python
    # needs angles in radians.
    p, q = map(radians, sites[a])
    s, t = map(radians, sites[b])

    # The Moon is a ball, so use a
    # formula for distance on a ball.
    turn = sin(p)*sin(s) + cos(p)*cos(s)*cos(q - t)

    # Angle x radius = distance.
    return round(1737.4 * acos(turn))    # Moon's radius
print("11 to 12:", km(11, 12), "km")
print("11 to 17:", km(11, 17), "km")
