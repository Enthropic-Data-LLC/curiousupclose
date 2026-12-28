# Pi vs. Tau: The Fight: https://curiousupclose.com/tau
# Python knows both numbers. Tau is
# about 6.28.
from math import pi, tau

# Try a quarter turn, a half turn,
# three quarters and a full turn.
for part in (1/4, 1/2, 3/4, 1):
    # With tau, a quarter turn is
    # just a quarter of tau.
    print(part, "turn =", round(part * tau, 2))

# Is tau the same as two pi? Python
# answers True or False.
print("same circle?", tau == 2 * pi)
