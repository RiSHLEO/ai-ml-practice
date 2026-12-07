from expense_log import ExpenseLog
from parsing import parse_expense

lines = [
    "Lunch,250,food",
    "Bus,50,travel",
    "Coffee,abc,food",
    "Refund,-30,other",
    "Dinner",
    "Train,150,travel",
]

if __name__ == "__main__":
    log = ExpenseLog()
    added = 0
    failed = 0

    for line in lines:
        try:
            expense = parse_expense(line)
        except ValueError as e:
            print(f"skipped {line!r}: {e}")
            failed += 1
        else:
            log.add(expense)
            added += 1

    print(f"Added {added}, failed {failed}")
    print("Total:", log.total())
    print("By category:", log.by_category())
    print("Biggest:", log.biggest())