#   Randomly Generate Brand Name
#   Instructions:
#       It must have at least 7 letters but no more than 11.
#       The letters at odd positions (1, 3, 5, ...) must be consonants (bcdfghjklmnprstvwxz).
#       The letters at even positions (2, 4, 6, ...) must be vowels (aeiou).
#       The letters ‘Q’ and ‘Y’ did not “resonate positively” with the focus group and must be omitted.
#           EXTRA CREDIT: Capitalize the first letter of the drug name (5 pts)
#   Variables:
#   Strings: none
#   Int/Float: i
#   Lists: validVowels, validConsonants
#   Imports: random

import random

validConsonants = ["b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "p", "r", "s", "t", "v", "w", "x", "z"]
validVowels = ["a", "e", "i", "o", "u"]
#   word = [] Note: For array experiment


def generator():
    i = -1

    while i < random.randint(7, 11):
        if i % 2 == 0:
            print(random.choice(validVowels), end = "")
        #   word.append(random.choice(validVowels))
        else:
            print(random.choice(validConsonants), end = "")
        #   word.append(random.choice(validConsonants))
        i = i + 1

#   Experiment with length w/ append idea
#    i = 0
#    while i < len(word):
#        print(word[i], end = "")
#        i = i + 1

print("Jason Escalante - BrandNameGenerator")
generator()

# Testing Random:
#   def randos():
#       for x in range(10):
#           print(random.randint(3, 9))
#   randos()
