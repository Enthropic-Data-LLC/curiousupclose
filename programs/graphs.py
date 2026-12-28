# Graphs That Tell a Story: https://curiousupclose.com/graphs
# Where a walker is at the end of
# each hour, in km from home.
walk = [0, 2, 4, 4, 4, 7, 10]     # km each hour

# Look at the 6 hours, one at a time.
for h in range(6):
    # How far did they go in this
    # hour? One # for each km. No #
    # at all means they rested.
    print("#" * (walk[h + 1] - walk[h]) or "rest")
