# Saturn: https://curiousupclose.com/saturn
from math import pi, sqrt
GM = 37.931e6    # Saturn's pull, in km and seconds
for name, r in (("inner C", 74658), ("outer A", 136780)):
    speed = sqrt(GM / r)
    hours = 2 * pi * r / speed / 3600
    print(name, round(speed, 1), "km/s,",
          round(hours, 1), "hours")
