# I told π to be rational.: https://curiousupclose.com/rational
from math import pi
for top, bottom in (22, 7), (355, 113):
    gap = abs(top / bottom - pi)
    print(top, bottom, f"{gap:.7f}")
