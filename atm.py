# Initialize the account balance.
# Set the account PIN
# Start the main program thst shows the menu repeatedly.
# Display the Atm Menu options.
# Ask user to choose a menu option and strip whitespace from input.
# If user choose to check balance, show current balance formatted to 2 decimal place.
# If user choose to deposit, ask amount and validate it.
# Ask user to enter deposit amount.
# Convert user input to a flaot.
# if the amount is less than or equal to zero, show error and ask again.
# If valid, add amount to balance and confirm success.
# if conversion to float fails, show error and ask again.
# If user choose to withdraw, ask card PIN and give 3 attempt to enter correct PIN
#  Ask user to enter PIN and strip whitespace from input.
# Check the entered pin against the stored pin
# incorrect PIN: decrement attempts and show remaining tries.
# If attempts reached 0, cancel the withdrawal and go back to menu.
# Ask user to enter withdrawal amount and strip whitespace from input.
# Convert user input to a float.
# If the amount is less than or equal to zero, show error and ask again.
# If amount is greater than balance, show insufficient funds and ask again.
# if valid, substract amount from balance and confirm success.
# If conversion to float fails, show error and ask again.
# If user choose to exit, thank them and end program.
# if user enters an invalid menu option, show an error and try again.


balance = 0
card_pin = "1234"

while True:
    print("\nWelcome to the ATM...")
    print("1. Check balance")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Exit")

    choice = input("Enter an option: ").strip()

    if choice == "1":
        print(f"Your balance is ${balance:.2f}")
    elif choice == "2":

        while True:
            user_amount = input("Enter amount to deposit: ")
            try:
                amount = float(user_amount)
                if amount <= 0:
                    print("Deposit amount must be positive.")
                else:
                    balance += amount
                    print(f"Successfully deposited ${amount:.2f}.")
                    break
            except ValueError:
                print("Please enter a valid number")

    elif choice == "3":
        attempts = 3
        while attempts > 0:
            entered_pin = input("Enter your card_pin: ").strip()
            if entered_pin == card_pin:
                break

            else:
                attempts -= 1
                print(f"Incorrect PIN. Attempts left: {attempts}")
            if attempts == 0:
                print("Too many incorrect attempts. Withdrawal canceled.")
                continue

            while True:
                entered_amount = input("Enter amount to withdraw: ").strip()
                try:
                    amount = float(entered_amount)
                    if amount <= 0:
                        print("Withdrawal amount must be positive.")
                    elif amount > balance:
                        print("Insufficient funds.")
                    else:
                        balance -= amount
                        print(f"Successfully withdrew ${amount:.2f}.")
                        break
                except ValueError:
                    print("Please enter a valid number.")

    elif choice == "4":
        print("Thank you for using the ATM.")
        break

    else:
        print("Invalid choice. Please try again.")
