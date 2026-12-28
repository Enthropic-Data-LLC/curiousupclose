# The Travels of the Enigma: https://curiousupclose.com/enigma
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
wheels = ["EKMFLGDQVZNTOWYHXUSPAIBRCJ",    # wheel I
          "AJDKSIRUXBLHWTMCQGZNPYFVOE",    # wheel II
          "BDFHJLCPRTXVZNYEIWGAKMUSQO"]    # wheel III
mirror  =  "YRUHQSLDPXNGOKMIEBFZCWVJAT"
def enigma(text):                 # up to 21 capitals
    out = ""
    for turn, letter in enumerate(text, 1):
        n = A.index(letter)
        path = list(zip(wheels, (0, 0, turn)))
        for w, t in reversed(path):              # in
            n = (A.index(w[(n + t) % 26]) - t) % 26
        n = A.index(mirror[n])                   # bounce
        for w, t in path:                        # out
            n = (w.index(A[(n + t) % 26]) - t) % 26
        out += A[n]
    return out
print(enigma("CURIOUS"), enigma(enigma("CURIOUS")))
