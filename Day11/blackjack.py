import random
cards = [11, 2, 3, 4, 5, 6, 7, 8 , 9, 10, 10, 10, 10] 


def blackjack():
    game_on = True
    start_game = input("Do you want to play a game of blackjack? Type 'y' or 'n' ")
    if start_game == "n":
        print("goodbye, and thank you for playing!")
        exit()
    else:
        player_cards = []
        computer_cards = []

    while game_on:
        player_cards = [cards[random.randint(0, 12)], cards[random.randint(0, 12)]]
        computer_cards = [cards[random.randint(0, 12)]]
    
        print(f"Your cards: {player_cards}, current score: {sum(player_cards)} ")
        print(f"Computer's first card: {computer_cards}")

        player_hits = True

        while player_hits:
            if sum(player_cards) > 21:
                print("You bust, you lose!")
                game_on = False
                blackjack()
            else:
                hit_or_stand = input("Type 'y' to hit or 'n' to stand: ").lower()
                if hit_or_stand == "y":
                    player_cards.append(cards[random.randint(0, 12)])
                    print(f"Your cards: {player_cards}, current score: {sum(player_cards)} ")
                    print(f"Computer's first card: {computer_cards}")
                elif hit_or_stand == "n":
                    player_hits = False

        while sum(computer_cards) < 17:
            computer_cards.append(cards[random.randint(0, 12)])
            if sum(computer_cards) > 21:
                print(f"Computer busts with {computer_cards} and {sum(computer_cards)}, you win!")
                game_on = False
                blackjack()

        print(f"Your final hand: {player_cards}, final score: {sum(player_cards)}")
        print(f"Computer's final hand: {computer_cards}, final score: {sum(computer_cards)} ")

        if sum(computer_cards) == sum(player_cards):
            print("It's a draw!")
            game_on = False
            blackjack()
        elif sum(computer_cards) > sum(player_cards):
            print("You lose!")
            game_on = False
            blackjack()
        else:
            print("Congrats, you win! ")
            game_on = False
            blackjack()

blackjack()