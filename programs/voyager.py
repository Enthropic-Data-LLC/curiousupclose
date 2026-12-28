# Voyager: The Grand Tour: https://curiousupclose.com/voyager
miles = {"Voyager 1": 16_247_000_000,
         "Voyager 2": 13_595_000_000}   # from Earth, Aug 20, 2027
light = 186_282      # miles per second
car = 70             # miles per hour

for name, m in miles.items():
    hours = m / light / 3600
    years = m / car / 24 / 365.25
    print(name, round(hours, 1), "light-hours,",
          round(years), "years by car")
