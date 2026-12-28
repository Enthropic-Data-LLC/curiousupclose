# The Voyage of the Endurance: https://curiousupclose.com/endurance
from math import sin, cos, acos, radians
stuck, left = (-76.57, -31.50), (-69.08, -51.50)
elephant, georgia = (-61.10, -54.87), (-54.15, -37.30)
def miles(a, b):       # latitude, longitude
    p, q, s, t = map(radians, a + b)
    turn = sin(p)*sin(s) + cos(p)*cos(s)*cos(q - t)
    return round(3959 * acos(turn))
print("ice moved the ship, direct", miles(stuck, left))
print("small boat, direct", miles(elephant, georgia))
