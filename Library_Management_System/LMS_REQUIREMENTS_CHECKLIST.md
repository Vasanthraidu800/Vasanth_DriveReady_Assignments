# LMS Requirements Checklist

| Requirement | Status | File/Class | Evidence |
|---|---|---|---|
| User is abstract | PASS | `user.py` / `User` | Inherits `ABC` and has abstract methods |
| User internal attributes | PASS | `user.py` | `_user_id`, `_name`, `_contact_info` |
| Name property | PASS | `user.py` | `@property` getter/setter |
| Contact property | PASS | `user.py` | `@property` getter/setter |
| Default User construction | PASS | `user.py` | Default arguments |
| Parameterized User construction | PASS | `user.py` | Same `__init__` with arguments |
| User copy construction | PASS | `user.py` | `@classmethod copy_of()` |
| Unique ID for copies | PASS | `user.py` | `generate_unique_id()` called during construction |
| Abstract dashboard method | PASS | `user.py` | `display_dashboard()` |
| Abstract borrow method | PASS | `user.py` | `can_borrow_books()` |
| Member subclass | PASS | `member.py` | `Member(User)` |
| Member borrowing limit | PASS | `member.py` | `MAX_BORROW_LIMIT = 5` |
| Member borrow count methods | PASS | `member.py` | increment/decrement methods |
| Librarian subclass | PASS | `librarian.py` | `Librarian(User)` |
| Librarian actions | PASS | `librarian.py` | `add_new_book()` and `remove_book()` exist as assignment placeholders |
| Total user counter | PASS | `user.py` | `_total_users` and `get_total_users()` |
| Static unique ID generator | PASS | `user.py` | `@staticmethod generate_unique_id()` |
| Lendable interface | PASS | `lendable.py` | Three abstract methods |
| Abstract Book | PASS | `book.py` | `Book(Lendable, ABC)` |
| Book lend/return/availability | PASS | `book.py` | Required methods implemented |
| Abstract book details | PASS | `book.py` | `display_book_details()` abstract |
| Book constructors | PASS | `book.py` | Default/parameterized and `copy_of()` |
| TextBook | PASS | `textbook.py` | Subject, edition and overridden details |
| NovelBook | PASS | `novelbook.py` | Genre and overridden details |
| Library collections | PASS | `library_management_system.py` | Inventory and registered-user lists |
| Add/register methods | PASS | `library_management_system.py` | `add_book()` and `register_user()` |
| Search by title/author | PASS | `library_management_system.py` | Loop-based `search_books()` |
| Search by book type | PASS | `library_management_system.py` | `book_type=None` filter |
| Lending delegation | PASS | `library_management_system.py` | Calls `book.lend(member)` |
| Borrow count after successful lending | PASS | `library_management_system.py` | Calls increment only on success |
| Already-lent book handling | PASS | `library_management_system.py` / `main.py` | Demonstrated |
| Borrowing limit handling | PASS | `member.py` / `main.py` | Demonstrated |
| Return delegation | PASS | `library_management_system.py` | Calls `book.return_item(member)` |
| Borrow count on return | PASS | `library_management_system.py` | Decrements safely |
| Lending after return | PASS | `main.py` | Demonstrated |
| Display all books | PASS | `library_management_system.py` | Calls `display_book_details()` |
| Display registered users | PASS | `library_management_system.py` | Calls `display_dashboard()` |
| Client demonstration | PASS | `main.py` | Required features demonstrated |
