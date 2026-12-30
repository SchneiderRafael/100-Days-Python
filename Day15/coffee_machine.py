menu = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "milk": 0,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    },
}

resources = {
    "water": 300, 
    "milk": 200,
    "coffee": 100,   
    "money": 0,
}
def deduct_resources(order):
        water_result = resources["water"] - menu[order]["ingredients"]["water"]
        resources["water"] = water_result

        milk_result = resources["milk"] - menu[order]["ingredients"]["milk"]
        resources["milk"] = milk_result

        coffe_result = resources["coffee"] - menu[order]["ingredients"]["coffee"]
        resources["coffee"] = coffe_result

def payment(order):
    quarter = 0.25
    dime = 0.10
    nickel = 0.05 
    amount = 0

    while True:  
        print("Insert coins")
        quarters = float(input("how many quarters: "))
        total_quarters = quarters * quarter 
        dimes = float(input("how many dimes: "))
        total_dimes = dimes * dime
        nickels = float(input("how many nickels: "))
        total_nickels = nickels * nickel

        inserted_money = total_quarters + total_dimes + total_nickels
        amount = amount + inserted_money
        
        if amount < menu[order]["cost"]:
            print("Not enough money")
            print(f" You've inserted ${round(amount, 3)} you still need ${round(menu[order]["cost"] - amount, 3)}")
        else:
            break
    print(f"You've inserted ${round(amount, 3)} dolars")
    change = amount - menu[order]["cost"]
    print(f"Your change: ${round(change, 3)}")
    resources["money"] = resources["money"] + menu[order]["cost"]


while True:
    order = input("What would you like? (espresso/latte/cappuccino) ").lower()

    if order == "off":
        break

    if order == "report":
        print(f"Water: {resources["water"]}ml")
        print(f"Milk: {resources["milk"]}ml")
        print(f"Coffee: {resources["coffee"]}g")
        print(f"Money: ${resources["money"]}")
        continue

    if order not in menu:
        print("Invalid input")
        continue

    missing = []
    for item in menu[order]["ingredients"]:
        if resources[item] < menu[order]["ingredients"][item]:
            print(f"Not enough {item} to make the order")
            missing.append(item)
    if missing == []:
        print(f"Total order cost: ${menu[order]["cost"]}")
        payment(order)
        deduct_resources(order)
        print(f"Here is your {order}")





