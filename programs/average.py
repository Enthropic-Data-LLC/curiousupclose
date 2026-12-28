# The average family has 1.9 kids.: https://curiousupclose.com/average
from statistics import mean, median

# Four people with ordinary pay, and
# one with a giant paycheck.
pay = [30, 32, 35, 38, 1000]   # thousands

# mean adds them up and shares
# equally. median is the one in the
# middle. Which one describes most
# people here?
print(mean(pay), median(pay))
