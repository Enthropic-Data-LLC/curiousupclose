# What’s the loudest volcano in math class?: https://curiousupclose.com/sohcahtoa
from math import atan2, degrees, sin, cos, tan
angle = atan2(3, 4)
print(round(degrees(angle), 1), "degrees")
for f in (sin, cos, tan):
    print(f.__name__, round(f(angle), 2))
