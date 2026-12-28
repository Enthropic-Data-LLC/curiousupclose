# The Clacking Desk Toy: https://curiousupclose.com/clacker
# Five balls. 1 means moving and 0
# means still.
balls = [1, 0, 0, 0, 0]
print(balls)

# Pass the motion along, one ball at
# a time.
for k in range(4):
    # This ball stops, and the next
    # one gets its motion. In a real
    # toy it happens too fast to see.
    balls[k], balls[k + 1] = 0, balls[k]
    print(balls)
