# Big and Small Prefixes: https://curiousupclose.com/prefixes
steps = ["", "kilo", "mega", "giga", "tera"]
n, k = 7_300_000_000, 0
while n >= 1000:
    n, k = n / 1000, k + 1
print(n, steps[k])
