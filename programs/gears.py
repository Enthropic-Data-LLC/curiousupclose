# Gears and the Bicycle: https://curiousupclose.com/gears
from math import pi

# A bike wheel 0.7 meters across.
# This is how far it rolls in one
# turn.
wheel = pi * 0.7            # meters around

# The number of teeth on the back
# gear.
for back in (40, 28, 20, 14):   # teeth
    # The front gear has 40 teeth.
    # How many times does the back
    # wheel turn for each turn of the
    # pedals?
    turns = 40 / back

    # How far one turn of the pedals
    # takes you.
    print(back, round(turns * wheel, 1), "m")
