# Why did the two 4s skip lunch?: https://curiousupclose.com/doubling
n = 4

# Double it at five meals in a row.
for meal in range(1, 6):
    # n + n is the same as 2 x n. See
    # how fast it grows!
    n = n + n
    print("meal", meal, "->", n)
