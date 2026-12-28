import random

chosen_number = random.randint(1,100)

print("Welcome to the number guessing game")
print("I'm thinking of a number between 1 and 100.")

def choose_difficulty():
    while True:
        difficulty = input("Choose a difficulty. Type 'easy' or 'hard' ").lower()
        if difficulty == "easy":
            return 10
        elif difficulty == "hard":
            return 5
        else:
            print("Invalid input, try again.")

lives = choose_difficulty()


print(f"You have {lives} attempts remaining to guess the number.")

while True:
    guess = int(input("Make a guess: "))

    if guess > chosen_number:
        print("Too high.")
        lives -= 1

    elif guess < chosen_number:
        print("Too low.")
        lives -= 1

    else:
        print(f"You got it! The answer was {chosen_number}!")
        break

    if lives < 1:
        print("Your attempts reached 0, you lose!")
        break
    else:    
        print("Guess again.")
        print(f"You have {lives} attempts remaining to guess the number.")
    

        