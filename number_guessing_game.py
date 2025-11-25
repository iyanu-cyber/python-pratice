# Import random to generate number.
# Store the fewest attempts ever needed to guess the game correctly.(Best score)
# Main game loop (allow replay)
# SAFE INPUT: Minimum value.
# SAFE INPUT: Maximum value.
# SAFE INPUT: Number of attempts.
# Generate the number to guess.
# Count number of guesses used.
# Too low.
# Too high.
# Correct!
# Correct!
# Update best score if needed.
# Player failed to guess in time.
# Show best score.
# Replay?


import random

best_score = None

while True:
    print("\n--- Number Guessing Game ---")
    while True:
        try:
            minimum_value = int(input("Enter the minimum number: "))
            break
        except ValueError:
            print("Please enter a valid number.")

    while True:
        try:
            maximum_value = int(input("Enter the maximum number: "))
            if maximum_value <= minimum_value:
                print("The maximum must be greater than minimum.")
            else:
                break
        except ValueError:
            print("Please enter a valid number.")
    while True:
        try:
            max_attempts = int(input("How many guesses would you like? "))
            if max_attempts <= 0:
                print("Please number must be a positive number!")
            else:
                break
        except ValueError:
            print("Please enter a valid number!")

    number_to_guess = random.randint(minimum_value, maximum_value)

    attempts = 0

    while attempts < max_attempts:
        try:
            guess = int(input(
                f"Guess the number ({max_attempts - attempts} attempts left): "))
            attempts += 1

            if guess < number_to_guess:
                print("Too low!")
            elif guess > number_to_guess:
                print("Too high!")
            else:
                print(
                    f"🎉 Congratulations! You gueesed it in {attempts} attempts.")

                if best_score is None or attempts < best_score:
                    best_score = attempts
                    print("🏆 New best score!")
                break
        except ValueError:
            print("Please enter a valid number!")
    else:
        print(
            f"\n❌ You ran out of attempts! The correct number was {number_to_guess}.")

    if best_score is not None:
        print(f"⭐️ Best score so far: {best_score} attempt(s)")

    play_again = input("\nPlay again? (y/n): ").lower()
    if play_again != "y":
        print("Thanks for playing!")
        break
