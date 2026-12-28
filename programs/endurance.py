# The Voyage of the Endurance: https://curiousupclose.com/endurance
from math import sin, cos, acos, radians

# Latitude and longitude. South and
# west are minus. First: where the
# ship got stuck, and where it was
# when the crew left it.
stuck, left = (-76.57, -31.50), (-69.08, -51.50)

# Elephant Island, and where the
# small boat landed on South Georgia.
elephant, georgia = (-61.10, -54.87), (-54.15, -37.30)
def miles(a, b):       # latitude, longitude
    # Python needs angles in radians,
    # not degrees.
    p, q, s, t = map(radians, a + b)

    # Earth is a ball, so use a
    # formula for distance on a ball.
    # This part finds how far apart
    # the places are as an angle.
    turn = sin(p)*sin(s) + cos(p)*cos(s)*cos(q - t)

    # 3959 is Earth's radius in
    # miles. Angle x radius =
    # distance.
    return round(3959 * acos(turn))

# These are straight-line distances.
# The real trips wandered and were
# longer.
print("ice moved the ship, direct", miles(stuck, left))
print("small boat, direct", miles(elephant, georgia))
