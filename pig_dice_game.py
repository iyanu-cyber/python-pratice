import random

current_player = "player 1"

winning_score = 30


def pig_dice_game():
    global current_player

    scores = {"player 1": 0, "player 2": 0}

    while True:
        print(f"\n{current_player}'s turn.")
        turn_points = 0

        while True:
            roll = random.randint(1, 6)
            print(f"{current_player} rolled a {roll}.")
            if roll == 1:
                turn_points = 0
                print(
                    f"Rolled a 1! No points added. Overall score stays: {scores[current_player]}")
                break

            turn_points += roll
            print(
                f"Overall score if you hold: {scores[current_player] + turn_points}")

            choice = input(
                "Roll again? (y to roll, any other key to hold): ").strip().lower()
            if choice != "y":
                scores[current_player] += turn_points
                print(f"Overall score is now: {scores[current_player]}")
                break
        if scores[current_player] >= winning_score:
            print(
                f"\n{current_player} wins with a score of {scores[current_player]}")
            break

        current_player = "player 2" if current_player == "player 1" else "player 1"


if __name__ == "__main__":
    pig_dice_game()
