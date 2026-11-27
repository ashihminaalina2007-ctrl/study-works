class Account:
    """Базовый класс счёта: приватный баланс и методы."""

    def __init__(self, owner, balance=0.0):
        if balance < 0:
            raise ValueError("Начальный баланс не может быть отрицательным")
        self.owner = owner
        self.__balance = float(balance)

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        if amount > self.__balance:
            raise ValueError("Недостаточно средств")
        self.__balance -= amount

    def __str__(self):
        return f"Счёт ({self.owner}): {self.__balance:.2f} руб."


class SavingsAccount(Account):
    """Накопительный счёт: добавляет ставку и начисление процентов."""

    def __init__(self, owner, balance=0.0, rate=0.05):
        super().__init__(owner, balance)  # инициализация базовой части
        if rate <= 0:
            raise ValueError("Ставка должна быть положительной")
        self.__rate = rate

    def add_interest(self):
        interest = self.balance * self.__rate  # чтение через свойство базового
        self.deposit(interest)  # изменение только через метод базового
        return interest

    def __str__(self):
        return super().__str__() + f" | ставка {self.__rate:.0%}"


class VipSavingsAccount(SavingsAccount):
    """VIP-накопительный счёт: повышенная ставка по умолчанию."""

    def __init__(self, owner, balance=0.0, rate=0.1):
        # два уровня вверх по цепочке наследования
        super().__init__(owner, balance, rate)

    def add_loyalty_bonus(self, amount=1000.0):
        self.deposit(amount)  # только через метод базового класса

    def __str__(self):
        return super().__str__() + " | VIP"


accounts = [
    SavingsAccount("Иванов И. И.", 10000, rate=0.07),
    Account("Петров П. П.", 5000),
    VipSavingsAccount("Сидоров С. С.", 20000, rate=0.09),
]

for acc in accounts:
    if isinstance(acc, SavingsAccount):
        acc.add_interest()

for acc in accounts:
    if isinstance(acc, VipSavingsAccount):
        acc.add_loyalty_bonus()

for acc in accounts:
    print(acc)
