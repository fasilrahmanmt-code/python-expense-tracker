import os

expenses = []
FILE_NAME = "expenses.txt"


# Load Expenses
def load_expenses():

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:

            for line in file:
                amount, category, date = line.strip().split("|")

                expenses.append({
                    "amount": float(amount),
                    "category": category,
                    "date": date
                })


# Add Expense
def add_expense():

    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    date = input("Enter date (YYYY-MM-DD): ")

    expense = {
        "amount": amount,
        "category": category,
        "date": date
    }

    expenses.append(expense)

    print("\nExpense added successfully! ✅")


# Display Expenses
def display_expenses(data):

    if not data:
        print("\nNo expenses found!")
        return

    print("\n---- All Expenses ----")
    print(f"{'Amount':<12}{'Category':<15}{'Date'}")
    print("-" * 35)

    for expense in data:

        print(
            f"{expense['amount']:<12}"
            f"{expense['category']:<15}"
            f"{expense['date']}"
        )


# View All Expenses
def view_expenses():

    display_expenses(expenses)


# Search Expenses
def search_expenses():

    choice = input("Search by category or date? (c/d): ").lower()

    results = []

    if choice == "c":

        category = input("Enter category: ").lower()

        for expense in expenses:

            if expense["category"].lower() == category:
                results.append(expense)

    elif choice == "d":

        date = input("Enter date (YYYY-MM-DD): ")

        for expense in expenses:

            if expense["date"] == date:
                results.append(expense)

    else:
        print("Invalid choice!")
        return

    print("\n---- Search Results ----")
    print(f"{'Amount':<12}{'Category':<15}{'Date'}")
    print("-" * 35)

    if results:

        for expense in results:

            print(
                f"{expense['amount']:<12}"
                f"{expense['category']:<15}"
                f"{expense['date']}"
            )

    else:
        print("No expenses found!")


# Show Total Spent
def show_total():

    total = 0

    for expense in expenses:
        total += expense["amount"]

    print(f"\n💰 Total Spent: {total:.1f}")


# Save Expenses
def save_expenses():

    with open(FILE_NAME, "w") as file:

        for expense in expenses:

            file.write(
                f"{expense['amount']}|"
                f"{expense['category']}|"
                f"{expense['date']}\n"
            )


# Main Program
load_expenses()

while True:

    print("\n===== Personal Expense Tracker =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search Expenses")
    print("4. Show Total Spent")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        add_expense()

    elif choice == "2":

        view_expenses()

    elif choice == "3":

        search_expenses()

    elif choice == "4":

        show_total()

    elif choice == "5":

        save_expenses()

        print("Goodbye! Data saved to expenses.txt ✅")
        break

    else:

        print("Invalid choice! Try again.")
