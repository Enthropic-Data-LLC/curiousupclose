# The Lever: https://curiousupclose.com/lever
# Could you lift Earth with a long
# enough lever? 5.97e24 means 5.97
# with the decimal point moved 24
# places.
earth, you = 5.97e24, 60     # kilograms

# How many times your mass is Earth's
# mass?
ratio = earth / you

# The distance light travels in a
# year.
light_year = 9.46e15         # meters

# To raise Earth by 1 millimeter
# (0.001 meter), your end must move
# this many light-years!
print(f"{ratio * 0.001 / light_year:,.0f}")
