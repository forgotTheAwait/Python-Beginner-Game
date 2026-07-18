from hangman_storage import hangman_ascii, hangman_words
import random


def hangman_game():
    attempts = 0
    word = random.choice(hangman_words)
    holder = ["_" for x in range(len(word))]
    print(" Welcome To Hangman Game \n")
    print(hangman_ascii.get(attempts))
    print("   ", end= " ")
    for x in holder:
        print(x, end= " ")
    while attempts < 6:
        user_input = input(f"\n\nGuess The Word [Q to Quit] : ").lower().strip()
        if user_input == "q":
            break
        if user_input in word and len(user_input) == 1:
            for index, letter in enumerate(word):
                if letter == user_input:
                    holder[index] = user_input
        elif not len(user_input) == 1:
            print("     Please Enter One Word At A Time     ")
        else:
            attempts += 1
        print(hangman_ascii.get(attempts))
        print("   ", end= " ")
        for x in holder:
            print(x, end=" ")
        print("     ")
        if "_" not in holder:
            print("     You Won     ")
    if "_" in holder:
        print("     You Lost     ")
        print(f"     Your Word Was : {word.capitalize()}     ")
    play_again = input("     Play Again? [y/n] : ").lower().strip()
    if play_again == "y":
        hangman_game()
hangman_game()
