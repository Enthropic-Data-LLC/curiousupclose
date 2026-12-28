# Famous Constants: https://curiousupclose.com/constants
# The speed of light.
c = 299_792_458          # meters per second

# Distances in meters. 4.0e7 means 4
# followed by 7 zeros.
trips = {"around Earth": 4.0e7, "to the Moon": 3.84e8,
         "to the Sun": 1.496e11}
for name, m in trips.items():
    # Time = distance / speed.
    # Sunlight takes over 8 minutes
    # to reach you.
    print(round(m / c, 2), "s")
