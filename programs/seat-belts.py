# Why Seat Belts Work: https://curiousupclose.com/seat-belts
# kg is the person's mass. The speed
# is in meters per second.
kg, speed = 60, 14    # a person at 50 km/h

# How far you travel while stopping:
# 5 cm against a hard dashboard, or
# half a meter with a belt and a car
# that crumples.
for meters in (0.05, 0.5):
    # The energy to get rid of,
    # spread over the stopping
    # distance.
    force = kg * speed ** 2 / (2 * meters)

    # Ten times the distance means
    # one tenth of the force.
    print(meters, "m:", round(force), "N")
