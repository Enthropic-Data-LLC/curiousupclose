# The Ramp: https://curiousupclose.com/ramp
load, height = 300, 1      # newtons, meters
for length in (1, 2, 3, 6, 12):
    push = load * height / length
    print(length, "m:", round(push), "N")
