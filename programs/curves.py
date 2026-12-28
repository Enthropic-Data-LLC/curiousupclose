# The Curves of Chance: https://curiousupclose.com/curves
# comb counts the ways to choose
# things.
from math import comb

# Flip a coin 10 times. How many
# heads could you get? (This skips
# the rare ends.)
for heads in range(2, 9):
    # How many ways give this many
    # heads? Draw about one # for
    # every 40 ways. Tip your head to
    # the right to see the hill.
    print(heads, "#" * round(comb(10, heads) / 40))
