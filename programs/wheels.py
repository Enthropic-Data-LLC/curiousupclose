# Wheels That Counted Miles: https://curiousupclose.com/wheels
from math import pi

# Three wheels: the distance around,
# then the distance across.
for around, across in (18, 6), (12.5, 4), (176, 56):
    # Around divided by across should
    # be pi. How close did each one
    # get?
    guess = around / across

    # How far off is it, compared
    # with the real pi? abs drops any
    # minus sign.
    off = abs(guess - pi) / pi

    # .2% prints the error as a
    # percent with two decimal
    # places.
    print(round(guess, 3), f"{off:.2%}")
