# All Three in a Rocket: https://curiousupclose.com/rocket
thrust, mass = 34.5e6, 2.9e6   # N and kg
for t in (0, 60, 120):         # seconds
    m = mass - 13_000 * t      # fuel burned
    print(t, round(thrust / m - 9.8, 1))
