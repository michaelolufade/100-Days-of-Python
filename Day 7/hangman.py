from ascii_art import HANGMAN, HANGMAN_STATES
from random import choice
from collections import Counter

words = ("apple maple cider syrup blade phone mouse "
         "fish meter potato disturb plane Jupiter "
         "defend war criminal adjust forensic science "
         ).split()

print(words)
print(HANGMAN)
print("Welcome to Hangman!")

mystery = choice(words)

display = ["_"] * len(mystery)
missed = 0
correct = 0
tracker = Counter(mystery)

while correct != len(mystery):
    print(HANGMAN_STATES[missed])
    print("".join(display))
    ch = input("Guess a letter in the mystery word: ")
    if ch.lower() not in mystery:
        missed += 1
        if missed >= len(HANGMAN_STATES):
            break
    else:
        for i in range(len(mystery)):
            if ch == mystery[i] and tracker[ch] > 0:
                correct += 1
                tracker[ch] -= 1
                display[i] = ch
    print(correct, missed)

if correct != len(mystery):
    print("You have failed to guess the mystery word.")
    print(f"The mystery word is : {mystery.upper()}")
else:
    print(f"You guessed right: The word is {mystery.upper()}")
