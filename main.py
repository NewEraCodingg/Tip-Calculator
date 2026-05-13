print("Welcome to the tip calculator!")
total_bill = float(input("What was the total bill? "))
tip_amount = int(input("How much tip would you like to give? "))
amount_of_people_paying = int(input("How many people to split the bill? "))

tip_total = total_bill * (tip_amount / 100)

total_payment = ((total_bill + tip_total) / amount_of_people_paying )

print(f"Each person should pay: ${total_payment:.2f}")
