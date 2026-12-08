from expense_log import ExpenseLog, ExpenseNotFoundError
from parsing import parse_expense
from pathlib import Path
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s"
)

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "data" / "expenses.txt"

lines = [
    "Lunch,250,food",
    "Bus,50,travel",
    "Coffee,abc,food",
    "Refund,-30,other",
    "Dinner",
    "Train,150,travel",
]

def main() -> None:

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    DATA_FILE.write_text("\n".join(lines), encoding="utf-8")

    try:
        file_lines = DATA_FILE.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        logger.error("No data file at %s", DATA_FILE)
        return

    logger.info("Loaded %d lines", len(file_lines))
    log = ExpenseLog()
    added = 0
    failed = 0

    for line in file_lines:
        try:
            expense = parse_expense(line)
        except ValueError as e:
            logger.warning("Skipped %r: %s", line, e)
            failed += 1
        else:
            log.add(expense)
            added += 1

    print(f"Added {added}, failed {failed}")
    print("Total:", log.total())
    print("By category:", log.by_category())
    print("Biggest:", log.biggest())
    print("\nRemoving 'Bus'...")
    log.remove("Bus")
    print("Total after removing Bus:", log.total())

    try:
        log.remove("Taxi")
    except ExpenseNotFoundError as e:
        print("Error:", e)

if __name__ == "__main__":
    main()