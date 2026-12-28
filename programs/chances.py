# What Are the Chances?: https://curiousupclose.com/chances
from random import randint, seed
seed(7)
for rolls in (60, 600, 60000):
    dice = [randint(1, 6) for k in range(rolls)]
    print(rolls, round(dice.count(6) / rolls, 3))
