menu = {
    "espresso": {
        "ingredients": {
            "water": 50,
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
    "coffe": 100,   
}

# TODO: print a report of all coffee machine resources

order = input("What would you like? (espresso/latte/cappuccino) ")

# turn off machine if user types off
if order == "off":
    exit()
# when user typer "report" print a report of the resources
if order == "report":
    print("Water:", resources["water"])
    print("Milk:", resources["milk"])
    print("Coffee:", resources["coffe"])
# when user makes an order, should check the resources to see if the machine can make the drink

if order == "espresso":
    water_result = resources["water"] - menu["espresso"]["ingredients"]["water"]
    resources["water"] = water_result
    
    coffe_result = resources["coffe"] - menu["espresso"]["ingredients"]["coffee"]
    resources["coffe"] = coffe_result
    print(resources)

if order == "latte":
    water_result = resources["water"] - menu["latte"]["ingredients"]["water"]
    resources["water"] = water_result

    milk_result = resources["milk"] - menu["latte"]["ingredients"]["milk"]
    resources["milk"] = milk_result

    coffe_result = resources["coffe"] - menu["latte"]["ingredients"]["coffee"]
    resources["coffe"] = coffe_result
    print(resources)

if order == "cappuccino":
    water_result = resources["water"] - menu["cappuccino"]["ingredients"]["water"]
    resources["water"] = water_result

    milk_result = resources["milk"] - menu["cappuccino"]["ingredients"]["milk"]
    resources["milk"] = milk_result

    coffe_result = resources["coffe"] - menu["cappuccino"]["ingredients"]["coffee"]
    resources["coffe"] = coffe_result
    print(resources)
# process coins: should only output the order when user payed in full for the drink 1 quarter 2 dimes 1 nickel 2 pennies
# 0.25 + 0.1 x2 + 0.05 + 0.01 x2 = $0.52

#check if the user inserted enough coins, if not, return the coins. 
# if yes, give the drink and add the money as profit in the next report   
# if user inserted too much money, should get the change back

# if transaction was succsessful and there is enough resources, should deduct from the resources, add the money 
# and tell the user, here is your x 
