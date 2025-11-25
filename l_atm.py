print("\n--- Welcome to the ATM ---\n")


def my_atm_machine():
    balance = 0
    while True:

        print("1. Check balance")
        print("2. Deposit money")
        print("3. Withdraw money")
        print("4. Exit")
        try:
            user_choice = int(input("Choose an option: "))
            if user_choice == 1:
                print(f"Your balance is ${balance:.2f}")

            elif user_choice == 2:
                amount = float(input("Enter deposit amount: "))
                if amount <= 0:
                    print("Deposit must be positive")
                else:
                    balance += amount
                    print(f"Successfully deposited! ${amount:.2f}")

            elif user_choice == 3:
                amount = float(input("Enter withdrawal amount: "))
                if amount <= 0:
                    print("Amount must be postive")
                elif amount > balance:
                    print("Insufficient funds")
                else:
                    balance -= amount
                    print(f"Successfully Withdrew! ${amount:.2f}")
            else:
                print("Thank you for using the ATM!")
                break

        except ValueError:
            print("Invalid input! Try again.")


print("Thank you for using the ATM!")


my_atm_machine()
