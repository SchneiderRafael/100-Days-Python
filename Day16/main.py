from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

coffee_machine = CoffeeMaker()
money_machine = MoneyMachine()
my_menu = Menu()

while True:
    options = my_menu.get_items()
    choice = input(f"What would you like? ({options}) ").lower()
    if choice == "off":
        break
    elif choice == "report":
        coffee_machine.report()
        money_machine.report()
    else:
        drink = my_menu.find_drink(choice)
        if coffee_machine.is_resource_sufficient(drink):
            print(f"The total is: ${drink.cost} ")
            if money_machine.make_payment(drink.cost):
                coffee_machine.make_coffee(drink)

           