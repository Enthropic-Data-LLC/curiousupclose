# Why did the obtuse angle stay frustrated?: https://curiousupclose.com/obtuse
# Three triangles, with the longest
# side last.
for a, b, c in (3, 4, 5), (3, 4, 6), (4, 5, 6):
    # Compare the longest side
    # squared with the other two
    # squared and added.
    gap = c * c - a * a - b * b

    # Zero is a perfect right angle.
    # More than zero means the angle
    # opened wider.
    print("right" if gap == 0 else
          "obtuse" if gap > 0 else "acute")
