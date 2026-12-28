# The Screw: https://curiousupclose.com/screw
from math import pi

# Your hand moves in a circle, 150 mm
# from the center.
around = 2 * pi * 150   # mm

# How far apart the threads are, in
# mm.
for thread in (1, 2, 4):
    # How many times the screw
    # multiplies your push, before
    # friction. In real life friction
    # takes a big share.
    print(thread, "mm:", round(around / thread))
