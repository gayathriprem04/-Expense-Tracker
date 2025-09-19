import json
import os

class ExpenseTracker:
    def __init__(self, filename="expenses.json"):
        self.filename = filename
        self.expenses = self.load_expenses()

    def load_expenses(self):
        """Load expenses from the file, if it exists."""
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as file:
                return json.load(file)
        return []

    def save_expenses(self):
        """Save expenses to the file."""
        with open(self.filename, 'w') as file:
            json.dump(self.expenses, file, indent=4)

    def add_expense(self, description, amount, category):
        """Add a new expense."""
        expense = {
            "description": description,
            "amount": amount,
            "category": category
        }
        self.expenses.append(expense)
        self.save_expenses()
        print(f"Expense '{description}' of ${amount} in category '{category}' added.")

    def remove_expense(self, description):
        """Remove an expense by description."""
        for expense in self.expenses:
            if expense['description'].lower() == description.lower():
                self.expenses.remove(expense)
                self.save_expenses()
                print(f"Expense '{description}' removed.")
                return
        print(f"No expense found with description '{description}'.")

    def show_expenses(self):
        """Display all expenses."""
        if not self.expenses:
            print("No expenses recorded yet.")
        else:
            print("\nYour Expenses:")
            total = 0
            for expense in self.expenses:
                print(f"Description: {expense['description']} | Amount: ${expense['amount']} | Category: {expense['category']}")
                total += expense['amount']
            print(f"\nTotal Expenses: ${total:.2f}")

    def calculate_total(self):
        """Calculate the total expenses."""
        return sum(expense['amount'] for expense in self.expenses)

    def summary_by_category(self):
        """Show expenses summarized by category."""
        category_summary = {}
        for expense in self.expenses:
            category = expense['category']
            category_summary[category] = category_summary.get(category, 0) + expense['amount']

        print("\nExpense Summary by Category:")
        for category, total in category_summary.items():
            print(f"{category}: ${total:.2f}")
def expense_tracker_app():
    tracker = ExpenseTracker()

    while True:
        print("\nExpense Tracker App")
        print("1. Add an expense")
        print("2. Remove an expense")
        print("3. Show all expenses")
        print("4. Calculate total expenses")
        print("5. Show expense summary by category")
        print("6. Quit")

        choice = input("Choose an option: ").strip()

        if choice == '1':
            description = input("Enter expense description: ")
            try:
                amount = float(input("Enter expense amount: $"))
                category = input("Enter expense category (e.g., Food, Transport): ")
                tracker.add_expense(description, amount, category)
            except ValueError:
                print("Invalid amount. Please enter a number.")
        elif choice == '2':
            description = input("Enter the expense description to remove: ")
            tracker.remove_expense(description)
        elif choice == '3':
            tracker.show_expenses()
        elif choice == '4':
            total = tracker.calculate_total()
            print(f"Total Expenses: ${total:.2f}")
        elif choice == '5':
            tracker.summary_by_category()
        elif choice == '6':
            print("Exiting Expense Tracker App.")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    expense_tracker_app()
