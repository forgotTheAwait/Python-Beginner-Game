import random
import time
from dice_art import dice_ascii

def dice_game():
    bot_score = 0
    user_score = 0
    print("     Welcome To The Dice Game     ")
    while bot_score < 5 and user_score < 5:
        play_dice = input("Press ENTER To Throw The Dice [Type Q To Quit] ").lower().strip()
        print("\n────────────────────\n")
        if play_dice == "q":
            break
        bot_dice = random.randint(1, 6)
        user_dice = random.randint(1, 6)
        time.sleep(0.5)
        print("Your Dice : ")
        for line in dice_ascii.get(user_dice):
            print(line)
        time.sleep(1)
        print("Bot Dice : ")
        for line in dice_ascii.get(bot_dice):
            print(line)
        time.sleep(1.5)
        match user_dice:
            case x if x > bot_dice:
                print("You Won This Round!")
                user_score += 1
            case x if x < bot_dice:
                print("Bot Won This Round!")
                bot_score += 1
            case _:
                print("This Round Was A Tie")
        print(f"Your Score : {user_score}")
        print(f"Bot  Score : {bot_score}")
        print("\n────────────────────\n")
        time.sleep(1)
    if user_score > bot_score:
        print("You Won The Game! ")
    elif bot_score > user_score:
        print("Bot Won The Game! ")
    else:
        print("The Game Ended In A Tie! ")
    print("Thanks For Playing")
    play_again = input("Do You Want To Play Again? [y/n] ").lower().strip()
    print()
    if play_again == "y" or play_again == "":
        print("────────────────────")
        dice_game()
dice_game()