import csv
import os

expenses = []


# -----------------------------
# Load Existing Expenses
# -----------------------------
def load_expenses():
    if os.path.exists("expenses.csv"):
        with open("expenses.csv", "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                expenses.append({
                    "category": row["Category"],
                    "amount": float(row["Amount"])
                })


# -----------------------------
# Save Expenses
# -----------------------------
def save_expenses():

    with open("expenses.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["Category", "Amount"])

        for expense in expenses:
            writer.writerow([
                expense["category"],
                expense["amount"]
            ])


# -----------------------------
# Add Expense
# -----------------------------
def add_expense():

    print("\nAdd New Expense")

    category = input("Category (Food/Travel/Shopping/etc): ")

    while True:

        try:

            amount = float(input("Amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            expenses.append({
                "category": category,
                "amount": amount
            })

            print("Expense Added Successfully.")

            break

        except ValueError:
            print("Invalid amount.")


# -----------------------------
# View All Expenses
# -----------------------------
def view_expenses():

    if not expenses:
        print("\nNo expenses found.")
        return

    print("\n------ Expense List ------")

    for i, expense in enumerate(expenses, start=1):

        print(
            f"{i}. "
            f"{expense['category']:<15}"
            f"Rs. {expense['amount']:.2f}"
        )


# -----------------------------
# Summary
# -----------------------------
def expense_summary():

    if not expenses:
        print("\nNo expenses available.")
        return

    amounts = [expense["amount"] for expense in expenses]

    total = sum(amounts)

    highest = max(amounts)

    lowest = min(amounts)

    print("\n------ Summary ------")

    print(f"Number of Expenses : {len(expenses)}")
    print(f"Total Spent        : Rs. {total:.2f}")
    print(f"Highest Expense    : Rs. {highest:.2f}")
    print(f"Lowest Expense     : Rs. {lowest:.2f}")


# -----------------------------
# Category Report
# -----------------------------
def category_report():

    if not expenses:
        print("\nNo expenses available.")
        return

    report = {}

    for expense in expenses:

        category = expense["category"]

        report[category] = report.get(category, 0) + expense["amount"]

    print("\n------ Category Report ------")

    for category, amount in report.items():

        print(f"{category:<15} Rs. {amount:.2f}")


# -----------------------------
# Delete Expense
# -----------------------------
def delete_expense():

    if not expenses:
        print("\nNo expenses available.")
        return

    view_expenses()

    try:

        choice = int(input("\nEnter expense number to delete: "))

        if 1 <= choice <= len(expenses):

            removed = expenses.pop(choice - 1)

            print(
                f"Deleted "
                f"{removed['category']} "
                f"(Rs. {removed['amount']:.2f})"
            )

        else:
            print("Invalid number.")

    except ValueError:
        print("Invalid input.")


# -----------------------------
# Main Menu
# -----------------------------
def menu():

    load_expenses()

    while True:

        print("\n")
        print("=" * 40)
        print("      EXPENSE TRACKER")
        print("=" * 40)
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Expense Summary")
        print("4. Category Report")
        print("5. Delete Expense")
        print("6. Save Expenses")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            expense_summary()

        elif choice == "4":
            category_report()

        elif choice == "5":
            delete_expense()

        elif choice == "6":
            save_expenses()
            print("Expenses saved successfully.")

        elif choice == "7":
            save_expenses()
            print("Thank you for using Expense Tracker.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()