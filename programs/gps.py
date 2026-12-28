# How We Find Our Way: https://curiousupclose.com/gps
light = 299_792            # km each second

# The satellites are about 20,180 km
# up. How long does their signal take
# to reach you?
print(round(20180 / light, 3), "s trip")

# Satellite clocks run a little fast
# compared with ours. 38e-6 means 38
# millionths.
drift = 38e-6              # seconds a day

# If nobody fixed the clocks,
# distances would drift by this much
# every day!
print(round(light * drift, 1), "km")
