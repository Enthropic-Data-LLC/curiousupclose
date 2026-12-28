# Force and Speeding Up: https://curiousupclose.com/push
# The same push for everything.
push = 3000   # newtons

# How much mass each one has, in
# kilograms.
rides = {"moped": 150, "car": 1500, "truck": 10000}
for name, kg in rides.items():
    # Newton's second law: speed-up =
    # force / mass. More mass means
    # less speed-up.
    print(name, push / kg)
