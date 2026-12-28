# Infinitely many mathematicians walk into a juice bar.: https://curiousupclose.com/limits
# The first person orders 1 glass.
total, order = 0, 1

# 20 people order, one after another.
for person in range(1, 21):
    # Add this order to the total.
    total += order

    # The next person orders half as
    # much.
    order /= 2

    # Print only some of the lines.
    if person in (1, 2, 3, 10, 20):
        # The total gets closer and
        # closer to 2, but never goes
        # past it.
        print(person, round(total, 6))
