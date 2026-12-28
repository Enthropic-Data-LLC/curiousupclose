# The Six Simple Machines: https://curiousupclose.com/machines
load = 300            # newtons, lifted 1 meter
for times in (1, 2, 3, 10):
    push = load / times
    print(round(push), "N for", times, "m")
