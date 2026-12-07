from models import Expense

def parse_expense(line: str) -> Expense:
    words = line.split(",")

    if len(words) != 3:
        raise ValueError(f"Expected 3 parts, got {len(words)}: {line!r}")
    
    item = words[0].strip()
    amount = float(words[1])
    category = words[2].strip()

    if not item or not category:
        raise ValueError(f"Missing item or category: {line!r}")
    
    return Expense(item, amount, category)