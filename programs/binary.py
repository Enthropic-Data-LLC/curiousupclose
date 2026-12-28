# There are 10 kinds of people in the world.: https://curiousupclose.com/binary
for n in (2, 5, 11, 2026):
    # bin writes a number using only
    # 0 and 1. It starts with "0b",
    # and [2:] skips those two
    # characters.
    print(n, "=", bin(n)[2:])
