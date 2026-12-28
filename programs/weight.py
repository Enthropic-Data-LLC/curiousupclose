# Force, Mass and Weight: https://curiousupclose.com/weight
backpack = 10   # kg
for place, g in [("Moon", 1.62), ("Mars", 3.7),
        ("Earth", 9.8), ("Jupiter", 24.8)]:
    print(place, round(backpack * g), "N")
