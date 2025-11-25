
# Import the random module to generate a random number.
# Counter to track how many times the dice have been rolled
# Start an infinite loop.
# Ask user and convert input to lower case.
# if user want to roll.
# Ask how many dice the user wants to roll.
# Roll the dice.
# Display results.
# Increase the counter.
# if user want to stop.
# Exit the loop.
# Warn for invalid input


import random

roll_count = 0

while True:
    choice = input("roll the dice (y/n): ").lower()
    if choice == "y":
        num_dice = int(input("How many dice would you like to roll? "))

        results = []
        for _ in range(num_dice):
            results.append(random.randint(1, 6))

        print("You rolled:", results)

        roll_count += 1
        print(f"Total rolls this session: {roll_count}")

    elif choice == "n":
        print("Thank you for playing!")
        print(f"You rolled the dice {roll_count} times this session.")
        break
    else:
        print("Invalid choice!")
