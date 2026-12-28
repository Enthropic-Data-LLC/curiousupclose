# The Six Simple Machines: https://curiousupclose.com/machines
# Lifting this load straight up takes
# 300 newtons.
load = 300            # newtons, lifted 1 meter

# How many times easier should the
# machine make it?
for times in (1, 2, 3, 10):
    # The push gets smaller...
    push = load / times

    # ...but the distance gets longer
    # by the same amount. You never
    # get free work.
    print(round(push), "N for", times, "m")
