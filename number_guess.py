import random
import time

def ng_logic(user_input, bot_guess):
    match user_input:
        case x if x > bot_guess:
            return("Too High")
        case x if x < bot_guess:
            return("Too Low")
        case _:
            return("Correct")
def ng_game():
    attempts = 0
    bot_guess = random.randint(1, 100)
    print("----- Welcome To The Guess The Number Game -----\n" \
          "----- The Game Has Decided A Random Number Guess It to Win [Type Q To Quit] -----")
    while True:
        user_input = input(":").lower().strip()
        if user_input == "q":
            print("-----GoodBye-----")
            break
        else:
            user_input = int(user_input)
        attempts += 1
        result = ng_logic(user_input, bot_guess)
        print(f"-----Attempts : {attempts}-----")
        print(f"----- {result} -----")
        if result == "Correct":
            break
    play_again = input("-----Do You Want To Play Again? [y/n]-----").lower().strip()
    if play_again == "y":
        ng_game()
if __name__ == "__main__":
    ng_game()