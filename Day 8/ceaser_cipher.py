from ascii_art import logo
from string import ascii_letters


def encode(message, shift):
    encoded = ""
    for ch in message:
        start = 65 if ch.isupper() else 97
        if ch.isalpha():
            new_idx = (ord(ch) - start + shift) % 26
            encoded += ascii_letters[new_idx]
        else:
            encoded += ch

    return encoded


def decode(message, shift):
    decoded = ""
    for ch in message:
        start = 65 if ch.isupper() else 97
        if ch.isalpha():
            new_idx = (ord(ch) - start - shift) % 26
            decoded += ascii_letters[new_idx]
        else:
            decoded += ch

    return decoded


print(logo)
choice = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
message = input("Type your message:\n")
shift = int(input("Type the shift number:\n"))

if choice.lower() == "encode":
    result = encode(message, shift)
else:
    result = decode(message, shift)

print(f"Here is the {choice.lower()}d message: {result}")
