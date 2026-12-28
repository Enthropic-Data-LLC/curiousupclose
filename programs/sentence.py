# Read an Equation Like a Sentence: https://curiousupclose.com/sentence
a = 9.8                 # falling, no air

# t is the time in seconds.
for t in (1, 2, 3, 4):
    # The equation, turned into
    # Python: d = a x t squared / 2.
    # Only the t is squared.
    d = a * t ** 2 / 2

    # Twice the time gives four times
    # the distance.
    print(t, "s:", round(d, 1), "m")
