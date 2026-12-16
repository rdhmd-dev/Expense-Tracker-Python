
print("===================================")
print("       EXPENSE TRACKER")
print("===================================")

total = 0
expenses = []

print("\nWelcome to your Expense Tracker!")
print("Enter your expenses one by one.")
print("Type 'done' when you have finished.\n")

while True:
    user_input = input("Enter expense amount: ")

    if user_input.lower() == "done":
        break

    try:
        expense = float(user_input)

        if expense <= 0:
            print("Please enter an amount greater than zero.")
            continue

        expenses.append(expense)
        total = total + expense

        print(f"Expense added: {expense:.2f}")
        print(f"Current total: {total:.2f}\n")

    except ValueError:
        print("Invalid input! Please enter a valid number.\n")

print("\n===================================")
print("          EXPENSE SUMMARY")
print("===================================")

print(f"Number of expenses: {len(expenses)}")
print(f"Total spent: {total:.2f}")

print("===================================")
print("Thank you for using Expense Tracker!")
