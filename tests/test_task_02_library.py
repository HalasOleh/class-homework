import pytest
from src.task_02_library import Book


@pytest.fixture(autouse=True)
def reset_book_class():
    Book.total_books = 0
    Book.default_genre = "Unknown"


def test_instance_attributes_stored():
    b = Book("Kobzar", "Taras Shevchenko", 1840, "Poetry")
    assert b.title == "Kobzar"
    assert b.author == "Taras Shevchenko"
    assert b.year == 1840
    assert b.genre == "Poetry"


def test_default_genre_used_when_not_provided():
    b = Book("Kobzar", "Taras Shevchenko", 1840)
    assert b.genre == "Unknown"


def test_set_default_genre_applies_to_new_books():
    Book.set_default_genre("Fiction")
    b = Book("New Book", "Author", 2020)
    assert b.genre == "Fiction"


def test_total_books_increments():
    assert Book.get_total() == 0
    Book("Book One", "Author A", 2000)
    assert Book.get_total() == 1
    Book("Book Two", "Author B", 2001)
    assert Book.get_total() == 2


def test_total_books_is_class_attribute():
    b1 = Book("A", "X", 2000)
    b2 = Book("B", "Y", 2001)
    assert Book.total_books == b1.total_books == b2.total_books == 2


def test_from_string_parses_correctly():
    b = Book.from_string("Kobzar,Taras Shevchenko,1840")
    assert b.title == "Kobzar"
    assert b.author == "Taras Shevchenko"
    assert b.year == 1840


def test_from_string_year_is_int():
    b = Book.from_string("Title,Author,1999")
    assert isinstance(b.year, int)


def test_from_string_increments_total_books():
    Book.from_string("Kobzar,Taras Shevchenko,1840")
    assert Book.get_total() == 1


def test_from_string_uses_default_genre():
    b = Book.from_string("Kobzar,Taras Shevchenko,1840")
    assert b.genre == "Unknown"


def test_str_format():
    b = Book("Kobzar", "Taras Shevchenko", 1840, "Poetry")
    assert str(b) == "Kobzar by Taras Shevchenko (1840) [Poetry]"


def test_set_default_genre_does_not_change_existing_books():
    b = Book("Old Book", "Author", 2000, "Drama")
    Book.set_default_genre("Sci-Fi")
    assert b.genre == "Drama"


def test_get_total_returns_zero_initially():
    assert Book.get_total() == 0
