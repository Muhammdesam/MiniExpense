import pytest
from expense import add_expense, count_expenses, clear_expenses, delete_expense, list_expenses


@pytest.fixture(autouse=True)
def reset_expenses():
    clear_expenses()
    yield
    clear_expenses()


def test_empty_expenses():
    assert count_expenses() == 0


def test_one_expense():
    add_expense(100)
    assert count_expenses() == 1


def test_three_expenses():
    add_expense(100)
    add_expense(200)
    add_expense(300)
    assert count_expenses() == 3

def test_delete_missing_expense():
    add_expense(100)

    result = delete_expense(200)

    assert result == "Expense not found"
    assert list_expenses() == [100]


@pytest.mark.parametrize("amount, expected_message, expected_count", [
    (100, "Expense added successfully", 1),
    (50.5, "Expense added successfully", 1),
    (0, "Invalid amount", 0),
    (-10, "Invalid amount", 0),
    (float("nan"), "Invalid amount", 0),
    (float("inf"), "Invalid amount", 0),
])
def test_add_expense(amount, expected_message, expected_count):
    result = add_expense(amount)

    assert result == expected_message
    assert count_expenses() == expected_count