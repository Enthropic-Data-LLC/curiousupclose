# What Is Pi?: https://curiousupclose.com/pi
# Start with 6-sided shapes around a
# circle. The one inside gives 3,
# which is too small. The one outside
# gives about 3.46, which is too big.
lo, hi = 3, 2 * 3**0.5   # inside, outside

# Double the number of sides each
# time: 12, 24, 48, 96.
for n in (12, 24, 48, 96):   # sides
    # Shrink the outside shape's
    # number. This is a special kind
    # of average.
    hi = 2 * lo * hi / (lo + hi)

    # Grow the inside shape's number.
    # ** 0.5 means square root.
    lo = (lo * hi)**0.5

    # Pi is always trapped between
    # these two numbers.
    print(n, round(lo, 4), round(hi, 4))
