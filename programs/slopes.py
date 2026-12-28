# Slopes and Friction: https://curiousupclose.com/slopes
from math import cos, radians, sin
for angle in (20, 30, 40, 50):
    tilt = radians(angle)
    a = 9.8 * (sin(tilt) - 0.3 * cos(tilt))
    print(angle, round(a, 1))
