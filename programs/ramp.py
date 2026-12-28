# The Ramp: https://curiousupclose.com/ramp
load, height = 300, 1      # newtons, meters

# Try longer and longer ramps.
for length in (1, 2, 3, 6, 12):
    # The same work, spread over a
    # longer path.
    push = load * height / length

    # Friction isn't counted here. A
    # real ramp takes more push.
    print(length, "m:", round(push), "N")
