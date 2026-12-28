# All Three in a Rocket: https://curiousupclose.com/rocket
# e6 means "times a million".
thrust, mass = 34.5e6, 2.9e6   # N and kg

# Look at the launch, then 1 minute
# later, then 2 minutes later.
for t in (0, 60, 120):         # seconds
    # The rocket burns 13,000 kg
    # every second, so it keeps
    # getting lighter.
    m = mass - 13_000 * t      # fuel burned

    # Force / mass, minus gravity's
    # pull. Lighter rocket, faster
    # speed-up.
    print(t, round(thrust / m - 9.8, 1))
