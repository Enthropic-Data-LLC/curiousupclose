# Why Seat Belts Work: https://curiousupclose.com/seat-belts
kg, speed = 60, 14    # a person at 50 km/h
for meters in (0.05, 0.5):
    force = kg * speed ** 2 / (2 * meters)
    print(meters, "m:", round(force), "N")
