# The number i tried to get real.: https://curiousupclose.com/imaginary
# Start at 1 on the number line.
z = 1

# Multiply by i four times.
for turn in range(4):
    # Python writes i as 1j. Each
    # time is a quarter turn!
    z = z * 1j

    # The two numbers say how far
    # right and how far up. After 4
    # turns, you're back at 1.
    print(turn + 1, z.real + 0, z.imag + 0)
