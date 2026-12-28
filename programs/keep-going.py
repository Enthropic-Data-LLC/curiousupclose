# Things Keep Going: https://curiousupclose.com/keep-going
# Voyager 1 coasts at about 17 km
# every second. Turn that into km per
# day.
speed = 17 * 60 * 60 * 24    # km per day

# How far away things are, in km.
trips = {"Moon": 384_400, "Sun": 149_600_000}

# Take each name with its distance.
for name, km in trips.items():
    # Days = distance / speed. This
    # pretends you go straight there
    # and never slow down.
    print(name, round(km / speed, 1))
