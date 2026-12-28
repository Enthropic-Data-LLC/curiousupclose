# Why was 6 afraid of 7?: https://curiousupclose.com/perfect
# Test every number up to 8,999. This
# one takes the computer a moment.
for n in range(2, 9000):
    # Find all the smaller numbers
    # that divide n evenly.
    parts = [d for d in range(1, n) if n % d == 0]

    # If they add up to n itself, the
    # number is "perfect".
    if sum(parts) == n:
        print(n)
