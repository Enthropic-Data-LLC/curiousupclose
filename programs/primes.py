# Prime Numbers: https://curiousupclose.com/primes
def prime(n):
    return all(n % d for d in range(2, n))
twins = [p for p in range(3, 99)
         if prime(p) and prime(p + 2)]
print(len(twins), "pairs")
print(twins[:4])
