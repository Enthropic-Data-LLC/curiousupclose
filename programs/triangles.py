# Name That Triangle: https://curiousupclose.com/triangles
names = ["", "equilateral", "isosceles", "scalene"]
def name(a, b, c):
    return names[len({a, b, c})]
for sides in (5, 5, 5), (5, 5, 8), (3, 4, 5):
    print(name(*sides))
