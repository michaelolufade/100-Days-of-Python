from ascii_art import treasure

print(treasure)
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")

print("You are at a cross road. Where do you want to g?")
direction = input('Type "left" or "right"\n').lower()

if direction == "left":
    print("You have come to a lake, "
          "there is an island in the middle opf the lake.")
    action = input('Type "wait" to wait for a boat. '
                   'Type "swim" to swim across.\n').lower()
    if action == "wait":
        print("You have arrives at the island unharmed. "
              "There is as choice with three doors.")
        color = input("One red, one yellow and one blue. "
                      "Which color do you choose?\n").lower()
        if color == "red":
            print("You found the treasure!!!")
        else:
            print("Wrong door!")
            print("Game Over!")
    else:
        print("You got bit by a shark!!!")
        print("Game Over!")

else:
    print("Wrong turn!")
    print("Game Over!")
