# Adding 1 to n: https://curiousupclose.com/sums
# Add every whole number from 1 to n.
n = 1000

# The slow way: add them one at a
# time. range stops just before its
# last number, so we use n + 1.
slow = sum(range(1, n + 1))   # 1,000 steps

# The fast way: pair the first with
# the last, the second with the next
# to last, and so on. Every pair has
# the same sum.
fast = n * (n + 1) // 2       # 1 step

# Both ways agree.
print(slow, fast)
