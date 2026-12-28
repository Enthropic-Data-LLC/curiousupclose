# The Pulley: https://curiousupclose.com/pulley
load = 100   # newtons, lifted 1 meter

# Count only the ropes that hold up
# the load.
for ropes in (1, 2, 4, 6):
    # The ropes share the load
    # equally.
    pull = load / ropes

    # Real pulleys need a bit more
    # pull because of friction.
    print(ropes, round(pull, 1), "N")
