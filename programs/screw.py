# The Screw: https://curiousupclose.com/screw
from math import pi
around = 2 * pi * 150   # mm
for thread in (1, 2, 4):
    print(thread, "mm:", round(around / thread))
