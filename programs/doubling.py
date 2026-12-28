# Why did the two 4s skip lunch?: https://curiousupclose.com/doubling
n = 4
for meal in range(1, 6):
    n = n + n
    print("meal", meal, "->", n)
