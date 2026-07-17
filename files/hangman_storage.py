def hangman_art():
    hangman_ascii = {

        0: """
            
            
            
            
        =========
        """,

            1: """
            |
            |
            |
            |
        =========
        """,

            2: """
            +---
            |
            |
            |
            |
        =========
        """,

            3: """
            +---
            |   |
            |   O
            |
            |
        =========
        """,

            4: """
            +---
            |   |
            |   O
            |   |
            |
        =========
        """,

            5: """
            +---
            |   |
            |   O
            |  /|\\
            |
        =========
        """,

            6: """
            +---
            |   |
            |   O
            |  /|\\
            |  / \\
        =========
        """
        }
    return hangman_ascii

hangman_words = [
    "apple",
    "banana",
    "orange",
    "grape",
    "lemon",
    "peach",
    "mango",
    "cherry",
    "watermelon",
    "strawberry",

    "computer",
    "keyboard",
    "monitor",
    "laptop",
    "printer",
    "internet",
    "website",
    "program",
    "python",
    "developer",

    "gaming",
    "fortnite",
    "minecraft",
    "counterstrike",
    "controller",
    "headset",
    "keyboard",
    "mouse",
    "server",
    "network",

    "dragon",
    "wizard",
    "castle",
    "sword",
    "shield",
    "monster",
    "knight",
    "treasure",
    "magic",
    "battle",

    "school",
    "teacher",
    "student",
    "library",
    "book",
    "pencil",
    "notebook",
    "lesson",
    "science",
    "history",

    "animal",
    "elephant",
    "giraffe",
    "penguin",
    "dolphin",
    "tiger",
    "lion",
    "rabbit",
    "monkey",
    "wolf",

    "planet",
    "earth",
    "moon",
    "star",
    "galaxy",
    "space",
    "rocket",
    "astronaut",
    "meteor",
    "universe",

    "football",
    "basketball",
    "tennis",
    "soccer",
    "boxing",
    "running",
    "swimming",
    "cycling",
    "skating",
    "fitness",

    "coffee",
    "pizza",
    "burger",
    "sandwich",
    "chocolate",
    "cookie",
    "cheese",
    "pasta",
    "sugar",
    "bread",

    "camera",
    "picture",
    "music",
    "guitar",
    "piano",
    "movie",
    "actor",
    "artist",
    "painting",
    "concert",

    "mountain",
    "forest",
    "river",
    "ocean",
    "island",
    "desert",
    "beach",
    "volcano",
    "rain",
    "storm",

    "adventure",
    "journey",
    "mystery",
    "secret",
    "challenge",
    "victory",
    "legend",
    "future",
    "dream",
    "shadow",

    "algorithm",
    "variable",
    "function",
    "object",
    "class",
    "database",
    "software",
    "hardware",
    "coding",
    "terminal"
]