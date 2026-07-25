from ascii_art import gavel
from collections import defaultdict


print(gavel)
print("Welcome to the Secret Auction1")

bidders = defaultdict(str)
new_bidder = True

while new_bidder:
    name = input("What is your name?: ")
    bid = input("What is your bid?: ")
    next_bidder = input("Are there any other bidders? (y/n): ")

    bidders[name.capitalize()] = int(bid)
    new_bidder = next_bidder.lower() == "y"

    print("\033[2J\033[H", end="")

winner = max(bidders, key=bidders.get)

print(f"The winner is {winner} with a bid of ${bidders[winner]}")
