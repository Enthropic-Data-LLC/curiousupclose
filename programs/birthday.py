# The Birthday Surprise: https://curiousupclose.com/birthday
different = 1
for people in range(1, 51):
    different *= (366 - people) / 365
    if people in (10, 23, 30, 40, 50):
        print(people, f"{1 - different:.0%}")
