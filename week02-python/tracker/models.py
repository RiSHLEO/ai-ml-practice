from dataclasses import dataclass, field
from datetime import date

@dataclass
class Expense:
    description: str
    amount: float
    category: str = "other"
    spent_on: date = field(default_factory=date.today)

    def __post_init__(self):
        if self.amount <= 0:
            raise ValueError("Amount must be positive")
        self.category = self.category.lower()