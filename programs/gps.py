# How We Find Our Way: https://curiousupclose.com/gps
light = 299_792            # km each second
print(round(20180 / light, 3), "s trip")
drift = 38e-6              # seconds a day
print(round(light * drift, 1), "km")
