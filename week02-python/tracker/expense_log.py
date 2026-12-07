from collections import defaultdict

class ExpenseLog:
    def __init__(self):
        self.expenses = []
        
    def add(self, expense):
        self.expenses.append(expense)

    def total(self):
        return sum(e.amount for e in self.expenses)

    def by_category(self):
        totals = defaultdict(float)
        for e in self.expenses:
            totals[e.category] += e.amount
        return dict(totals)
    
    def biggest(self):
        return max(self.expenses, key=lambda e: e.amount)