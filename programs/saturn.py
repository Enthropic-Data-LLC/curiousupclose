# Saturn: https://curiousupclose.com/saturn
from math import pi, sqrt
GM = 37.931e6    # Saturn's pull, in km and seconds

# Two of Saturn's rings, and how far
# each edge is from Saturn's center,
# in km.
for name, r in (("inner C", 74658), ("outer A", 136780)):
    # The speed a bit of ring ice
    # needs to stay in orbit.
    speed = sqrt(GM / r)

    # Time = distance around the
    # circle / speed. Then / 3600
    # turns seconds into hours.
    hours = 2 * pi * r / speed / 3600

    # The inside goes faster than the
    # outside, so the rings can't be
    # one solid piece.
    print(name, round(speed, 1), "km/s,",
          round(hours, 1), "hours")
