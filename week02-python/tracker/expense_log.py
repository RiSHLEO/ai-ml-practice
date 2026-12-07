from collections import defaultdict
from models import Expense

class ExpenseLog:
    def __init__(self) -> None:
        self.expenses: list[Expense] = []
        
    def add(self, expense: Expense) -> None:
        self.expenses.append(expense)

    def total(self) -> float:
        return sum(e.amount for e in self.expenses)

    def by_category(self) -> dict[str, float]:
        totals = defaultdict(float)
        for e in self.expenses:
            totals[e.category] += e.amount
        return dict(totals)
    
    def biggest(self) -> Expense | None:
        if not self.expenses:
            return None
        return max(self.expenses, key=lambda e: e.amount)