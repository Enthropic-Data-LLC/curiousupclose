# Wheels That Counted Miles: https://curiousupclose.com/wheels
from math import pi
for around, across in (18, 6), (12.5, 4), (176, 56):
    guess = around / across
    off = abs(guess - pi) / pi
    print(round(guess, 3), f"{off:.2%}")
