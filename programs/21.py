# The Math of 21: https://curiousupclose.com/21
# The card values. An ace counts as 1
# here. Tens, jacks, queens and kings
# all count as 10, so there are four
# 10s.
ranks = list(range(1, 10)) + [10] * 4

# The total you're holding before you
# take a card.
for total in (12, 14, 16, 18, 20):
    # Count how many of the 13 card
    # values push you past 21.
    over = sum(total + r > 21 for r in ranks)

    # Turn the count into a percent.
    # This assumes every card value
    # is equally likely.
    print(total, f"goes over {over / 13:.0%}")
