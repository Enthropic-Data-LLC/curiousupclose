# Zero walked into a division problem.: https://curiousupclose.com/zero
# Divide by smaller and smaller
# numbers.
for d in (1, 0.1, 0.001, 0):
    # "try" means: this might go
    # wrong, so be ready.
    try:
        # The answers get huge...
        print(8 / d)

    # ...but dividing by zero has no
    # answer at all. Python stops,
    # and we catch it here.
    except ZeroDivisionError:
        print("nope")
