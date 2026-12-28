# Infinity threw a party, and every room was full.: https://curiousupclose.com/infinity
# The first 5 rooms of a hotel that
# never ends. Every room is full.
guests = [1, 2, 3, 4, 5]

# One new guest arrives, so everybody
# moves up one room. Room 1 is free!
print([g + 1 for g in guests])

# Endless new guests arrive, so
# everybody moves to double their
# room number. Now all the odd rooms
# are free.
print([g * 2 for g in guests])
