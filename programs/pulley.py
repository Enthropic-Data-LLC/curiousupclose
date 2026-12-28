# The Pulley: https://curiousupclose.com/pulley
load = 100   # newtons, lifted 1 meter
for ropes in (1, 2, 4, 6):
    pull = load / ropes
    print(ropes, round(pull, 1), "N")
