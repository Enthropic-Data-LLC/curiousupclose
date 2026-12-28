# A Map of the Moon: https://curiousupclose.com/moon-landings
from math import sin, cos, acos, radians
sites = {11: (0.67, 23.47), 12: (-3.01, -23.42),
         17: (20.19, 30.77)}    # latitude, longitude
def km(a, b):
    p, q = map(radians, sites[a])
    s, t = map(radians, sites[b])
    turn = sin(p)*sin(s) + cos(p)*cos(s)*cos(q - t)
    return round(1737.4 * acos(turn))    # Moon's radius
print("11 to 12:", km(11, 12), "km")
print("11 to 17:", km(11, 17), "km")
