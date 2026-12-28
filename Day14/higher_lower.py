import random
data = [
    {
        "name": "Leo Martins", 
        "follower_count": 120, 
        "description": "Footballer", 
        "country": "Brazil"
     },
    {
        "name": "Nova Sound", 
        "follower_count": 85, 
        "description": "Singer",
        "country": "Italy"
       },
    {
        "name": "Tech Planet", 
        "follower_count": 42, 
        "description": "Technology channel", 
        "country": "United States"
        },
    {
        "name": "Sardinia Trips", 
        "follower_count": 7, 
        "description": "Travel page", 
        "country": "Italy"
        },
    {
        "name": "Maya Cole", 
        "follower_count": 230, 
        "description": "Actress", 
        "country": "United Kingdom"
        },
    {
        "name": "Pixel Club", 
        "follower_count": 64, 
        "description": "Gaming community", 
        "country": "Japan"
        },
]

# game points
points = 0

# creates a random index for data list
def random_choice():
    return random.randint(0, len(data) - 1)

# creates a random choice for the first option
first_choice = random_choice()
# creates a random choice for the second option


while True:
    second_choice = random_choice()

    # makes sure the options can't be the same 
    while first_choice == second_choice:
        second_choice = random_choice()

    # stores the first and second option for the display (without the followers)
    a = f"{data[first_choice]["name"]}, { data[first_choice]["description"]}, {data[first_choice]["country"]}"

    b = f"{data[second_choice]["name"]}, { data[second_choice]["description"]}, {data[second_choice]["country"]}"


    print(f"Compare A: {a}.")

    print(f"Against B: {b}.")

    while True:
        # stores the user input as a or b
        higher = input("Who has more followers? Type 'A' or 'B' ").upper()
        if higher == "A":
            break
        elif higher == "B":
            break
        else:
            print("Invalid input")

    # stores followers a and b
    followers_a = data[first_choice]["follower_count"]

    followers_b = data[second_choice]["follower_count"]

    # compares the followers with higher
    if followers_a > followers_b:
        if higher == "A":
            print("You are correct")
            points += 1

        elif higher == "B":
            print(f"Wrong answer, you lose! Final score: {points}")
            break

    if followers_b > followers_a:
        if higher == "B":
            print("You are correct")
            points += 1
            first_choice = second_choice
        elif higher == "A":
            print(f"Wrong answer, you lose! Final score: {points}")
            break
    print(f"Your points are at: {points}")
    



