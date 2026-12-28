# Prime numbers are terrible at sharing.: https://curiousupclose.com/sharing
for cookies in (7, 12, 13, 24):
    ways = [n for n in range(1, cookies + 1)
            if cookies % n == 0]
    print(cookies, len(ways), "ways")
