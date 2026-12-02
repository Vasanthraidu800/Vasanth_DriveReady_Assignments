from member import Member
from librarian import Librarian
from textbook import TextBook
from novelbook import NovelBook
from library_management_system import LibraryManagementSystem


def show_search(title, books):
    print("-----", title, "-----")
    if not books:
        print("No books found")
    for book in books:
        print(book._title, "-", type(book).__name__)
    print()


def main():
    library = LibraryManagementSystem()

    print("===== USER CONSTRUCTION =====")
    member1 = Member()
    member2 = Member("Vasanth", "9876543210")
    member3 = Member.copy_of(member2)

    print("Default user ID:", member1._user_id)
    print("Parameterized user ID:", member2._user_id)
    print("Copied user ID:", member3._user_id)
    print("Copied user name:", member3.name)
    print("Total users:", Member.get_total_users())
    print()

    print("===== USER DASHBOARDS =====")
    member2.display_dashboard()
    print("Can borrow:", member2.can_borrow_books())
    print()

    librarian = Librarian("Ravi", "9999999999", "EMP001")
    librarian.display_dashboard()
    print("Can borrow:", librarian.can_borrow_books())
    print()

    print("===== BOOKS =====")
    textbook1 = TextBook(
        "ISBN001", "Python Programming", "John Smith", "Computer Science", 3
    )
    textbook2 = TextBook(
        "ISBN002", "Data Structures", "Jane Doe", "Computer Science", 2
    )
    novel1 = NovelBook(
        "ISBN003", "The Silent River", "A. Kumar", "Fiction"
    )
    novel2 = NovelBook(
        "ISBN004", "Learning Tomorrow", "B. Rao", "Adventure"
    )

    library.add_book(textbook1)
    library.add_book(textbook2)
    library.add_book(novel1)
    library.add_book(novel2)

    library.register_user(member1)
    library.register_user(member2)
    library.register_user(member3)
    library.register_user(librarian)

    library.display_all_books()

    print("===== REGISTERED USERS =====")
    library.display_registered_users()

    show_search("SEARCH BY TITLE", library.search_books("Python"))
    show_search("SEARCH BY AUTHOR", library.search_books("Jane"))
    show_search(
        "SEARCH BY BOOK TYPE",
        library.search_books("Learning", "NovelBook")
    )

    print("===== LENDING =====")
    print("Initial availability:", textbook1.is_available())
    result = library.lend_book(member2, textbook1)
    print("Lending successful:", result)
    print("Availability after lending:", textbook1.is_available())
    print("Borrow count:", member2._borrowed_books_count)
    print()

    print("Attempting to lend the same book again:")
    result = library.lend_book(member2, textbook1)
    print("Lending successful:", result)
    print("Borrow count:", member2._borrowed_books_count)
    print()

    print("===== BORROWING LIMIT =====")
    member2._borrowed_books_count = Member.MAX_BORROW_LIMIT
    print("Borrow count at limit:", member2._borrowed_books_count)
    result = library.lend_book(member2, textbook2)
    print("Lending at limit successful:", result)
    print("Borrow count:", member2._borrowed_books_count)
    member2._borrowed_books_count = 1
    print()

    print("===== RETURN =====")
    print("Availability before return:", textbook1.is_available())
    result = library.return_book(member2, textbook1)
    print("Return successful:", result)
    print("Availability after return:", textbook1.is_available())
    print("Borrow count:", member2._borrowed_books_count)
    print()

    print("===== LEND AFTER RETURN =====")
    result = library.lend_book(member2, textbook1)
    print("Lending after return successful:", result)
    print("Availability:", textbook1.is_available())
    print("Borrow count:", member2._borrowed_books_count)


if __name__ == "__main__":
    main()
