# The Pythagorean Theorem: https://curiousupclose.com/pythagoras
# Try every long side c from 1 to 29.
for c in range(1, 30):
    # b and a are the two short
    # sides. Keeping a smaller than
    # b, and b smaller than c, stops
    # repeats.
    for b in range(1, c):
        for a in range(1, b):
            # The Pythagorean
            # theorem. Two equal
            # signs ask a question:
            # are these equal?
            if a*a + b*b == c*c:
                # It works, so print
                # the three sides.
                # end=" " keeps the
                # answers on one
                # line.
                print((a, b, c), end=" ")
