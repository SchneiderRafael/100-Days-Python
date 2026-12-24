import random
cards = [11, 2, 3, 4, 5, 6, 7, 8 , 9, 10, 10, 10, 10] 

game = True

def deal_card():
    deal = random.choice(cards)
    return deal

def blackjack():

    player_cards = []
    computer_cards = []

    player_cards.append(deal_card())
    player_cards.append(deal_card())
    computer_cards.append(deal_card())

    print(f"Your cards: {player_cards}, current score: {sum(player_cards)} ")
    print(f"Computer's first card: {computer_cards}")

    player_hits = True

    while player_hits:
        if sum(player_cards) == 21 and len(player_cards) < 3:
            print("blackjack! You Win! ")
            return
        elif sum(player_cards) > 21 and 11 in player_cards:
                player_cards.remove(11)
                player_cards.append(1)
                print(f"Your cards: {player_cards}, current score: {sum(player_cards)} ")
                print(f"Computer's first card: {computer_cards}")
        elif sum(player_cards) == 21:
            player_hits = False
        elif sum(player_cards) > 21:
                print("You bust, you lose!")
                return      
        else:
            hit_or_stand = input("Type 'y' to hit or 'n' to stand: ").lower()
            if hit_or_stand == "y":
                player_cards.append(deal_card())
                print(f"Your cards: {player_cards}, current score: {sum(player_cards)} ")
                print(f"Computer's first card: {computer_cards}")
            elif hit_or_stand == "n":
                player_hits = False

    while sum(computer_cards) < 17:
        computer_cards.append(deal_card())
        if sum(computer_cards) > 21 and 11 in computer_cards:
            computer_cards.remove(11)
            computer_cards.append(1)
        elif sum(computer_cards) > 21:
            print(f"Computer busts with {computer_cards} and a total of {sum(computer_cards)}, you win!")
            return

    print(f"Your final hand: {player_cards}, final score: {sum(player_cards)}")
    print(f"Computer's final hand: {computer_cards}, final score: {sum(computer_cards)} ")

    if sum(computer_cards) == sum(player_cards):
        print("It's a draw!")


    elif sum(computer_cards) > sum(player_cards):
        print("You lose!")

    else:
        print("Congrats, you win! ")

while game:
    start_game = input("Do you want to play a game of blackjack? Type 'y' or 'n' ").lower()
    if start_game == "n":
        print("goodbye, and thank you for playing!")
        exit()
    elif start_game == "y":
        blackjack()
    else:
        print("invalid input")