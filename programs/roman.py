# What do you call a number that can’t sit still?: https://curiousupclose.com/roman
marks = (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
for n in (14, 16, 39):
    out = ""
    for size, mark in marks:
        while n >= size:
            out += mark
            n -= size
    print(out)
