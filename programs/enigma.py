# The Travels of the Enigma: https://curiousupclose.com/enigma
# A letter's place in the alphabet is
# its number: A is 0, B is 1.
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# The real wiring of three Enigma
# wheels. In wheel I, A connects to
# E, B connects to K, and so on.
wheels = ["EKMFLGDQVZNTOWYHXUSPAIBRCJ",    # wheel I
          "AJDKSIRUXBLHWTMCQGZNPYFVOE",    # wheel II
          "BDFHJLCPRTXVZNYEIWGAKMUSQO"]    # wheel III

# The reflector pairs up the letters
# and sends the signal back through
# the wheels.
mirror  =  "YRUHQSLDPXNGOKMIEBFZCWVJAT"
def enigma(text):                 # up to 21 capitals
    out = ""

    # Take one letter at a time and
    # count the turns.
    for turn, letter in enumerate(text, 1):
        # Change the letter into a
        # number.
        n = A.index(letter)

        # Match each wheel with how
        # far it has turned. Only the
        # last wheel moves here. A
        # real Enigma could turn all
        # three.
        path = list(zip(wheels, (0, 0, turn)))

        # The signal goes in through
        # the wheels, from right to
        # left.
        for w, t in reversed(path):              # in
            # Follow the wire inside
            # this wheel. % 26 wraps
            # around from Z back to
            # A.
            n = (A.index(w[(n + t) % 26]) - t) % 26

        # The reflector swaps the
        # letter for its partner.
        # This is why no letter can
        # become itself.
        n = A.index(mirror[n])                   # bounce

        # Then back out through the
        # same wheels, following the
        # wires the other way.
        for w, t in path:                        # out
            n = (w.index(A[(n + t) % 26]) - t) % 26

        # Change the number back into
        # a letter and add it to the
        # answer.
        out += A[n]
    return out

# Code a word. Then code the code,
# and the word comes back!
print(enigma("CURIOUS"), enigma(enigma("CURIOUS")))
