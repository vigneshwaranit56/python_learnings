from expense_tracker_package.storage import load_expenses,save_expenses

from expense_tracker_package.services import (
    add_expenses,
    delete_expenses,
    list_expenses,
    calculate_expenses,
    category_wise_expenses
)


def display_menu():
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. Delete Expense")
    print("3. List Expenses")
    print("4. Total Expenses")
    print("5. Category-wise Expenses")
    print("6. Exit")


def main():

    expenses = load_expenses()

    while True:
        display_menu()

        choice = input("Enter yur choice")

        if choice == "1":
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")
            description = input("Enter description: ")

            add_expenses(
                expenses,
                amount,
                category,
                description
            )

            save_expenses(expenses)
            print("Expense added successfully!")

        elif choice == "2":
            expense_id = int(input("Enter expense ID: "))

            if delete_expenses(expenses, expense_id):
                save_expenses(expenses)
                print("Expense deleted successfully!")
            else:
                print("Expense not found!")

        elif choice == "3":
            for expense in expenses:
                print(expense)

        elif choice == "4":
            print(f"Total: ₹{calculate_expenses(expenses):.2f}")

        elif choice == "5":
            totals = category_wise_expenses(expenses)

            for category, amount in totals.items():
                print(f"{category}: ₹{amount:.2f}")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")

