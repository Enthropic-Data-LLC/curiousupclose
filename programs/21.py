# The Math of 21: https://curiousupclose.com/21
ranks = list(range(1, 10)) + [10] * 4
for total in (12, 14, 16, 18, 20):
    over = sum(total + r > 21 for r in ranks)
    print(total, f"goes over {over / 13:.0%}")
