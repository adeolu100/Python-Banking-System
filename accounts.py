from abc import ABC, abstractmethod

class BankAccount(ABC):
    def __init__(self, account_number, owner, opening_balance = 0):
        self.account_number = account_number
        self.owner = owner
        self.__balance = opening_balance
        self.transactions = []

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount mut e greater than zero.")
        self.__balance += amount
        self.transactions.append({
            "type": "Deposit",
            "amount": amount,
            "balance": self.__balance
        })
        print(f"Successfully deposited ₦{amount:,.2f}")
        
    def _complete_withdrawal(self, amount):
        self.__balance -= amount

        self.transactions.append({
            "type": "Withdrawal",
            "amount": amount,
            "balance": self.__balance
        })

        print(f"Successfully withdrew ₦{amount:,.2f}")

    @abstractmethod
    def withdraw(self, amount):
        pass

class SavingsAccount(BankAccount):
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be greater than zero.")

        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self._complete_withdrawal(amount)

class CurrentAccount(BankAccount):
    def __init__(self, account_number, owner, opening_balance=0,
                 overdraft_limit=50000):
        super().__init__(account_number, owner, opening_balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be greater than zero.")

        if amount > self.balance + self.overdraft_limit:
            raise ValueError("Overdraft limit exceeded.")
        self._complete_withdrawal(amount)
