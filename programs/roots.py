# Why do plants hate math?: https://curiousupclose.com/roots
guess = 3
for step in range(3):
    guess = (guess + 10 / guess) / 2
    print(guess)
print(guess * guess)
