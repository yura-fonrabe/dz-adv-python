""" Модуль объявления классов """


class BankAccount():
    count: int = 0

    def __init__(self, owner: str, acc_number: int, balance: float = 0) -> None:
        self.owner = owner
        self.acc_number = acc_number
        self.balance = max(balance, 0)
        BankAccount.count += 1

    def deposit(self, amount: float):
        if amount > 0:
            self.balance += amount

    def withdraw(self, amount:float):
        if amount > self.balance or amount <= 0:
            return False
        self.balance -= amount
        return True

    def transfer_to(self, other_account: "BankAccount", amount: float):
        if self.withdraw(amount):
            other_account.deposit(amount)
            return True
        else:
            return False

    def info(self):
        return f"Счет № {self.acc_number} : Владелец: {self.owner} -  баланс = {self.balance}"

    @classmethod
    def get_accounts_created(cls):
        return cls.count
    