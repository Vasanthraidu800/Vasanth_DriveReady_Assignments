from user import User


class Member(User):

    MAX_BORROW_LIMIT = 5

    def __init__(self, name="", contact_info="", borrowed_books_count=0):
        super().__init__(name, contact_info)
        self._borrowed_books_count = borrowed_books_count

    def display_dashboard(self):
        print("Member Dashboard")
        print("Books Borrowed:", self._borrowed_books_count)

    def can_borrow_books(self):
        return self._borrowed_books_count < Member.MAX_BORROW_LIMIT

    def increment_borrow_count(self):
        if self.can_borrow_books():
            self._borrowed_books_count += 1

    def decrement_borrow_count(self):
        if self._borrowed_books_count > 0:
            self._borrowed_books_count -= 1