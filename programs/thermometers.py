# How Thermometers Work: https://curiousupclose.com/thermometers
# exp means e raised to a power.
from math import exp

# Temperatures in Celsius.
for c in (0, 25, 37, 100):
    # Add 273.15 to count from
    # absolute zero. Then compare
    # with 25 C (298.15), where this
    # part was measured.
    warm = 1 / (c + 273.15) - 1 / 298.15

    # This part has 10,000 ohms at 25
    # C. As it warms up, its
    # resistance drops.
    ohms = 10_000 * exp(3950 * warm)

    # A thermometer chip does this
    # backward: it measures the ohms
    # and works out the temperature.
    print(c, "C", round(ohms), "ohms")
