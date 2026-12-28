# Parallel lines have so much in common.: https://curiousupclose.com/parallel
# Check the lines near the start,
# farther out and very far out.
for x in (0, 10, 1000):
    # Two lines with the same slope,
    # 2. This one starts 3 higher.
    top = 2 * x + 3
    bottom = 2 * x

    # The gap never changes, so the
    # lines never meet.
    print(x, "gap:", top - bottom)
