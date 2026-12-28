# Force and Speeding Up: https://curiousupclose.com/push
push = 3000   # newtons
rides = {"moped": 150, "car": 1500, "truck": 10000}
for name, kg in rides.items():
    print(name, push / kg)
