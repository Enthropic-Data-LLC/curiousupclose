# Big and Small Prefixes: https://curiousupclose.com/prefixes
# Each name is 1,000 times bigger
# than the one before.
steps = ["", "kilo", "mega", "giga", "tera"]

# n is the number. k counts how many
# steps we climb. The _ marks just
# make big numbers easier to read.
n, k = 7_300_000_000, 0

# Keep going until the number is
# small enough to read.
while n >= 1000:
    # Divide by 1,000 and climb one
    # step.
    n, k = n / 1000, k + 1

# Use the count to pick the right
# name.
print(n, steps[k])
