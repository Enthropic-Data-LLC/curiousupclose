# The number i tried to get real.: https://curiousupclose.com/imaginary
z = 1
for turn in range(4):
    z = z * 1j
    print(turn + 1, z.real + 0, z.imag + 0)
