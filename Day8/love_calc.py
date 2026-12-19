def calculate_love_score(name1, name2):
    name3 = name1 + name2 
    name3_lower = name3.lower()
    score1 = 0

    for letter in name3_lower:
        if letter == "t":
            score1 += 1
        elif letter == "r":
            score1 += 1
        elif letter == "u":
            score1 += 1
        elif letter == "e":
            score1 += 1

    print(str(score1))

    score2 = 0
    for letter in name3_lower:
        if letter == "l":
            score2 += 1
        elif letter == "o":
            score2 += 1            
        elif letter == "v":
            score2 += 1
        elif letter == "e":
            score2 += 1

    print(str(score2))

    print(f"Love Score = {str(score1) + str(score2)}")

calculate_love_score("Kanye West", "Kim Kardashian")