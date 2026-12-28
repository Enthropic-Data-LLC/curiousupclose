# Things Keep Going: https://curiousupclose.com/keep-going
speed = 17 * 60 * 60 * 24    # km per day
trips = {"Moon": 384_400, "Sun": 149_600_000}
for name, km in trips.items():
    print(name, round(km / speed, 1))
