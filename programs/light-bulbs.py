# How Light Bulbs Work: https://curiousupclose.com/light-bulbs
light = 800          # lumens, a common bulb
for name, per_watt in (("bulb", 16),
                       ("tube", 70), ("LED", 100)):
    print(name, round(light / per_watt), "W")
