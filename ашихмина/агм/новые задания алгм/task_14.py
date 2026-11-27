class Account:
    """Банковский счёт с приватным балансом."""

    def __init__(self, balance=0.0):
        if balance < 0:
            raise ValueError("Начальный баланс не может быть отрицательным")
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
        return f"Счёт: {self.__balance:.2f}"


class CreditAccount(Account):
    """Кредитный счёт: лимит и доступность."""

    def __init__(self, balance=0.0, limit=0.0):
        super().__init__(balance)  # инициализация базовой части
        self.limit = limit  # собственный атрибут

    def available(self):
        """Возвращает balance + limit."""
        return self.balance + self.limit

    def check_private_access(self):
        """Демонстрация name mangling: self.__balance в наследнике не виден."""
        # self.__balance внутри класса CreditAccount переименовывается
        # в _CreditAccount__balance — такого атрибута нет, будет AttributeError
        return self.__balance


credit = CreditAccount(1000, limit=5000)

try:
    credit.check_private_access()  # AttributeError: _CreditAccount__balance
except AttributeError as e:
    print("AttributeError:", e)

credit.deposit(500)
credit.withdraw(200)
print(credit.available())
print(credit.balance)
