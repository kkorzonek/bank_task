from bank.client import Client
from bank.transaction import Transfer
from utils.id_utils import IdUtils

from datetime import datetime

# nie powinien być statyczny, ale zostawiam
class Bank:
    clients = {}
    id_generator = IdUtils.id_generator()

    @classmethod
    def add_client(cls, name, initial_balance=0):
        new_client = cls._add_client(name)
        if initial_balance > 0:
            new_client.deposit(initial_balance)
        return new_client

    @classmethod
    def _add_client(cls, name):
        new_client_id = next(cls.id_generator)
        new_client = Client(new_client_id, name)
        cls.clients[new_client_id] = new_client
        return new_client

    @classmethod
    def get_client(cls, id):
        if id in cls.clients:
            return cls.clients[id]
        else:
            raise ValueError("Client does not exist")

    @classmethod
    def clients_balances(cls):
        return "\n".join([f'{c.id} - {c.balance}' for c in cls.clients.values()])


    @classmethod
    def transfer(cls, amount, sender_id, receiver_id):
        try:
            sender = cls.get_client(sender_id)
        except ValueError:
            raise ValueError("Sender does not exist")
        try:
            receiver = cls.get_client(receiver_id)
        except ValueError:
            raise ValueError("receiver does not exist")

        sender.check_if_transfer_valid(amount)
        sender_transfer = Transfer(-amount, datetime.now(), receiver_id)
        receiver_transfer = Transfer(amount, datetime.now(), sender_id)
        sender.apply_transaction(sender_transfer)
        receiver.apply_transaction(receiver_transfer)

    @classmethod
    def get_description(cls):
        summary = f"client number: {len(cls.clients)}\n{cls.clients_balances()}"
        mid = "\n******\n"
        details = "\n***\n".join(map(str, cls.clients.values()))
        return summary + mid + details

    @classmethod
    def clean(cls):
        cls.clients = {}