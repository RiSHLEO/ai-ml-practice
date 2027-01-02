import json
import time       
from pathlib import Path
from extract import extract

FILE = "test_messages.json"
labelled = json.loads((Path(__file__).parent / FILE).read_text(encoding="utf-8"))

FIELDS = ["amount", "shop", "category"]

def same(a, b):
    if isinstance(a, str) and isinstance(b, str):
        return a.strip().lower() == b.strip().lower()
    return a == b

is_expense_correct = 0
expenses = 0                                          # how many real expenses there are
correct = {"amount": 0, "shop": 0, "category": 0}

start = time.perf_counter()   

for label in labelled:
    guess = extract(label["message"])                 # one model call, used for all four fields

    # 1. score is_expense on every message
    if guess.is_expense == label["is_expense"]:
        is_expense_correct += 1
    else:
        print("WRONG is_expense |", label["message"], "| got:", guess.is_expense)

    # 2. not an expense, so there's nothing else to check
    if not label["is_expense"]:
        continue

    # 3. score the other three fields
    expenses += 1
    for field in FIELDS:
        got = getattr(guess, field)
        if same(got, label[field]):
            correct[field] += 1
        else:
            print("WRONG", field, "|", label["message"], "| got:", got, "| expected:", label[field])

seconds = time.perf_counter() - start
print(f"{seconds / len(labelled):.2f} seconds per message")

print(f"is_expense: {is_expense_correct}/{len(labelled)}")
for field in FIELDS:
    print(f"{field}: {correct[field]}/{expenses}")