# The Wheel and Axle: https://curiousupclose.com/wheel-axle
# Each tool: its name, how wide the
# wheel is, and how wide the axle is.
tools = [("knob", 28, 4), ("faucet", 20, 5),
         ("winch", 200, 20)]   # mm
for name, wheel, axle in tools:
    # How many times the wheel
    # multiplies your turning force,
    # before friction.
    print(name, wheel / axle)
