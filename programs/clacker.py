# The Clacking Desk Toy: https://curiousupclose.com/clacker
balls = [1, 0, 0, 0, 0]
print(balls)
for k in range(4):
    balls[k], balls[k + 1] = 0, balls[k]
    print(balls)
