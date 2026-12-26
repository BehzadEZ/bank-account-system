class BankAccount:
    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self.is_active = is_active
        self._history = []
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("Account is blocked.")
        if value < 0:
            raise ValueError("Balance cannot be negative.")
        self._balance = value

    @property
    def history(self):
        return self._history.copy()

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self.balance += amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        self.balance -= amount
        self._history.append(f"Withdraw: {amount}")

    def account_close(self):
        self.is_active = False

    def __len__(self): 
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index] 

    def __str__(self):
        return f"Account: {self.owner} | Balance: {self.balance} Toman"

    def __repr__(self): 
        return f"BankAccount({self.owner!r}, {self.balance})"

    def __eq__(self, other):
        return self.balance == other.balance

    def __lt__(self, other):
        return self.balance < other.balance

    def __add__(self, other):
        name = f"{self.owner} & {other.owner}"
        return BankAccount(name, self.balance + other.balance)

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    def __float__(self):
        return float(self.balance) 

    def __bool__(self):
        return self.is_active and self.balance > 0


def main():
    account = BankAccount("Ali", 5000)
    print(account)
    print(repr(account))

    account.deposit(2000)
    account.withdraw(1000)
    print("Transaction history:", account.history)
    print("Number of transactions:", len(account))
    print("First transaction:", account[0])

    try:
        account.balance = -500
    except ValueError as e:
        print("Error:", e)  

    try:
        account.withdraw(100000)
    except ValueError as e:
        print("Error:", e)

    acc2 = BankAccount("Reza", 3000)
    print(acc2)

    print("Equal balances:", account == acc2)
    print("First account has a higher balance:", account > acc2)

    acc3 = account + acc2
    print(acc3)
    acc3 += 1000
    print(acc3)

    account.account_close()

    try:
        account.deposit(500)
    except ValueError as e:
        print("Error:", e)

    print("Balance as float:", float(account))

    if account:
        print("Account is active and has a positive balance.")
    else:
        print("Account is inactive or has no balance.")


if __name__ == "__main__":
    main()