# How Light Bulbs Work: https://curiousupclose.com/light-bulbs
light = 800          # lumens, a common bulb

# How much light each kind makes from
# one watt of power. These are
# typical numbers.
for name, per_watt in (("bulb", 16),
                       ("tube", 70), ("LED", 100)):
    # The same light, but very
    # different power. The old bulb
    # turns most of its power into
    # heat.
    print(name, round(light / per_watt), "W")
