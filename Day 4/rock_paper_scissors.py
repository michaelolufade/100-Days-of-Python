from ascii_art import rock, paper, scissors, all
from random import choice

print(all)
print("Welcome to Rock-Paper-Scissors!")

choices = {
    0: rock,
    1: paper,
    2: scissors
}

replay = True

while replay:
    play = int(input("What do you want to choose? "
                     "Tpe 0 for Rock, 1 for Paper or 2 for Scissors.\n"))

    print(choices[play])

    computer = choice(list(choices.keys()))
    print(f"Computer chose:\n{choices[computer]}")

    if play == computer:
        print("Draw")
    elif play == 0 and computer == 2:
        print("You win")
    elif play == 2 and computer == 0:
        print("You lose")
    elif play > computer:
        print("You win")
    else:
        print("You lose")

    again = input("Do you want to play again? y/n\n")

    replay = again.lower() == "y"
