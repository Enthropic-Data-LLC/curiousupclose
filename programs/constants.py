# Famous Constants: https://curiousupclose.com/constants
c = 299_792_458          # meters per second
trips = {"around Earth": 4.0e7, "to the Moon": 3.84e8,
         "to the Sun": 1.496e11}
for name, m in trips.items():
    print(round(m / c, 2), "s")
