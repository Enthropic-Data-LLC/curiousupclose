# Why was 6 afraid of 7?: https://curiousupclose.com/perfect
for n in range(2, 9000):
    parts = [d for d in range(1, n) if n % d == 0]
    if sum(parts) == n:
        print(n)
