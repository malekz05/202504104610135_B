expenses = []

def add_expense():
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))

    expense = {
        "id": len(expenses) + 1,
        "name": name,
        "amount": amount
    }

    expenses.append(expense)
    print("✅ Expense added successfully!\n")


def view_expenses():
    if not expenses:
        print("⚠️ No expenses found.\n")
        return

    print("\n📋 Expense List:")
    for exp in expenses:
        print(f"ID: {exp['id']} | Name: {exp['name']} | Amount: ₹{exp['amount']}")
    print()

def update_expense():
    view_expenses()
    try:
        eid = int(input("Enter ID to update: "))
    except:
        print(" Invalid input\n")
        return

    for exp in expenses:
        if exp["id"] == eid:
            exp["name"] = input("Enter new name: ")
            exp["amount"] = float(input("Enter new amount: "))
            print("✅ Expense updated successfully!\n")
            return

    print(" Expense not found.\n")


def delete_expense():
    view_expenses()
    try:
        eid = int(input("Enter ID to delete: "))
    except:
        print(" Invalid input\n")
        return

    for exp in expenses:
        if exp["id"] == eid:
            expenses.remove(exp)
            print("🗑️ Expense deleted successfully!\n")
            return

    print(" Expense not found.\n")


def menu():
    while True:
        print("==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Update Expense")
        print("4. Delete Expense")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            update_expense()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print(" Invalid choice. Try again.\n")

menu()