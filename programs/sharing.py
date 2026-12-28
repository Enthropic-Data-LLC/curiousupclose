# Prime numbers are terrible at sharing.: https://curiousupclose.com/sharing
for cookies in (7, 12, 13, 24):
    # Which numbers of friends can
    # share the cookies with none
    # left over?
    ways = [n for n in range(1, cookies + 1)
            if cookies % n == 0]

    # Prime numbers have only 2 ways:
    # one friend, or one cookie each.
    print(cookies, len(ways), "ways")
