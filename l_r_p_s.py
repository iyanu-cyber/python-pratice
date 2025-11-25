import random


ROCK = "r"
PAPER = "p"
SCISSORS = "s"

emojis = {"r": "🪨", "p": "📄", "s": "✂️"}

while True:
    choice = input("Rock, paper, or scissors? (r/p/s): ").lower()
    if choice not in emojis:
        print("Invalid choice!")
        continue

    computer_choice = random.choice(list(emojis.keys()))

    print(f"You chose {emojis[choice]}")
    print(f"Computer chose{emojis[computer_choice]}")

    if choice == computer_choice:
        print("it's a tie")
    elif (
        (choice == ROCK and computer_choice == SCISSORS) or
        (choice == PAPER and computer_choice == ROCK) or
        (choice == SCISSORS and computer_choice == PAPER)
    ):
        print("You win")
    else:
        print("You lose")
        break

    play_again = input("Continue? (y/n): ").lower()
    if play_again != "y":
        break

print("Thanks for playing!")
