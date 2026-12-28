# The Wedge: https://curiousupclose.com/wedge
# Each wedge: its name, how long it
# is, and how thick it is at the
# back.
for name, length, thick in [("axe", 18, 3),
        ("nail tip", 6, 3), ("knife", 20, 1)]:
    # Long and thin beats short and
    # fat. That is why a sharp knife
    # cuts so well. (Friction isn't
    # counted.)
    print(name, length / thick)
