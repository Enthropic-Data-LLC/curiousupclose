# How Scales Work: https://curiousupclose.com/scales
# Mass is how much stuff you're made
# of.
mass = 60                # kilograms

# How hard each world pulls on every
# kilogram.
pull = {"Earth": 9.8, "Moon": 1.6}
for place in pull:
    # Weight changes from place to
    # place...
    print(place, round(mass * pull[place]), "N")

# ...but mass doesn't.
print("mass still", mass)
