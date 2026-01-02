# -----------------------------------------
# Simple Python Budget Planner (CLI version)
# Author: Hafsa
# -----------------------------------------

def display_menu():
    print("\n===== Budget Planner =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Summary")
    print("4. Save Budget to File")
    print("5. Exit")
    print("==========================")

def add_income(incomes):
    source = input("Enter income source: ")
    amount = float(input("Enter amount: $"))
    incomes.append({"source": source, "amount": amount})
    print(f"Income added: {source} - ${amount:.2f}")

def add_expense(expenses):
    category = input("Enter expense category: ")
    amount = float(input("Enter amount: $"))
    expenses.append({"category": category, "amount": amount})
    print(f"Expense added: {category} - ${amount:.2f}")

def view_summary(incomes, expenses):
    total_income = sum(i["amount"] for i in incomes)
    total_expenses = sum(e["amount"] for e in expenses)
    balance = total_income - total_expenses

    print("\n===== Budget Summary =====")
    print(f"Total Income:   ${total_income:.2f}")
    print(f"Total Expenses: ${total_expenses:.2f}")
    print(f"Balance:        ${balance:.2f}")

    if balance > 0:
        print("You are under budget. Great job!")
    elif balance < 0:
        print("You are over budget. Be careful!")
    else:
        print("You broke even this period.")

def save_to_file(incomes, expenses):
    filename = "budget_report.txt"
    with open(filename, "w") as file:
        file.write("===== Budget Report =====\n\n")
        file.write("Income:\n")
        for i in incomes:
            file.write(f"- {i['source']}: ${i['amount']:.2f}\n")

        file.write("\nExpenses:\n")
        for e in expenses:
            file.write(f"- {e['category']}: ${e['amount']:.2f}\n")

        total_income = sum(i["amount"] for i in incomes)
        total_expenses = sum(e["amount"] for e in expenses)
        balance = total_income - total_expenses

        file.write("\nSummary:\n")
        file.write(f"Total Income:   ${total_income:.2f}\n")
        file.write(f"Total Expenses: ${total_expenses:.2f}\n")
        file.write(f"Balance:        ${balance:.2f}\n")

    print(f"Budget saved to {filename}")

def main():
    incomes = []
    expenses = []

    while True:
        display_menu()
        choice = input("Choose an option (1-5): ")

        if choice == "1":
            add_income(incomes)
        elif choice == "2":
            add_expense(expenses)
        elif choice == "3":
            view_summary(incomes, expenses)
        elif choice == "4":
            save_to_file(incomes, expenses)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()

