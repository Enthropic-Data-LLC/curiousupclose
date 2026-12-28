# Push and Push Back: https://curiousupclose.com/skaters
push = 50     # newtons, on both skaters

# Two skaters push off each other.
for name, kg in ("adult", 80), ("kid", 40):
    # The push is the same on both.
    # The lighter one speeds up more.
    print(name, push / kg)
