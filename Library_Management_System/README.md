# Library Management System

This implementation follows the provided Library Management System assignment and demonstrates Python OOP concepts through the required milestones.

## Files

- `user.py` - abstract User class, properties, unique IDs, copy construction and total user count.
- `member.py` - Member subclass and borrowing-limit logic.
- `librarian.py` - Librarian subclass and librarian-specific actions.
- `lendable.py` - abstract Lendable interface.
- `book.py` - abstract Book class implementing Lendable.
- `textbook.py` - concrete TextBook class.
- `novelbook.py` - concrete NovelBook class.
- `library_management_system.py` - inventory, users, search, lending, returns and display operations.
- `main.py` - client demonstration of the required functionality.

## OOP concepts demonstrated

- Abstract classes and interfaces using `ABC` and `@abstractmethod`
- Encapsulation using internal attributes and `@property`
- Inheritance
- Method overriding
- Polymorphism
- `@classmethod` copy construction
- `@staticmethod` unique ID generation
- Class attributes
- Default arguments instead of constructor/method overloading
- Collections and loops

## Run

From the `Library_Management_System` folder:

```bash
python main.py
```

The client demonstrates user construction, unique IDs, total users, book creation, searching, lending, borrowing-limit handling, returning and lending again after return.
