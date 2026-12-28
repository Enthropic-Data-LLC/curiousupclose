# Voyager: The Grand Tour: https://curiousupclose.com/voyager
# How far away each spacecraft will
# be on the 50th anniversary.
miles = {"Voyager 1": 16_247_000_000,
         "Voyager 2": 13_595_000_000}   # from Earth, Aug 20, 2027

# The speed of light. Radio signals
# go this fast too.
light = 186_282      # miles per second
car = 70             # miles per hour

# Take each name with its distance.
for name, m in miles.items():
    # Miles / miles per second =
    # seconds. Then / 3600 makes
    # hours.
    hours = m / light / 3600

    # Hours / 24 = days. Then /
    # 365.25 makes years.
    years = m / car / 24 / 365.25
    print(name, round(hours, 1), "light-hours,",
          round(years), "years by car")
