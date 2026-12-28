# What did the zero say to the eight?: https://curiousupclose.com/holes
holes = {"0": 1, "4": 1, "6": 1, "8": 2, "9": 1}
for n in (17, 2026, 1880):
    print(n, sum(holes.get(d, 0) for d in str(n)))
