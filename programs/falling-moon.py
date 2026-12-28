# Newton and His Rivals: https://curiousupclose.com/falling-moon
# The Moon is about 60 times farther
# from Earth's center than you are.
moon = 60     # Earth radii away

# Gravity gets weaker with the square
# of the distance.
fall = 9.8 / moon ** 2
print(round(fall, 4), "m/s2")

# How far the Moon falls toward Earth
# in one minute (60 seconds).
print(round(fall / 2 * 60 ** 2, 1), "m")
