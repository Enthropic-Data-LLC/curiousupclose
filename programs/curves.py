# The Curves of Chance: https://curiousupclose.com/curves
from math import comb
for heads in range(2, 9):
    print(heads, "#" * round(comb(10, heads) / 40))
