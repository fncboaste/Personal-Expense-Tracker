import csv
import os
from datetime import datetime
from expense import Expense


class ExpenseTracker:
    def __init__(self):
        self.expenses = []
        self.filename = "expenses.csv"
        self.load_data()

    def load_data(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r", newline="") as file:
                reader = csv.reader(file)
                next(reader, None)  # Skip header
                for row in reader:
                    if len(row) == 5:
                        self.expenses.append(
                            Expense(int(row[0]), row[1], float(row[2]), row[3], row[4])
                        )

    def save_data(self):
        with open(self.filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Title", "Amount", "Category", "Date"])
            for expense in self.expenses:
                writer.writerow(expense.to_list())

    def generate_id(self):
        if not self.expenses:
            return 101
        return max(exp.expense_id for exp in self.expenses) + 1

    def add_expense(self):
        title = input("Enter Expense Title: ")

        while True:
            try:
                amount = float(input("Enter Expense Amount: "))
                break
            except ValueError:
                print("Invalid amount! Enter a number.")

        category = input("Enter Expense Category: ")

        date = input("Enter Date (DD-MM-YYYY) or press Enter for today: ")

        if date == "":
            date = datetime.now().strftime("%d-%m-%Y")
        else:
            try:
                datetime.strptime(date, "%d-%m-%Y")
            except ValueError:
                print("Invalid date format.")
                return

        expense = Expense(
            self.generate_id(),
            title,
            amount,
            category,
            date
        )

        self.expenses.append(expense)
        print("Expense Added Successfully!")

    def view_expenses(self):
        if not self.expenses:
            print("No expenses found.")
            return

        print("\nID\tTitle\tAmount\tCategory\tDate")
        print("-" * 60)

        for e in self.expenses:
            print(
                f"{e.expense_id}\t{e.title}\t₹{e.amount:.2f}\t{e.category}\t{e.date}"
            )

    def search_expense(self):
        try:
            expense_id = int(input("Enter Expense ID: "))
        except ValueError:
            print("Invalid ID")
            return

        for e in self.expenses:
            if e.expense_id == expense_id:
                print(
                    f"\nID: {e.expense_id}\nTitle: {e.title}\nAmount: ₹{e.amount:.2f}\nCategory: {e.category}\nDate: {e.date}"
                )
                return

        print("Expense not found.")

    def update_expense(self):
        try:
            expense_id = int(input("Enter Expense ID to update: "))
        except ValueError:
            print("Invalid ID")
            return

        for e in self.expenses:
            if e.expense_id == expense_id:
                e.title = input("New Title: ")

                try:
                    e.amount = float(input("New Amount: "))
                except ValueError:
                    print("Invalid amount")
                    return

                e.category = input("New Category: ")
                print("Expense Updated!")
                return

        print("Expense not found.")

    def delete_expense(self):
        try:
            expense_id = int(input("Enter Expense ID to delete: "))
        except ValueError:
            print("Invalid ID")
            return

        for e in self.expenses:
            if e.expense_id == expense_id:
                self.expenses.remove(e)
                print("Expense Deleted!")
                return

        print("Expense not found.")

    def summary(self):
        total = sum(e.amount for e in self.expenses)

        print("\n====== SUMMARY ======")
        print(f"Total Expense: ₹{total:.2f}")

        categories = {}

        for e in self.expenses:
            categories[e.category] = categories.get(e.category, 0) + e.amount

        print("\nCategory-wise:")
        for cat, amt in categories.items():
            print(f"{cat}: ₹{amt:.2f}")