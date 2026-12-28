# Why did the chicken cross the Möbius strip?: https://curiousupclose.com/mobius
# Twist a strip of paper this many
# half turns, then tape the ends
# together.
for half_twists in range(5):
    # % 2 is 1 for odd numbers. An
    # odd number of half twists
    # leaves only one side!
    sides = 1 if half_twists % 2 else 2
    print(half_twists, "twists:", sides)
