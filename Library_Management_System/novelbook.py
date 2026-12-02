from book import Book


class NovelBook(Book):

    def __init__(self, isbn="", title="", author="", genre=""):
        super().__init__(isbn, title, author)
        self._genre = genre

    def display_book_details(self):
        print("NovelBook")
        print("ISBN:", self._isbn)
        print("Title:", self._title)
        print("Author:", self._author)
        print("Genre:", self._genre)
        print("Available:", self._is_available)
