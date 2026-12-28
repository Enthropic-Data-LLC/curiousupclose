# The Triple Machine: https://curiousupclose.com/triples
M = [[1, -2, 2], [2, -1, 2], [2, -2, 3]]
v = [3, 4, 5]
for step in range(4):
    v = [sum(m * n for m, n in zip(row, v))
         for row in M]
    print(v)
