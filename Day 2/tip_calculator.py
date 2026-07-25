print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? "))
tip_percent = float(input("How much tip would you like to give "
                    "(e.g. 10, 15 in percentage)? "))
no_of_people = int(input("How many people are splitting the bill? "))

total_bill = bill * (1 + tip_percent/100)
bill_per_person = round(total_bill / no_of_people, 2)

print(f"Each persom should pay: ${bill_per_person}")
