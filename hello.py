# Simple Expense Tracker
# Developed in Python 3.x

expenses = []  # List to store expense records (each record is a dictionary)


def add_expense():
    """Add a new expense entry."""
    try:
        category = input("Enter category (e.g., Food, Travel, Bills): ")
        amount = float(input("Enter amount spent (₹): "))
        description = input("Enter short description: ")
        expenses.append({
            "category": category,
            "amount": amount,
            "description": description
        })
        print(f"Expense added successfully: ₹{amount} on {category}")
    except ValueError:
        print("Warning: Invalid input! Please enter a numeric value for amount.")


def view_expenses():
    """View all expense entries."""
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("\n----- Expense List -----")
    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. Category: {exp['category']}, Amount: ₹{exp['amount']}, Note: {exp['description']}")
    print("------------------------")


def delete_expense():
    """Delete an expense by index."""
    if not expenses:
        print("No expenses to delete.")
        return
    view_expenses()
    try:
        index = int(input("Enter expense number to delete: ")) - 1
        if 0 <= index < len(expenses):
            removed = expenses.pop(index)
            print(f"Deleted expense: ₹{removed['amount']} ({removed['category']})")
        else:
            print("Invalid expense number.")
    except ValueError:
        print("Please enter a valid number.")


def total_expenses():
    """Calculate total expenses."""
    total = sum(exp["amount"] for exp in expenses)
    print(f"\nTotal Expenses: ₹{total}")


def main():
    """Main menu for the expense tracker."""
    while True:
        print("\n====== Simple Expense Tracker ======")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. View Total Expenses")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            delete_expense()
        elif choice == '4':
            total_expenses()
        elif choice == '5':
            print("Exiting Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
