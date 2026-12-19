print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
print("You are at a cross road. Where do you want to go?") 

def game(): 
    player_choice = input('            Type "left" or "right" \n' ).lower()
    if player_choice == "left":
        print("You've come to a lake. There is an island on the middle of the lake.")
        lake_choice = input('  Type "wait" to wait for a boat. Type "swim" to swim across. \n').lower()
        if lake_choice == "wait":
            door_choice = input("You arrived at the island unharmed. There is a house with three doors. \n One red, one yellow and one blue. Which color do you choose?\n").lower()
            if door_choice == "yellow":
                print("You found the treasure! You Win!")
                print("It's a room full of fire. Game Over")                
            else:
                print("It's a room full of beasts. Game Over")
        else: 
            print("You get attacked by an angry trout. Game Over.")
    else:
        print("You fell into a hole. Game Over.")

game()