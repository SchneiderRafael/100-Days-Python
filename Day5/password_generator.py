import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'x', 'w', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'X', 'Y', 'Z']
numbers = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '@', '#', '$', '%', '&', '&', '*', '(', ')', '+']

print("welcome to the password Generator!")
num_letters = int(input("How many letters would you like in your password?\n"))

new_password = ""

for i in range(num_letters):
    rand_letters = random.choice(letters)
    new_password += rand_letters
    
num_symbols = int(input("How many symbols would you like in your password?\n"))

for j in range(num_symbols):
    rand_symbols = random.choice(symbols)
    new_password += rand_symbols

num_numbers = int(input("How many numbers would you like in your password?\n"))

for k in range(num_numbers):
    rand_numbers = random.choice(numbers)
    new_password += rand_numbers

print("Your new password is: ")
print(new_password)


print("If you want a randomized version: ")
str_to_list = list(new_password)
random.shuffle(str_to_list)
rand_password = ''.join(str_to_list)
print(rand_password)