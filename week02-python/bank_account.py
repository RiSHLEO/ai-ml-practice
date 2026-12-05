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

class Bank:
    def __init__(self, name):
        self.name = name
        self.accounts = {}

    def open_account(self, account):
        if account.owner in self.accounts:
            raise ValueError("Owner already exists")
        self.accounts[account.owner] = account

    def get(self, owner):
        if owner not in self.accounts:
            raise KeyError(f"No account found for {owner!r}")
        return self.accounts[owner]

    def total_deposits(self):
        return sum(account.balance for account in self.accounts.values())

    def transfer(self, from_owner, to_owner, amount):
        source = self.get(from_owner)
        target = self.get(to_owner)
        source.withdraw(amount)
        target.deposit(amount)

    def __repr__(self):
        return f"{type(self).__name__}(name={self.name!r}, accounts={len(self.accounts)})"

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

    bank = Bank("RishBank")
    bank.open_account(BankAccount("Ann", 200))
    bank.open_account(SavingsAccount("Bob", 100))
    bank.transfer("Ann", "Bob", 50)
    print(bank.get("Ann"), bank.get("Bob"))   # Ann 150, Bob 150
    print(bank.total_deposits())              # 300
    try:
        bank.transfer("Ann", "Bob", 1000)
    except ValueError as e:
        print("Error:", e)
    print(bank.get("Ann"))                    # still 150?