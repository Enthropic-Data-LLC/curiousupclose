# I asked my calculator about lottery tickets.: https://curiousupclose.com/lottery
from math import comb
ways = comb(69, 5) * 26
print(f"{ways:,}")
print(f"{ways / 365:,.0f} years")
