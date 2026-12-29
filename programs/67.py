# Where does 6 7 show up?: https://curiousupclose.com/67
# isqrt gives the whole-number part
# of a square root, and it can handle
# giant numbers.
from math import isqrt

# Three square roots to search.
for n in (2, 3, 5):
    # Multiply by a 1 with 400 zeros
    # first. That slides 200 decimal
    # places of the root up into a
    # whole number.
    root = str(isqrt(n * 10**400))

    # find counts from 0, so the
    # digit in front of the decimal
    # point is number 0 and the first
    # decimal place is number 1.
    print(n, root.find("67"))
