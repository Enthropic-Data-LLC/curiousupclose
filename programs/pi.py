# What Is Pi?: https://curiousupclose.com/pi
lo, hi = 3, 2 * 3**0.5   # inside, outside
for n in (12, 24, 48, 96):   # sides
    hi = 2 * lo * hi / (lo + hi)
    lo = (lo * hi)**0.5
    print(n, round(lo, 4), round(hi, 4))
