# Gears and the Bicycle: https://curiousupclose.com/gears
from math import pi
wheel = pi * 0.7            # meters around
for back in (40, 28, 20, 14):   # teeth
    turns = 40 / back
    print(back, round(turns * wheel, 1), "m")
