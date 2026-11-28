
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

expenses = []


# 1. LOAD SAVED EXPENSES

def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.reader(file)

            for row in reader:
                try:
                    if len(row) == 4:
                        expenses.append({
                            "date": row[0],
                            "description": row[1],
                            "amount": float(row[2]),
                            "category": row[3]
                        })

                    elif len(row) == 3:
                        # Support expenses saved by the earlier version
                        expenses.append({
                            "date": "Earlier entry",
                            "description": row[0],
                            "amount": float(row[1]),
                            "category": row[2]
                        })

                except ValueError:
                    print("Skipping an invalid saved expense.")


# 2. SAVE EXPENSES TO CSV

def save_expenses():
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)

        for expense in expenses:
            writer.writerow([
                expense["date"],
                expense["description"],
                expense["amount"],
                expense["category"]
            ])


# 3. ADD A NEW EXPENSE

def add_expense():
    try:
        amount = float(input("Enter expense amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    description = input("Enter expense description: ").strip()
    category = input("Enter expense category: ").strip()

    if not description or not category:
        print("Description and category cannot be empty.")
        return

    date_input = input(
        "Enter date (YYYY-MM-DD), or press Enter for today: "
    ).strip()

    if date_input == "":
        expense_date = datetime.today().strftime("%Y-%m-%d")
    else:
        try:
            expense_date = datetime.strptime(
                date_input, "%Y-%m-%d"
            ).strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD.")
            return

    new_expense = {
        "date": expense_date,
        "description": description,
        "amount": amount,
        "category": category
    }

    expenses.append(new_expense)
    save_expenses()

    print("Expense added and saved successfully!")


# 4. VIEW ALL EXPENSES

def view_expenses():
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n--- ALL EXPENSES ---")

    for index, expense in enumerate(expenses, start=1):
        print(f"\nExpense {index}")
        print("Date:", expense["date"])
        print("Description:", expense["description"])
        print("Amount: ₹", expense["amount"])
        print("Category:", expense["category"])
        print("------------------------")


# 5. CALCULATE TOTAL SPENDING

def total_spending():
    total = sum(expense["amount"] for expense in expenses)

    print("\nTotal Spending: ₹", round(total, 2))


# 6. CATEGORY-WISE SPENDING

def category_summary():
    if not expenses:
        print("No expenses recorded yet.")
        return

    category_totals = {}

    for expense in expenses:
        category = expense["category"].title()
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    print("\n--- CATEGORY-WISE SPENDING ---")

    for category, total in category_totals.items():
        print(category, ": ₹", round(total, 2))


# 7. SEARCH EXPENSES

def search_expenses():
    keyword = input(
        "Enter description or category to search: "
    ).strip().lower()

    if not keyword:
        print("Please enter a search term.")
        return

    found = False

    for expense in expenses:
        if (keyword in expense["description"].lower()
                or keyword in expense["category"].lower()):

            print(
                expense["date"],
                "|",
                expense["description"],
                "| ₹",
                expense["amount"],
                "|",
                expense["category"]
            )
            found = True

    if not found:
        print("No matching expenses found.")


# 8. DELETE AN EXPENSE

def delete_expense():
    if not expenses:
        print("No expenses available to delete.")
        return

    view_expenses()

    try:
        number = int(input("Enter expense number to delete: "))

        if number < 1 or number > len(expenses):
            print("Invalid expense number.")
            return

        removed = expenses.pop(number - 1)
        save_expenses()

        print(
            removed["description"],
            "deleted successfully!"
        )

    except ValueError:
        print("Please enter a valid number.")


# 9. MONTHLY SPENDING SUMMARY

def monthly_summary():
    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month. Use YYYY-MM, for example 2026-11.")
        return

    monthly_expenses = [
        expense for expense in expenses
        if expense["date"] != "Earlier entry"
        and expense["date"].startswith(month)
    ]

    if not monthly_expenses:
        print("No expenses found for this month.")
        return

    total = sum(
        expense["amount"] for expense in monthly_expenses
    )

    print("\n--- MONTHLY SUMMARY ---")
    print("Month:", month)
    print("Number of expenses:", len(monthly_expenses))
    print("Total spending: ₹", round(total, 2))


# 10. MAIN MENU

def main():
    load_expenses()

    while True:
        print("\n================================")
        print("     STUDENT EXPENSE TRACKER")
        print("================================")

        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total Spending")
        print("4. Category-wise Spending")
        print("5. Search Expenses")
        print("6. Delete Expense")
        print("7. Monthly Summary")
        print("8. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_spending()

        elif choice == "4":
            category_summary()

        elif choice == "5":
            search_expenses()

        elif choice == "6":
            delete_expense()

        elif choice == "7":
            monthly_summary()

        elif choice == "8":
            print("Thank you for using Student Expense Tracker!")
            break

        else:
            print("Invalid choice. Please select 1 to 8.")


# START THE PROGRAM

if __name__ == "__main__":
    main()
