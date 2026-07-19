import random


def rps_game():
    rps_base = {"r" : "s",
                "p" : "r",
                "s" : "p"}
    print("     Welcome To Rock, Paper, Scissors Game")
    user_score = 0
    bot_score = 0
    start = input("How Many Times Do You Want To Play? [First To] [Type Q To Quit] ").lower().strip()
    if start == "q":
        return
    if not start.isdigit():
        print("Please enter a number.")
        return
    start = int(start)
    while user_score < start and bot_score < start:
        user_play = input("Choose [r]ock, [p]aper [s]cissors : [q To Quit] ")
        match user_play:
            case "q":
                break
            case x if x not in ("r", "p", "s"):
                print("Invalid Choice ")
                continue
        bot_play = random.choice(("r", "p", "s"))
        match user_play:
            case "r":
                print("You Played Rock")
            case "p":
                print("You Played Paper")
            case "s":
                print("You Played Scissors")

        match bot_play:
            case "r":
                print("Bot Played Rock")
            case "p":
                print("Bot Played Paper")
            case "s":
                print("Bot Played Scissors")
        if rps_base.get(user_play) == bot_play:
            print("You Won ")
            user_score += 1
        elif rps_base.get(bot_play) == user_play:
            print("Bot Won ")
            bot_score += 1
        else:
            print("It Was A Tie ")
        print(f"Your Score : {user_score}")
        print(f"Bot  Score : {bot_score}")
    if user_score > bot_score:
        print("     You Won The Game  ")
    elif user_score < bot_score:
        print("     Bot Won The Game  ")
    print("Thanks For Playing")
    play_again = input("Do You Want To Play Again? [y/n]").lower().strip()
    if play_again == "y":
        rps_game()
    return