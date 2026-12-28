# Adding 1 to n: https://curiousupclose.com/sums
n = 1000
slow = sum(range(1, n + 1))   # 1,000 steps
fast = n * (n + 1) // 2       # 1 step
print(slow, fast)
