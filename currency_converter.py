# load all exchange rates.
# list all valid currency
# Create an empty history to store all conversions done during the session.
# Start a main loop to show menu repeadtedly.
# Show the menu option
# Ask user to choose an option
# if user choose to exit
#  Print all conversion from this session.
# if user choose to view history
# if history is empty inform the user
# show every previous conversion
# If user choose convert currency
# Ask user to enter an amount
# Convert user input to a float
# if user enter an amount that less than zero, print an error message
# if user enters invalid chatacters, show an error message
# Ask user to enter source currency
# if user show an invalid source currency, show an error message
# Ask user to enter target currency
# if user enters invalid target currency, show an error message
# if uder enters the same currency, no conversion needed
# Perform currency conversion based on exchange rate
# print the result
# Save the conversion in history list
# if user enters invalid menu choice, show an error message

rates = {
    "USD": {"EUR": 0.86, "CAD": 1.40, "GBP": 1.32},
    "EUR": {"USD": 1.16, "CAD": 1.63, "GBP": 1.14},
    "CAD": {"USD": 0.71, "EUR": 0.61, "GBP": 0.54},
    "GBP": {"USD": 1.32, "EUR": 1.14, "CAD": 1.85}
}

currencies = ["USD", "EUR", "CAD", "GBP"]

history = []

while True:
    print("\n--- Currency Converter Menu---")
    print("1. Convert currency")
    print("2. View history")
    print("3. Exit")

    choice = input("Choose an option (1/2/3): ")
    if choice == "3":
        print("\nExiting program...")

        print("\n--- Session Conversion History ---")
        for item in history:
            print(item)
        break
    elif choice == "2":
        if not history:
            print("\nNo conversion yet.")
        else:
            print("\n--- Conversion History ---")
            for h in history:
                print(h)
    elif choice == "1":

        while True:
            user_input = input("Amount: ").upper()
            try:
                count = float(user_input)
                if count <= 0:
                    print("Amount must be greater than zero! Try again.")
                else:
                    break
            except ValueError:
                print("Invalid input! Please enter a valid number.")

        while True:
            source_currency = input(
                "Source currency (USD/EUR/CAD/GBP): ").upper()
            if source_currency in currencies:
                break
            else:
                print("Invalid currency! Please choose USD, EUR, CAD, or GBP.")

        while True:
            target_currency = input(
                "Target currency (USD/EUR/CAD/GBP): ").upper()
            if target_currency in currencies:
                break
            else:
                print("Invalid currency! please choose USD, EUR, CAD, or GBP.")
        if source_currency == target_currency:
            converted_amount = count
        else:
            converted_amount = count * rates[source_currency][target_currency]
        print(f"{count} {source_currency} == {converted_amount} {target_currency}")

        history.append(
            f"{count} {source_currency} -> {converted_amount} {target_currency}")
    else:
        print("Invalid option! Please choose 1, 2, or 3.")
