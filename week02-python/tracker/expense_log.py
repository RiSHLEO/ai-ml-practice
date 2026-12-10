import json
from collections import defaultdict
from dataclasses import asdict
from datetime import date
from pathlib import Path

from models import Expense


class ExpenseNotFoundError(KeyError):
    pass


class ExpenseLog:
    def __init__(self) -> None:
        self.expenses: list[Expense] = []

    def __len__(self) -> int:                                   # NEW
        return len(self.expenses)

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

    def remove(self, description: str) -> None:
        for expense in self.expenses:
            if expense.description == description:
                self.expenses.remove(expense)
                return
        raise ExpenseNotFoundError(f"No expense called {description!r}")

    def save(self, path: Path) -> None:                         # NEW
        """Write every expense to a JSON file."""
        records = []
        for expense in self.expenses:
            record = asdict(expense)
            record["spent_on"] = expense.spent_on.isoformat()
            records.append(record)

        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(records, indent=2), encoding="utf-8")

    @classmethod                                                 # NEW
    def load(cls, path: Path) -> "ExpenseLog":
        """Create an ExpenseLog from a JSON file."""
        records = json.loads(path.read_text(encoding="utf-8"))

        expense_log = cls()
        for record in records:
            record["spent_on"] = date.fromisoformat(record["spent_on"])
            expense_log.add(Expense(**record))
        return expense_log