# How Recorded Sound Works: https://curiousupclose.com/sound
per_second = 44_100 * 2    # left and right
size = 2                   # bytes each
album = per_second * size * 60 * 74
print(round(album / 1e6), "million bytes")
