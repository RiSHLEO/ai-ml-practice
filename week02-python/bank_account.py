class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0: 
            raise ValueError("Deposit must be positive") 
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount

    def __repr__(self):
        return f"{type(self).__name__}(owner={self.owner!r}, balance={self.balance})"

class SavingsAccount(BankAccount):
    def __init__(self, owner, balance=0, rate=0.05):
        super().__init__(owner, balance)
        self.rate = rate

    def add_interest(self):
        self.balance += self.balance * self.rate

if __name__ == "__main__":
    acc = SavingsAccount("Rish", 100)
    acc.deposit(50)
    acc.withdraw(30)
    acc.add_interest()
    print(acc)            # balance should be 126.0
    try:
        acc.withdraw(1000)
    except ValueError as e:
        print("Error:", e)