import random
friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]

choosen_friend = random.randint(0, 4)

bill_payer = friends[choosen_friend]

print(f"Today, {bill_payer} will pay the bill!")

