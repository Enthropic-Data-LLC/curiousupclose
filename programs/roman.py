# What do you call a number that can’t sit still?: https://curiousupclose.com/roman
# The marks from biggest to smallest.
# IX and IV need their own spots,
# because they mean "one less than".
marks = (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
for n in (14, 16, 39):
    # Start with an empty answer.
    out = ""

    # Try each mark in order.
    for size, mark in marks:
        # While this mark still fits,
        # use it again.
        while n >= size:
            # Write the mark, then
            # take its size away from
            # n.
            out += mark
            n -= size
    print(out)
