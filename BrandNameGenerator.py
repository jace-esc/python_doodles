# Randomly Generate Brand Name
# Instructions:
# *  It must have at least 7 letters but no more than 11.
# *  The letters at odd positions (1, 3, 5, ...) must be consonants (bcdfghjklmnprstvwxz).
# *  The letters at even positions (2, 4, 6, ...) must be vowels (aeiou).
# *  The letters ‘Q’ and ‘Y’ did not “resonate positively” with the focus group and must be omitted.
# *  EXTRA CREDIT: Capitalize the first letter of the drug name (5 pts)
# Variables:
# *  Strings:
# *  Int/Float: i
# *  Lists: validVowels, validConsonants
# *  Imports: random

import random

validConsonants = ["b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "p", "r", "s", "t", "v", "w", "x", "z"]
validVowels = ["a", "e", "i", "o", "u"]
word = []


def generator():

    i = 1
    while i < random.randint(7, 11):
        if i % 2 == 0:
            #   Possibly use an array to contain the word or whateva
            print(random.choice(validVowels),)
        else:
            print(random.choice(validConsonants),)
        i = i + 1

generator()

#Testing Random:
#   def randos():
#       for x in range(10):
#           print(random.randint(3, 9))
#   randos()


