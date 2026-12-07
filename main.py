
import csv
from datetime import datetime
from collections import defaultdict

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]

# Create CSV file if it does not exist
def create_file():
    try:
        with open(FILE, "r", newline="", encoding="utf-8"):
            pass
    except FileNotFoundError:
        with open(FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()

# Save expense
def save_expense(row):
    create_file()

    with open(FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow(row)

# Load expenses
def load_expenses():
    create_file()

    with open(FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)



def add_expense():

    print("\n===== ADD EXPENSE =====")

    # Get date
    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date! Use YYYY-MM-DD format.")
        return

    # Get category
    print("\nCategories: Food, Travel, Study, Bills, Fun")
    category = input("Enter category: ").strip().title()

    if category not in ["Food", "Travel", "Study", "Bills", "Fun"]:
        print("Invalid category!")
        return

    # Get description
    description = input("Enter description: ").strip()

    if not description:
        print("Description cannot be empty!")
        return

    # Get amount
    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    # Save expense
    row = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }

    save_expense(row)

    print("\nExpense added successfully!")


def view_expenses():

    print("\n===== ALL EXPENSES =====")

    expenses = load_expenses()

    if not expenses:
        print("No expenses found!")
        return

    print("-" * 65)
    print(f"{'Date':<15} {'Category':<12} {'Description':<20} {'Amount':>10}")
    print("-" * 65)

    for expense in expenses:
        print(
            f"{expense['date']:<15} "
            f"{expense['category']:<12} "
            f"{expense['description']:<20} "
            f"{float(expense['amount']):>10.2f}"
        )

    print("-" * 65)


def filter_expenses():

    print("\n===== FILTER EXPENSES =====")
    expenses = load_expenses()

    if not expenses:
        print("No expenses found!")
        return

    print("\n1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter your choice: ")

    if choice == "1":
        category = input("Enter category: ").strip().title()

        filtered = [
            expense for expense in expenses
            if expense["category"] == category
        ]

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()

        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month format! Use YYYY-MM.")
            return

        filtered = [
            expense for expense in expenses
            if expense["date"].startswith(month)
        ]

    else:
        print("Invalid choice!")
        return

    if not filtered:
        print("No matching expenses found!")
        return

    print("\nFiltered Expenses:")
    print("-" * 60)

    for expense in filtered:
        print(
            expense["date"],
            "|", expense["category"],
            "|", expense["description"],
            "| Rs.", expense["amount"]
        )

    print("-" * 60)


def expense_summary():

    print("\n===== EXPENSE SUMMARY =====")

    expenses = load_expenses()

    if not expenses:
        print("No expenses found!")
        return

    category_totals = defaultdict(float)
    grand_total = 0

    for expense in expenses:
        category = expense["category"]
        amount = float(expense["amount"])

        category_totals[category] += amount
        grand_total += amount

    print("\nCategory-wise Expenses:")

    for category, total in category_totals.items():
        print(category, ":", f"Rs. {total:.2f}")

    print("\nGrand Total:", f"Rs. {grand_total:.2f}")

    biggest_expense = max(
        expenses,
        key=lambda expense: float(expense["amount"])
    )

    print("\nBiggest Expense:")
    print("Date:", biggest_expense["date"])
    print("Category:", biggest_expense["category"])
    print("Description:", biggest_expense["description"])
    print("Amount: Rs.", biggest_expense["amount"])


def main():

    create_file()

    while True:

        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            expense_summary()

        elif choice == "5":
            print("\nThank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please enter 1 to 5.")


if __name__ == "__main__":
    main()
