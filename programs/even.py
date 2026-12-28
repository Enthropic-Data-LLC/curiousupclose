# How do you make seven even?: https://curiousupclose.com/even
for n in (6, 7, 7 + 7, 2027):
    # % 2 is what's left after making
    # pairs.
    left = n % 2

    # Nothing left over means even.
    # In Python, 0 counts as "no" and
    # 1 counts as "yes".
    print(n, "odd" if left else "even")
