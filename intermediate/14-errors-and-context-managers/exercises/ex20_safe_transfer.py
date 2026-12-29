# A custom error and a context manager that undoes a failed transfer
from contextlib import contextmanager


class LowBalanceError(Exception):
    pass


accounts = {"Asha": 500, "Ravi": 100}


@contextmanager
def undo_on_error(data):
    backup = data.copy()
    try:
        yield
    except Exception:
        data.update(backup)   # put the old values back
        print("Undone")
        raise                 # still tell the caller


def transfer(sender, receiver, amount):
    with undo_on_error(accounts):
        accounts[receiver] += amount
        accounts[sender] -= amount
        if accounts[sender] < 0:
            raise LowBalanceError(f"{sender} does not have Rs {amount}")
    print(f"Sent Rs {amount} from {sender} to {receiver}")


for amount in [200, 900]:
    try:
        transfer("Asha", "Ravi", amount)
    except LowBalanceError as error:
        print("Failed:", error)
    print(accounts)   # the second transfer changes nothing
