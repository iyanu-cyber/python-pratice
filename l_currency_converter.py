currencies = "USD", "CAD", "EUR"

rate = {
    "USD": {"EUR": 0.86, "CAD": 1.40},
    "CAD": {"USD": 0.71, "EUR": 0.61},
    "EUR": {"USD": 1.16, "CAD": 1.63}
}

while True:
    user_amount = input("Enter the amount: ").strip()
    try:
        amount = float(user_amount)
        if amount <= 0:
            print("Please amount must be graater than zero!")
        else:
            break
    except ValueError:
        print("Invalid input! Please enter a valid number")

while True:
    source_currency = input("Source currency (USD/CAD/EUR): ").upper()
    if source_currency in currencies:
        break
    else:
        print("Invalid currency! Please choose USD, CAD, or EUR.")
while True:
    target_currency = input("Target currency (USD/CAD/EUR): ").upper()
    if target_currency in currencies:
        break
    else:
        print("Invalid currency! please choose USD, CAD, or EUR.")

if source_currency == target_currency:
    converted_amount = amount
else:
    converted_amount = amount * rate[source_currency][target_currency]
    print(
        f"{amount} {source_currency} == {converted_amount} {target_currency}")
