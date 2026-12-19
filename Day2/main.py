print("welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("How much tip would you like to give? 10, 12 or 15%? "))
people = int(input("How many people will split the bill? "))

result = (bill * (1 + tip/100)) / people
total = round(result, 2)


print(f"Each person should pay: ${total}")

