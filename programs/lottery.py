# I asked my calculator about lottery tickets.: https://curiousupclose.com/lottery
# comb counts the ways to choose
# things.
from math import comb

# Choose 5 numbers out of 69, then 1
# special ball out of 26.
ways = comb(69, 5) * 26

# The comma makes big numbers easier
# to read.
print(f"{ways:,}")

# If you tried a different ticket
# every day, this is how long it
# would take to try them all.
print(f"{ways / 365:,.0f} years")
