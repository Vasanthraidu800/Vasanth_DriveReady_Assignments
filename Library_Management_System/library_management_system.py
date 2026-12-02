class LibraryManagementSystem:

    def __init__(self):
        self._registered_users = []
        self._book_inventory = []

    def register_user(self, user):
        self._registered_users.append(user)

    def add_book(self, book):
        self._book_inventory.append(book)

    def lend_book(self, member, book):
        result = book.lend(member)
        if result:
            member.increment_borrow_count()
        return result

    def return_book(self, member, book):
        if not book.is_available():
            book.return_item(member)
            member.decrement_borrow_count()
            return True
        return False

    def search_books(self, criteria, book_type=None):
        results = []
        criteria = criteria.lower()

        for book in self._book_inventory:
            title = getattr(book, "_title", "").lower()
            author = getattr(book, "_author", "").lower()

            matches_text = criteria in title or criteria in author
            matches_type = book_type is None or type(book).__name__ == book_type

            if matches_text and matches_type:
                results.append(book)

        return results

    def display_all_books(self):
        for book in self._book_inventory:
            book.display_book_details()
            print()

    def display_registered_users(self):
        for user in self._registered_users:
            user.display_dashboard()
            print()
