# Seven Units Build Them All: https://curiousupclose.com/units
# One pound of force is about 4.45
# newtons.
pound_force = 4.45      # newtons

# A number without its unit is a
# mystery.
push = 100              # pounds? or newtons?

# If it was newtons all along...
print(push, "N")

# ...or if it was pounds. Mixing
# these two up helped destroy a Mars
# spacecraft in 1999.
print(push * pound_force, "N")
