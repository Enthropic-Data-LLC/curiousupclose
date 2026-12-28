# How Scales Work: https://curiousupclose.com/scales
mass = 60                # kilograms
pull = {"Earth": 9.8, "Moon": 1.6}
for place in pull:
    print(place, round(mass * pull[place]), "N")
print("mass still", mass)
