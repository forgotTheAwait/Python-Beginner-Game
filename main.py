from files.dice import dice_game
from files.rpc import rps_game
from files.number_guess import ng_game
from files.hangman import hangman_game
import time

def main():
    while True:
        print("\n───── GAME HUB ─────")
        print("1. Dice")
        print("2. Rock Paper Scissors")
        print("3. Guess The Number")
        print("Q. Quit")

        choice = input("Choose a game: ").lower().strip()

        match choice:
            case "1":
                dice_game()
            case "2":
                rps_game()
            case "3":
                ng_game()
            case "4":
                hangman_game()
            case "q":
                print("Goodbye!")
                break
            case _:
                print("────────────────────")
                print("The Game Has Not Been Added Yet")
        time.sleep(1.5)

if __name__ == "__main__":
    main()