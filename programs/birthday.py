# The Birthday Surprise: https://curiousupclose.com/birthday
# Start at 1, which means a 100%
# chance that everyone's birthday is
# different.
different = 1

# People walk in one at a time.
for people in range(1, 51):
    # Each new person has to miss
    # every birthday already taken.
    different *= (366 - people) / 365

    # Print only a few group sizes.
    if people in (10, 23, 30, 40, 50):
        # The chance of a match is
        # whatever is left over. Look
        # at 23 people!
        print(people, f"{1 - different:.0%}")
