import random

number = int(random.randint(1, 100))

attempts = 0
while True:
    try:
        guess = int(input("Guess the number (between 1 and 100): "))

        if guess < 0:
            print("Number must be between 1 and 100")
        elif guess > 100:
            print("Number must be between 1 and 100")
            continue
        attempts += 1
        if guess < number:
            print("Too low!")
        elif guess > number:
            print("Too high!")
        else:

            print(
                f"Congratulations! You guessed right in {attempts} attempt(s)")
            break
    except ValueError:
        print("Invalid input! Try again")
