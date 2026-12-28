# Zero walked into a division problem.: https://curiousupclose.com/zero
for d in (1, 0.1, 0.001, 0):
    try:
        print(8 / d)
    except ZeroDivisionError:
        print("nope")
