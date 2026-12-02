from abc import ABC, abstractmethod
from lendable import Lendable


class Book(Lendable, ABC):

    def __init__(self, isbn="", title="", author=""):
        self._isbn = isbn
        self._title = title
        self._author = author
        self._is_available = True

    @classmethod
    def copy_of(cls, book):
        # Create a new concrete object without calling the subclass constructor.
        # This keeps the inherited Book attributes and any subclass attributes.
        new_book = cls.__new__(cls)
        new_book.__dict__ = book.__dict__.copy()
        return new_book

    def lend(self, user):
        if self._is_available and user.can_borrow_books():
            self._is_available = False
            return True
        return False

    def return_item(self, user):
        self._is_available = True

    def is_available(self):
        return self._is_available

    @abstractmethod
    def display_book_details(self):
        pass
