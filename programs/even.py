# How do you make seven even?: https://curiousupclose.com/even
for n in (6, 7, 7 + 7, 2027):
    left = n % 2
    print(n, "odd" if left else "even")
