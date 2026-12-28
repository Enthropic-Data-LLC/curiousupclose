# The Moon Is Falling: https://curiousupclose.com/moon
from math import pi

# How far away the Moon is.
r = 384_400_000    # meters

# One trip around Earth: 27.32 days,
# turned into seconds.
T = 27.32 * 86_400  # seconds

# The strength of gravity everywhere
# in the universe.
G = 6.67e-11

# Speed = distance around the circle
# / time.
v = 2 * pi * r / T
print("speed", round(v), "m/s")

# How quickly the Moon's path bends
# toward Earth, in m/s2.
print("fall ", round(v*v / r, 4))

# Newton's test: the Moon is 60 times
# farther from Earth's center than
# you are, so gravity should be 60 x
# 60 times weaker. The two numbers
# match!
print("g/60²", round(9.8 / 60**2, 4))

# The Moon's motion even tells us how
# much mass Earth has.
print("Earth", f"{v*v * r / G:.1e} kg")
