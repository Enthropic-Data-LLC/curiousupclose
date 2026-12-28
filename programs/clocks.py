# How Clocks Work: https://curiousupclose.com/clocks
# The quartz crystal in a watch
# shakes 32,768 times a second.
beat, cuts = 32768, 0

# Keep going until only one beat is
# left.
while beat > 1:
    # Cut the beats in half. // means
    # divide and keep the whole
    # number.
    beat = beat // 2

    # Count each cut.
    cuts = cuts + 1
print(cuts, "cuts")

# One tick a second is just right for
# a second hand.
print(beat, "tick a second")
