from bank.transaction import Transaction

from datetime import datetime
from textwrap import dedent

class Client:

    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.transactions = []
        self._balance = 0

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        self._check_if_deposit_valid(amount)
        transaction = Transaction(amount, datetime.now())
        self.apply_transaction(transaction)

    def withdraw(self, amount):
        self._check_if_debit_valid(amount)
        transaction = Transaction(-amount, datetime.now())
        self.apply_transaction(transaction)

    def apply_transaction(self, transaction):
        self._balance += transaction.amount
        self.transactions.append(transaction)


    def _check_if_deposit_valid(self, amount):
        if amount < 0:
            raise ValueError("Deposit amount cannot be negative")

    def _check_if_debit_valid(self, amount):
        if amount > self.balance:
            raise ValueError("Withdrawn amount cannot be greater than balance")
        if amount < 0:
            raise ValueError("Withdrawn amount should be positive")

    def check_if_transfer_valid(self, amount):
        self._check_if_debit_valid(amount)
        self._check_if_deposit_valid(amount)

    def __str__(self):
        transactions_str = "\n".join([str(t) for t in self.transactions])
        return  (
            f"Client {self.name} -- {self.id}\n"
            f"Balance: {self.balance}\n\n"
            f"Transactions:\n"
            f"{transactions_str}"
        )