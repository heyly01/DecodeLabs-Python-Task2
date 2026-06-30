total = 0

while True:
    expense = input("Enter expense amount (or type 'quit' to finish): ")

    if expense.lower() == "quit":
        break

    try:
        total += int(expense)
        print(f"Current Total: ₹{total}")
    except ValueError:
        print("Invalid amount. Please enter a number.")

print(f"\nFinal Total Spent: ₹{total}")