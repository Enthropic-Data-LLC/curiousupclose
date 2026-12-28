# How Batteries Work: https://curiousupclose.com/batteries
cell = 2.1            # volts, one lead-acid cell

# A car battery is 6 cells in a row.
# In a row, the volts add up.
print("car", round(6 * cell, 1), "V")

# Four AA batteries of 1.5 volts
# each.
print("four AA", 4 * 1.5, "V")
