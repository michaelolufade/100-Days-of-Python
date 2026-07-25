from art import logo
import operator


print(logo)

operators = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv
}
first = float(input("What is the first number?: "))
for op in operators:
    print(op)

operation = input("Pick an operation: ")
if operation not in operators:
    raise ValueError("Invalid Operation!")

second = float(input("What is the second number?: "))

print(f"{first} {operation} {second} = {operators[operation](first, second)}")
