import json
from datetime import date

expenses = []

MONTHS = {
    "january": "01",
    "february": "02",
    "march": "03",
    "april": "04",
    "may": "05",
    "june": "06",
    "july": "07",
    "august": "08",
    "september": "09",
    "october": "10",
    "november": "11",
    "december": "12"
}


# Save expenses to JSON
def save_expenses():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)


# Load expenses from JSON
def load_expenses():
    global expenses

    try:
        with open("expenses.json", "r") as file:
            expenses = json.load(file)

    except FileNotFoundError:
        expenses = []

    except json.JSONDecodeError:
        print("Warning: Invalid JSON file. Starting with empty expenses.")
        expenses = []


# Add expense
def add_expense(amount, category, description):
    expense_date = date.today().isoformat()

    d = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": expense_date
    }

    expenses.append(d)
    save_expenses()

    print("Expense added successfully!")


# View all expenses
def view_expenses():
    if not expenses:
        print("No expenses found.")
        return

    for index, expense in enumerate(expenses, start=1):
        print(f"\nExpense {index}")
        print("Amount:", expense["amount"])
        print("Category:", expense["category"])
        print("Description:", expense["description"])
        print("Date:", expense.get("date", "Not available"))


# Calculate total expenses
def total_expenses():
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("====== TOTAL EXPENSES ======")
    print(f"Total expense: ₹{total}")


# Remove expense
def remove_expense():
    if not expenses:
        print("No expenses.")
        return

    view_expenses()

    try:
        index = int(input("Enter expense number to remove: "))
    except ValueError:
        print("Enter a valid expense number.")
        return

    if index < 1 or index > len(expenses):
        print("Invalid expense number.")
        return

    expenses.pop(index - 1)
    save_expenses()

    print(f"Expense {index} removed successfully.")


# Edit expense
def edit_expense():
    if not expenses:
        print("No expenses.")
        return

    view_expenses()

    try:
        index = int(input("Enter expense number to edit: "))
    except ValueError:
        print("Enter a valid expense number.")
        return

    if index < 1 or index > len(expenses):
        print("Invalid expense number.")
        return

    try:
        amount = int(input("Enter new amount: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if amount <= 0:
        print("Invalid amount.")
        return

    category = input("Enter new category: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    description = input("Enter new description: ").strip()

    if not description:
        print("Description cannot be empty.")
        return

    expenses[index - 1]["amount"] = amount
    expenses[index - 1]["category"] = category
    expenses[index - 1]["description"] = description

    save_expenses()

    print("Expense edited successfully.")


# Filter expenses by category
def filter_expenses():
    if not expenses:
        print("No expenses.")
        return

    category = input("Enter category to search: ").strip()

    found = False

    for expense in expenses:
        if expense["category"].lower() == category.lower():
            print("\nAmount:", expense["amount"])
            print("Category:", expense["category"])
            print("Description:", expense["description"])
            print("Date:", expense.get("date", "Not available"))
            found = True

    if not found:
        print("No expenses found in this category.")


# Category-wise summary
def category_summary():
    if not expenses:
        print("No expenses.")
        return

    summary = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category not in summary:
            summary[category] = amount
        else:
            summary[category] += amount

    print("====== CATEGORY SUMMARY ======")

    for category, total in summary.items():
        print(f"{category}: ₹{total}")


# Get month number from month name
def get_month_number():
    month_name = input("Enter month name: ").strip().lower()

    month_number = MONTHS.get(month_name)

    if month_number is None:
        print("Invalid month name.")
        return None

    return month_number


# Filter expenses by month
def filter_by_month():
    if not expenses:
        print("No expenses.")
        return

    month_number = get_month_number()

    if month_number is None:
        return

    found = False

    print("====== MONTHLY EXPENSES ======")

    for expense in expenses:
        expense_date = expense.get("date", "")

        if expense_date[5:7] == month_number:
            print("\nAmount:", expense["amount"])
            print("Category:", expense["category"])
            print("Description:", expense["description"])
            print("Date:", expense_date)

            found = True

    if not found:
        print("No expenses found for this month.")


# Monthly category-wise summary
def monthly_summary():
    if not expenses:
        print("No expenses.")
        return

    month_number = get_month_number()

    if month_number is None:
        return

    summary = {}
    monthly_total = 0

    for expense in expenses:
        expense_date = expense.get("date", "")

        if expense_date[5:7] == month_number:
            category = expense["category"]
            amount = expense["amount"]

            if category not in summary:
                summary[category] = amount
            else:
                summary[category] += amount

            monthly_total += amount

    if not summary:
        print("No expenses found for this month.")
        return

    print("====== MONTHLY SUMMARY ======")

    for category, total in summary.items():
        print(f"{category}: ₹{total}")

    print("-----------------------------")
    print(f"Total monthly expenses: ₹{monthly_total}")


# Main program
load_expenses()

while True:
    print("\n====== PERSONAL EXPENSE TRACKER ======")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expenses")
    print("4. Remove Expense")
    print("5. Edit Expense")
    print("6. Exit")
    print("7. Filter Expense by Category")
    print("8. Category Summary")
    print("9. Filter Expenses by Month")
    print("10. Monthly Expense Summary")

    try:
        option = int(input("Enter your choice: "))
    except ValueError:
        print("Enter a valid option.")
        continue

    if option == 1:
        try:
            amount = int(input("Enter amount: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if amount <= 0:
            print("Invalid amount.")
            continue

        category = input("Enter category: ").strip()

        if not category:
            print("Category cannot be empty.")
            continue

        description = input("Enter description: ").strip()

        if not description:
            print("Description cannot be empty.")
            continue

        add_expense(amount, category, description)

    elif option == 2:
        view_expenses()

    elif option == 3:
        total_expenses()

    elif option == 4:
        remove_expense()

    elif option == 5:
        edit_expense()

    elif option == 6:
        print("Exiting...")
        break

    elif option == 7:
        filter_expenses()

    elif option == 8:
        category_summary()

    elif option == 9:
        filter_by_month()

    elif option == 10:
        monthly_summary()

    else:
        print("Invalid choice.")
