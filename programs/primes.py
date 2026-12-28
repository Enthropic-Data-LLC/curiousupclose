# Prime Numbers: https://curiousupclose.com/primes
# A function is a little machine you
# can use again.
def prime(n):
    # % gives the remainder. If no
    # smaller number divides n
    # evenly, n is prime.
    return all(n % d for d in range(2, n))

# Twin primes are two primes that are
# 2 apart, like 11 and 13.
twins = [p for p in range(3, 99)
         if prime(p) and prime(p + 2)]

# How many pairs are there below 100?
print(len(twins), "pairs")

# Show the first number of the first
# 4 pairs.
print(twins[:4])
