# Falling Without Air: https://curiousupclose.com/falling
from math import sqrt
h = 1.6
for place, g in [("Moon", 1.62), ("Mars", 3.7),
                 ("Earth", 9.8)]:
    print(place, round(sqrt(2 * h / g), 2))
