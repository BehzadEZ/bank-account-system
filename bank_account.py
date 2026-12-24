class BankAccount:
    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        # is_active باید قبل از balance باشه چون setter ازش استفاده می‌کنه
        self.is_active = is_active
        self._history = []
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("حساب مسدود است")
        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")
        self._balance = value

    @property
    def history(self):
        # کپی برمی‌گردونیم که لیست اصلی از بیرون تغییر نکنه
        return self._history.copy()

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ واریز باید بیشتر از صفر باشد")
        self.balance += amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید بیشتر از صفر باشد")
        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")
        self.balance -= amount
        self._history.append(f"Withdraw: {amount}")

    def account_close(self):
        self.is_active = False

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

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
    # ۱. ساخت حساب
    account = BankAccount("Ali", 5000)
    print(account)
    print(repr(account))

    # ۲. واریز، برداشت و تاریخچه
    account.deposit(2000)
    account.withdraw(1000)
    print(account.history)
    print("تعداد تراکنش‌ها:", len(account))
    print("اولین تراکنش:", account[0])

    # ۳. موجودی منفی
    try:
        account.balance = -500
    except ValueError as e:
        print("خطا:", e)

    # برداشت بیشتر از موجودی
    try:
        account.withdraw(100000)
    except ValueError as e:
        print("خطا:", e)

    # ۴. حساب دوم
    acc2 = BankAccount("Reza", 3000)
    print(acc2)

    # ۵. مقایسه
    print(account == acc2)
    print(account > acc2)

    # ۶. جمع دو حساب
    acc3 = account + acc2
    print(acc3)
    acc3 += 1000
    print(acc3)

    # ۷. غیرفعال کردن حساب
    account.account_close()
    try:
        account.deposit(500)
    except ValueError as e:
        print("خطا:", e)

    # ۸. تبدیل به float و وضعیت منطقی
    print(float(account))
    if account:
        print("حساب فعال است و موجودی دارد")
    else:
        print("حساب غیرفعال است یا موجودی ندارد")


if __name__ == "__main__":
    main()