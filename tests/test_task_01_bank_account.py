import pytest
from src.task_01_bank_account import BankAccount


def test_default_balance_is_zero():
    acc = BankAccount("Olena")
    assert acc.balance == 0


def test_custom_initial_balance():
    acc = BankAccount("Olena", 500)
    assert acc.balance == 500


def test_owner_stored():
    acc = BankAccount("Olena")
    assert acc.owner == "Olena"


def test_transactions_starts_empty():
    acc = BankAccount("Olena")
    assert acc.transactions == []


def test_deposit_increases_balance():
    acc = BankAccount("Olena", 100)
    acc.deposit(50)
    assert acc.balance == 150


def test_deposit_recorded_in_transactions():
    acc = BankAccount("Olena")
    acc.deposit(200)
    assert 200 in acc.transactions


def test_multiple_deposits_accumulate():
    acc = BankAccount("Olena")
    acc.deposit(100)
    acc.deposit(200)
    acc.deposit(300)
    assert acc.balance == 600


def test_deposit_invalid_amount_raises():
    acc = BankAccount("Olena")
    with pytest.raises(ValueError, match="Amount must be positive"):
        acc.deposit(0)
    with pytest.raises(ValueError, match="Amount must be positive"):
        acc.deposit(-10)


def test_withdraw_decreases_balance():
    acc = BankAccount("Olena", 300)
    acc.withdraw(100)
    assert acc.balance == 200


def test_withdraw_recorded_as_negative():
    acc = BankAccount("Olena", 300)
    acc.withdraw(100)
    assert -100 in acc.transactions


def test_withdraw_insufficient_funds_raises():
    acc = BankAccount("Olena", 50)
    with pytest.raises(ValueError, match="Insufficient funds"):
        acc.withdraw(100)


def test_withdraw_invalid_amount_raises():
    acc = BankAccount("Olena", 100)
    with pytest.raises(ValueError, match="Amount must be positive"):
        acc.withdraw(0)
    with pytest.raises(ValueError, match="Amount must be positive"):
        acc.withdraw(-5)


def test_get_transaction_count():
    acc = BankAccount("Olena", 500)
    acc.deposit(100)
    acc.withdraw(50)
    acc.deposit(200)
    assert acc.get_transaction_count() == 3


def test_get_balance():
    acc = BankAccount("Olena", 750)
    assert acc.get_balance() == 750


def test_str_format():
    acc = BankAccount("Olena", 1000)
    assert str(acc) == "Account[owner=Olena, balance=1000]"
