# The Wheel and Axle: https://curiousupclose.com/wheel-axle
tools = [("knob", 28, 4), ("faucet", 20, 5),
         ("winch", 200, 20)]   # mm
for name, wheel, axle in tools:
    print(name, wheel / axle)
