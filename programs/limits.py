# Infinitely many mathematicians walk into a juice bar.: https://curiousupclose.com/limits
total, order = 0, 1
for person in range(1, 21):
    total += order
    order /= 2
    if person in (1, 2, 3, 10, 20):
        print(person, round(total, 6))
