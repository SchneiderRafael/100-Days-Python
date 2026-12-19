
alphabet = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z'
]

def caeser(original_text, shift_amount, encode_or_decode):
    encrypted_word = ""
    for letter in original_text:
        if letter not in alphabet:
            encrypted_word += letter
            continue
        if encode_or_decode == "encode":
            new_letter = alphabet.index(letter) + shift_amount
        elif encode_or_decode == "decode":
            new_letter = alphabet.index(letter) - shift_amount
        new_letter %= len(alphabet)
        encrypted_word += alphabet[new_letter]

    print(f"Here is the {encode_or_decode}d result: " + encrypted_word)

should_continue = True

while should_continue:
    check = True
    while check:
        direction = input("Type 'encode' to encrypt, type 'decode' to decrypt: \n").lower()
        if direction != "encode" and direction != "decode":
            print("Not a valid input")
        else:
            check = False
        
    text = input("Type your message: \n").lower()
    shift = int(input("Type the shift number:\n"))

    caeser(text, shift, direction)
    check2 = True
    while check2:
        repeat = input("Do you want to go again? Type 'yes' or 'no' \n").lower()
        if repeat == "yes":
            check2 = False
        elif repeat == "no":
            should_continue = False
            check2 = False
            print("Goodbye")
        else:
            print("Invalid input ")
            print(repeat)


