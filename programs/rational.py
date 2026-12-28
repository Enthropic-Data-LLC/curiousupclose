# I told π to be rational.: https://curiousupclose.com/rational
from math import pi

# Two famous fractions that come
# close to pi.
for top, bottom in (22, 7), (355, 113):
    # How far off is each one?
    gap = abs(top / bottom - pi)

    # .7f shows 7 decimal places. The
    # gap is small, but it's never
    # zero. No fraction equals pi.
    print(top, bottom, f"{gap:.7f}")
