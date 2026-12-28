# Why did the obtuse angle stay frustrated?: https://curiousupclose.com/obtuse
for a, b, c in (3, 4, 5), (3, 4, 6), (4, 5, 6):
    gap = c * c - a * a - b * b
    print("right" if gap == 0 else
          "obtuse" if gap > 0 else "acute")
