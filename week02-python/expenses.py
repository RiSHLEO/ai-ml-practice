from dataclasses import dataclass, field
from datetime import date
from collections import defaultdict

@dataclass
class Expense:
    description: str
    amount: float
    category: str = "other"
    spent_on: date = field(default_factory=date.today)

    def __post_init__(self):
        if self.amount <= 0:
            raise ValueError("Amount is negative")
        self.category = self.category.lower()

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
    
if __name__ == "__main__":
    log = ExpenseLog()
    log.add(Expense("Lunch", 250, "Food"))
    log.add(Expense("Bus", 50, "travel"))
    log.add(Expense("Dinner", 200, "food"))
    log.add(Expense("Train", 150, "Travel"))
    print(log.total())          # 650
    print(log.by_category())    # {'food': 450, 'travel': 200}
    print(log.biggest())        # Expense(description='Lunch', amount=250, ...)
    try:
        Expense("Refund", -10)
    except ValueError as e:
        print("Error:", e)