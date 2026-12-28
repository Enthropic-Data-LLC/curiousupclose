# What did the zero say to the eight?: https://curiousupclose.com/holes
# How many holes each digit has.
# Digits with no holes aren't listed.
holes = {"0": 1, "4": 1, "6": 1, "8": 2, "9": 1}
for n in (17, 2026, 1880):
    # Turn the number into text, look
    # at one digit at a time and add
    # up the holes. get(d, 0) means:
    # if it isn't listed, use 0.
    print(n, sum(holes.get(d, 0) for d in str(n)))
