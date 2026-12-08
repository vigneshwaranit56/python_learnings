

from datetime import date


def add_expenses(expenses,amount,category,description):
    id = max( expense['id'] for expense in expenses ) + 1 if expenses else 1
    new_expense = {
        "id": id,
        "amount": amount,
        "category": category,
        "description": description,
        "date": date.today().isoformat()

    }
    expenses.append(new_expense)
    return expenses

def delete_expenses(expenses, expense_id):
    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            return True

    return False

def list_expenses(expenses):
    print(" ID  Amount  Category Description")
    for expense in expenses:
        print(f"{expense['id']} {expense['amount']} {expense['category']} {expense['description']}")
    

def calculate_expenses(expenses):
    return sum(expense['amount'] for expense in expenses)


def category_wise_expenses(expenses):
    category_wise_expenses = {}

    for expense in expenses:

        category = expense["category"]
        amount = expense["amount"]

        category_wise_expenses[category] = (
            category_wise_expenses.get(category, 0) + amount
        )

    return category_wise_expenses