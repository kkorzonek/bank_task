import pytest

from bank.bank import Bank

class TestBank:

    def test_add_client(self):
        client = Bank.add_client("Anna")
        assert client.name == "Anna"
        assert client.balance == 0

    def test_add_client_with_balance(self):
        client = Bank.add_client("Anna", 100)
        assert client.name == "Anna"
        assert client.balance == 100

    def test_get_client(self):
        Bank.clean()
        client = Bank.add_client("Anna")
        assert Bank.get_client(client.id).name == "Anna"

    def test_get_client_no_such_id_no_clients(self):
        Bank.clean()
        with pytest.raises(ValueError, match="Client does not exist"):
            Bank.get_client(0)

    def test_get_client_no_such_id(self):
        Bank.clean()
        Bank.add_client("Anna")
        with pytest.raises(ValueError, match="Client does not exist"):
            Bank.get_client(174)

    def test_transfer(self):
        Bank.clean()
        anna = Bank.add_client("Anna", 200)
        bob = Bank.add_client("Bob", 100)
        Bank.transfer(150, anna.id, bob.id)
        Bank.transfer(1, bob.id, anna.id)
        Bank.transfer(1, bob.id, anna.id)
        assert anna.balance == 52
        assert bob.balance == 248

    @pytest.mark.parametrize("amount", [250, -10])
    def test_wrong_transfer(self, amount):
        Bank.clean()
        anna = Bank.add_client("Anna", 200)
        bob = Bank.add_client("Bob", 100)
        with pytest.raises(ValueError):
            Bank.transfer(amount, anna.id, bob.id)