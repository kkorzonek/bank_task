class Transaction:

    def __init__(self, amount, date):
        self.amount = amount
        self.date = date

    @property
    def transaction_type(self):
        if self.amount >= 0:
            return "deposit"
        else:
            return "withdraw"

    def __str__(self):
        return f'{self.transaction_type} -- {self.amount} ({self.date})'


class Transfer(Transaction):
    
    def __init__(self, amount, date, other_party_id):
        super().__init__(amount, date)
        self.other_party_id = other_party_id

    @property
    def transaction_type(self):
        if self.amount >= 0:
            return "incoming transfer"
        else:
            return "outcoming transfer"

    def _type_description(self):
        if self.amount >= 0:
            return "incoming transfer from"
        else:
            return "outcoming transfer to"

    def __str__(self):
        return f'{self._type_description()} {self.other_party_id} -- {self.amount} ({self.date})'
