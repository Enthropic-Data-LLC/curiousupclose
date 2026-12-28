# Falling Without Air: https://curiousupclose.com/falling
from math import sqrt

# The drop height in meters, about as
# high as a grown-up's eyes.
h = 1.6

# How hard each world pulls.
for place, g in [("Moon", 1.62), ("Mars", 3.7),
                 ("Earth", 9.8)]:
    # The time to land, in seconds.
    # Notice what's missing: the
    # weight of the thing you drop!
    print(place, round(sqrt(2 * h / g), 2))
