# What Are the Chances?: https://curiousupclose.com/chances
# randint picks a whole number by
# chance.
from random import randint, seed

# The seed makes the same "random"
# rolls every time. Change 7 to get
# different rolls.
seed(7)

# Roll 60 times, then 600, then
# 60,000.
for rolls in (60, 600, 60000):
    # Make a list of dice rolls, each
    # from 1 to 6.
    dice = [randint(1, 6) for k in range(rolls)]

    # What share were sixes? One
    # sixth is about 0.167. More
    # rolls usually land closer.
    print(rolls, round(dice.count(6) / rolls, 3))
