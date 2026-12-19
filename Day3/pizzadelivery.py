print("Welcome to python pizza deliveries!")
size = input("What size of pizza do you want? S, M or L: ")

price = 0 

if size == "S":
    price = 15
    pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
    if pepperoni == "Y":
        price = price + 2
    extra_cheese = input("Do you want extra cheese? Y or N: ")
    if extra_cheese == "Y":
        price = price + 1

if size == "M":
    price = 20
    pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
    if pepperoni == "Y":
            price = price + 3
    extra_cheese = input("Do you want extra cheese? Y or N: ")
    if extra_cheese == "Y":
            price = price + 1

if size == "L":
    price = 25
    pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
    if pepperoni == "Y":
                price = price + 3
    extra_cheese = input("Do you want extra cheese? Y or N: ")
    if extra_cheese == "Y":
                price = price + 1


print(f"Your final amount is ${price} ")

