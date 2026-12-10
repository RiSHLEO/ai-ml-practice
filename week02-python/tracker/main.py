import logging
from pathlib import Path

from expense_log import ExpenseLog
from parsing import parse_expense

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "data" / "expenses.json"

lines = [
    "Lunch,250,food",
    "Bus,50,travel",
    "Coffee,abc,food",
    "Refund,-30,other",
    "Dinner",
    "Train,150,travel",
]


def main() -> None:
    try:
        expense_log = ExpenseLog.load(DATA_FILE)
    except FileNotFoundError:
        logger.info("No saved data at %s, starting a new log", DATA_FILE)
        expense_log = ExpenseLog()
    except ValueError as e:
        logger.error("Could not read %s: %s. Not saving, to protect the file.", DATA_FILE, e)
        return

    print(f"Loaded {len(expense_log)} expenses")

    added = 0
    failed = 0
    for line in lines:
        try:
            expense = parse_expense(line)
        except ValueError as e:
            logger.warning("Skipped %r: %s", line, e)
            failed += 1
        else:
            expense_log.add(expense)
            added += 1

    print(f"Added {added}, failed {failed}")
    print("Total:", expense_log.total())

    expense_log.save(DATA_FILE)
    logger.info("Saved %d expenses to %s", len(expense_log), DATA_FILE)


if __name__ == "__main__":
    main()