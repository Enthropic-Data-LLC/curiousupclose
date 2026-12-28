# How Recorded Sound Works: https://curiousupclose.com/sound
# A CD measures the sound wave 44,100
# times a second, once for each ear.
per_second = 44_100 * 2    # left and right
size = 2                   # bytes each

# Bytes in a second x 60 seconds x 74
# minutes.
album = per_second * size * 60 * 74

# 1e6 is a million.
print(round(album / 1e6), "million bytes")
