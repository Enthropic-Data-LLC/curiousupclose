# Why do plants hate math?: https://curiousupclose.com/roots
# We want the square root of 10.
# Start with a guess.
guess = 3
for step in range(3):
    # If the guess is too small, 10 /
    # guess is too big. The answer is
    # between them, so take the
    # middle.
    guess = (guess + 10 / guess) / 2

    # Watch how quickly it settles
    # down.
    print(guess)

# Check it: the guess times itself
# should be very close to 10.
print(guess * guess)
