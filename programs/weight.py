# Force, Mass and Weight: https://curiousupclose.com/weight
backpack = 10   # kg

# g is how hard each world pulls, in
# newtons on every kilogram.
for place, g in [("Moon", 1.62), ("Mars", 3.7),
        ("Earth", 9.8), ("Jupiter", 24.8)]:
    # Weight = mass x gravity. The
    # backpack never changes. Only
    # the pull on it does.
    print(place, round(backpack * g), "N")
