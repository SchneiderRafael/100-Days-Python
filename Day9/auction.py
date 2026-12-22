print("Welcome to the bidding program!")

auction_over = True
bidders = {}

while auction_over:
    name = input("What is your name? ")
    bid = int(input("What is your bid? $"))
    bidders[name] = bid
    not_over = input("Are there any other bidders? Type 'yes' or 'no'. \n").lower()
    if not_over == 'yes':
        print("\n" * 50)
    elif not_over == 'no':
        auction_over = False
        winner = max(bidders, key=bidders.get)
        print(f"The winner is {winner} with a bid of ${bidders[winner]}.")







