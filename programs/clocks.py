# How Clocks Work: https://curiousupclose.com/clocks
beat, cuts = 32768, 0
while beat > 1:
    beat = beat // 2
    cuts = cuts + 1
print(cuts, "cuts")
print(beat, "tick a second")
