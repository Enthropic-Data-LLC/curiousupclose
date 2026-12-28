# Pi vs. Tau: The Fight: https://curiousupclose.com/tau
from math import pi, tau
for part in (1/4, 1/2, 3/4, 1):
    print(part, "turn =", round(part * tau, 2))
print("same circle?", tau == 2 * pi)
