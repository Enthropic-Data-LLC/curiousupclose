# Slopes and Friction: https://curiousupclose.com/slopes
# Tools for working with angles.
from math import cos, radians, sin

# Try slopes from gentle to steep, in
# degrees.
for angle in (20, 30, 40, 50):
    # Python measures angles in
    # radians, so change the units
    # first.
    tilt = radians(angle)

    # Gravity pulls it down the slope
    # (sin). Friction holds it back
    # (0.3 x cos).
    a = 9.8 * (sin(tilt) - 0.3 * cos(tilt))

    # The speed-up in m/s2. A bigger
    # number means a faster slide.
    print(angle, round(a, 1))
