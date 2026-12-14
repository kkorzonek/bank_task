import pytest

from bank.client import Client
from utils.id_utils import IdUtils

class TestClient:

    # common_client = Client(0, "Anna")
    id_generator = IdUtils.id_generator()

    @pytest.fixture
    def client(self):
        # nie self.id_generator
        return Client(next(TestClient.id_generator), "Anna")

    # @pytest.fixture(scope="class", autouse=True)
    # def common_fixture_client(self):
    #     return Client(1, "Anna")

    def test_deposit(self, client):
        client.deposit(100)
        print(client) # -s in Run Config
        assert client.balance == 100

    def test_withdraw(self, client):
        client.deposit(100)
        client.withdraw(50)
        print(client)
        assert client.balance == 50

    @pytest.mark.parametrize("amount", [-10, -100])
    def test_deposit_error(self, client, amount):
        with pytest.raises(ValueError, match="Deposit amount cannot be negative"):
            client.deposit(amount)

    @pytest.mark.parametrize("amount, error",
                             [
                                 (150, "Withdrawn amount cannot be greater than balance"),
                                 (-10, "Withdrawn amount should be positive")
                             ])
    def test_withdraw_error(self, client, amount, error):
        client.deposit(100)
        with pytest.raises(ValueError, match=error):
            client.withdraw(amount)

