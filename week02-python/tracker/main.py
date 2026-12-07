from models import Expense
from expense_log import ExpenseLog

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