# The Moon Is Falling: https://curiousupclose.com/moon
from math import pi
r = 384_400_000    # meters
T = 27.32 * 86_400  # seconds
G = 6.67e-11
v = 2 * pi * r / T
print("speed", round(v), "m/s")
print("fall ", round(v*v / r, 4))
print("g/60²", round(9.8 / 60**2, 4))
print("Earth", f"{v*v * r / G:.1e} kg")
