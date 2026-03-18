# Concepts: class attributes, @classmethod, alternative constructors, __str__


class Book:
    """
    Represents a book in a library catalog.

    Class Attributes:
        total_books (int): Counts how many Book instances have been created.
            Starts at 0 and increments by 1 each time a new Book is created.
        default_genre (str): Used as the genre when none is provided.
            Starts as "Unknown". Can be changed with set_default_genre().

    Instance Attributes:
        title (str): The book's title.
        author (str): The book's author.
        year (int): The publication year.
        genre (str): The book's genre. Uses Book.default_genre if not provided.

    Methods to implement:
        __init__(self, title, author, year, genre=None)
            Store all attributes. If genre is None, use Book.default_genre.
            Increment Book.total_books by 1.

        @classmethod from_string(cls, book_string)
            Alternative constructor. Parses a string in the format "Title,Author,Year"
            and returns a new Book. Year must be stored as int. Genre uses default_genre.
            Example: Book.from_string("Kobzar,Taras Shevchenko,1840")

        @classmethod get_total(cls)
            Return the current value of cls.total_books.

        @classmethod set_default_genre(cls, genre)
            Update cls.default_genre to the given string.
            This does NOT change the genre of already-created books.

        __str__(self)
            Return a string in this exact format (use actual values):
            "Kobzar by Taras Shevchenko (1840) [Poetry]"
    """

    total_books = 0
    default_genre = "Unknown"

    def __init__(self, title, author, year, genre=None):
        # YOUR CODE HERE
        pass

    @classmethod
    def from_string(cls, book_string):
        # YOUR CODE HERE
        pass

    @classmethod
    def get_total(cls):
        # YOUR CODE HERE
        pass

    @classmethod
    def set_default_genre(cls, genre):
        # YOUR CODE HERE
        pass

    def __str__(self):
        # YOUR CODE HERE
        pass
