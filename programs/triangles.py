# Name That Triangle: https://curiousupclose.com/triangles
# A list of names. Counting starts at
# 0, so the empty one is never used.
names = ["", "equilateral", "isosceles", "scalene"]
def name(a, b, c):
    # Curly brackets make a set, and
    # a set drops repeats. So 5, 5, 5
    # becomes just one number. Then
    # len counts what's left.
    return names[len({a, b, c})]

# Test three triangles.
for sides in (5, 5, 5), (5, 5, 8), (3, 4, 5):
    # The star unpacks the three
    # sides, one for each of a, b and
    # c.
    print(name(*sides))
