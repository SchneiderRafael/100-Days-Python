def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

# to call a function inside a dictionary: operations["*"](4, 8)
def calculator():
    calc_over = True
    first_number = float(input("What's the first number? "))

    while calc_over:
        for symbol in operations:
            print(symbol)
        user_operation = input("Pick an operation: ")

        second_number = float(input("What's the next number? "))

        result = operations[user_operation](first_number, second_number)


        print(f"{first_number} {user_operation} {second_number} = {result}")

        restart = input(f"Type 'y' to continue calculating with {result}, or type 'n' to start a new calculation: ")
        if restart == "y":
            first_number = result
            print(first_number)
        else:
            calc_over = False
            print("\n" * 50)
            calculator()

calculator()