import random

rock = '''
            _______
        ---'   ____)
              (_____)
              (_____)
              (____)
        ---.__(___)
    '''
paper ='''
            _______
        ---'   ____)____
                  ______)
                 _______)
                 _______)
        ---.__________)

    '''
scissors ='''
            _______
        ---'   ____)____
                  ______)
              __________)
              (____)
        ---.__(___)

    '''

player_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors\n"))

cpu_choice = random.randint(0, 2)


if player_choice == 0:
    print(rock)
elif player_choice == 1:
    print(paper)
elif player_choice == 2:
    print(scissors)
else:
    print("input not valid ")
    exit()


print("The computer chose: ")

if cpu_choice == 0:
    print(rock)
elif cpu_choice == 1:
    print(paper)
elif cpu_choice == 2:
    print(scissors)


if player_choice == 0 and cpu_choice == 1:
    print("You lose!")
elif player_choice == 0 and cpu_choice == 2:
    print("You win!")
elif player_choice == 1 and cpu_choice == 0:
    print("You win!")
elif player_choice == 1 and cpu_choice == 2:
    print("You lose!")
elif player_choice == 2 and cpu_choice == 0:
    print("You lose!")
elif player_choice == 2 and cpu_choice == 1:
    print("You Win!")
else:
    print("It's a draw")
