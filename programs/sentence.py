# Read an Equation Like a Sentence: https://curiousupclose.com/sentence
a = 9.8                 # falling, no air
for t in (1, 2, 3, 4):
    d = a * t ** 2 / 2
    print(t, "s:", round(d, 1), "m")
