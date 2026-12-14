from bank.transaction import Transaction
from datetime import datetime

class TestTransaction:

    def test_transaction_deposit(self):
        transaction = Transaction(100, datetime.now())
        assert transaction.transaction_type == "deposit"

    def test_transaction_withdraw(self):
        transaction = Transaction(-100, datetime.now())
        assert transaction.transaction_type == "withdraw"

    def test_str(self):
        date = datetime.strptime("2026-12-10 12:34", "%Y-%m-%d %H:%M")
        transaction = Transaction(100, date)
        assert str(transaction) == "deposit -- 100 (2026-12-10 12:34:00)"