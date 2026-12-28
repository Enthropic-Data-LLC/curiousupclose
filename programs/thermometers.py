# How Thermometers Work: https://curiousupclose.com/thermometers
from math import exp
for c in (0, 25, 37, 100):
    warm = 1 / (c + 273.15) - 1 / 298.15
    ohms = 10_000 * exp(3950 * warm)
    print(c, "C", round(ohms), "ohms")
