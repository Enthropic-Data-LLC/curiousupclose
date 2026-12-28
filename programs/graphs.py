# Graphs That Tell a Story: https://curiousupclose.com/graphs
walk = [0, 2, 4, 4, 4, 7, 10]     # km each hour
for h in range(6):
    print("#" * (walk[h + 1] - walk[h]) or "rest")
