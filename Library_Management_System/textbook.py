from book import Book


class TextBook(Book):

    def __init__(self, isbn="", title="", author="", subject="", edition=0):
        super().__init__(isbn, title, author)
        self._subject = subject
        self._edition = edition

    def display_book_details(self):
        print("TextBook")
        print("ISBN:", self._isbn)
        print("Title:", self._title)
        print("Author:", self._author)
        print("Subject:", self._subject)
        print("Edition:", self._edition)
        print("Available:", self._is_available)
