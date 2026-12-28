# What’s the loudest volcano in math class?: https://curiousupclose.com/sohcahtoa
from math import atan2, degrees, sin, cos, tan

# A 3-4-5 triangle. The side across
# from the angle is 3, and the side
# next to it is 4.
angle = atan2(3, 4)

# Python measures angles in radians,
# so change to degrees for people.
print(round(degrees(angle), 1), "degrees")

# Use all three functions on the same
# angle.
for f in (sin, cos, tan):
    # sin = 3/5, cos = 4/5 and tan =
    # 3/4.
    print(f.__name__, round(f(angle), 2))
