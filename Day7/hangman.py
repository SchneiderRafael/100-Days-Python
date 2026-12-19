import random
word_list = [
    "lantern",
    "whisper",
    "pebble",
    "velvet",
    "compass"
    "orchard",
    "puzzle",
    "spark",
    "meadow",
    "anchor",
    "echo",
    "cinnamon",
    "horizon",
    "mitten",
    "marble",
    "tide",
    "riddle",
    "cedar",
    "lanternfly",
    "solstice"]

stages = [r'''
  +---+
  |   |
      |
      |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
========='''

]


# choses a random word from the list
chosen_word = random.choice(word_list)
print(chosen_word)

lives = 6
placeholder = ""
correct_letters = []
game_over = False


# for each position of the lenght of the chosen word, add a _ to placeholder
for position in range(len(chosen_word)):
    placeholder += " _ "
print(placeholder)

print(stages[0])

while not game_over:
    print(f"**************** {lives}/6 LIVES LEFT ***************")
    
    player_letter = input("Guess a letter: ").lower()

    display = ""

    if player_letter in correct_letters:
        print(f"You already guessed {player_letter}, try another one")

    for letter in chosen_word:
        if letter == player_letter:
            display += letter
            correct_letters.append(letter)
        elif letter in correct_letters:
            display += letter
        else:
            display += " _ "

    print(f"Word to guess: {display}")

    

    if player_letter not in chosen_word:
        lives -= 1
        if lives == 5:
            print(f"You guessed {player_letter}, that's not in the word. You lose a life")
            print(stages[1])
        elif lives == 4:
            print(f"You guessed {player_letter}, that's not in the word. You lose a life")
            print(stages[2])
        elif lives == 3:
            print(f"You guessed {player_letter}, that's not in the word. You lose a life")
            print(stages[3])
        elif lives == 2:
            print(f"You guessed {player_letter}, that's not in the word. You lose a life")
            print(stages[4])
        elif lives == 1:
            print(f"You guessed {player_letter}, that's not in the word. You lose a life")
            print(stages[5])
        elif lives == 0:
            print(stages[6])
            print(f"**************** {lives}/6 LIVES LEFT ***************")
            print("****************** GAME OVER **********************")
            print(f"The Correct word was: {chosen_word}")
            exit()
        else:
            print(stages[0])


    if " _ " not in display:
        game_over = True
        print("You win")
    




