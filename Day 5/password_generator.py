from random import choice, shuffle
from string import ascii_letters, digits, punctuation


print("Welcome to Password Generator!")
no_of_letters = int(input("How many letters would you like"
                    " in your password?\n"))
no_of_symbols = int(input("How many symbols would you like?\n"))
no_of_numbers = int(input("How many numbers would you like?\n"))

characters = []

for num in range(no_of_letters):
    characters.append(choice(ascii_letters))

for s in range(no_of_symbols):
    characters.append(choice(punctuation))

for n in range(no_of_numbers):
    characters.append(choice(digits))


shuffle(characters)

password = "".join(characters)
print(f"Your password is: {password}")
