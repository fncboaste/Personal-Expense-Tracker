class Expense:
    def __init__(self, expense_id, title, amount, category, date):
        self.expense_id = expense_id
        self.title = title
        self.amount = amount
        self.category = category
        self.date = date

    def to_list(self):
        return [
            self.expense_id,
            self.title,
            self.amount,
            self.category,
            self.date
        ]