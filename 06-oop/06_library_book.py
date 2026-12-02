# 06_library_book.py
# Topic: OOP - Classes working together
# What it does: Book and Library classes. The Library can add books,
# issue a book, return it, and list all books with their availability.

class Book:
    """One book in the library."""

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_issued = False   # False = available on the shelf

    def __str__(self):
        status = "Issued" if self.is_issued else "Available"
        return f"'{self.title}' by {self.author}  [{status}]"


class Library:
    """A small library holding a list of Book objects."""

    def __init__(self):
        self.books = []

    def add_book(self, title, author):
        self.books.append(Book(title, author))
        print(f"Added: '{title}' by {author}")

    def list_books(self):
        print("\n--- Library Books ---")
        if not self.books:
            print("No books in the library.")
            return
        for i, book in enumerate(self.books, start=1):
            print(f"{i}. {book}")

    def issue_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.is_issued:
                    print(f"'{title}' is already issued.")
                else:
                    book.is_issued = True
                    print(f"'{title}' issued. Happy reading!")
                return
        print(f"Book '{title}' not found in the library.")

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if not book.is_issued:
                    print(f"'{title}' was not issued.")
                else:
                    book.is_issued = False
                    print(f"'{title}' returned. Thank you!")
                return
        print(f"Book '{title}' not found in the library.")


# --- Demo (no input needed) ---
# change this value to try your own input
library = Library()
library.add_book("The Alchemist", "Paulo Coelho")
library.add_book("Wings of Fire", "A. P. J. Abdul Kalam")
library.add_book("Atomic Habits", "James Clear")

library.list_books()

library.issue_book("Wings of Fire")
library.issue_book("Wings of Fire")   # already issued -> warning
library.issue_book("Dune")           # not in library -> not found

library.list_books()

library.return_book("Wings of Fire")
library.list_books()

# Sample run (python3 06_library_book.py):
# Added: 'The Alchemist' by Paulo Coelho
# Added: 'Wings of Fire' by A. P. J. Abdul Kalam
# Added: 'Atomic Habits' by James Clear
#
# --- Library Books ---
# 1. 'The Alchemist' by Paulo Coelho  [Available]
# 2. 'Wings of Fire' by A. P. J. Abdul Kalam  [Available]
# 3. 'Atomic Habits' by James Clear  [Available]
# 'Wings of Fire' issued. Happy reading!
# 'Wings of Fire' is already issued.
# Book 'Dune' not found in the library.
#
# --- Library Books ---
# 1. 'The Alchemist' by Paulo Coelho  [Available]
# 2. 'Wings of Fire' by A. P. J. Abdul Kalam  [Issued]
# 3. 'Atomic Habits' by James Clear  [Available]
# 'Wings of Fire' returned. Thank you!
#
# --- Library Books ---
# 1. 'The Alchemist' by Paulo Coelho  [Available]
# 2. 'Wings of Fire' by A. P. J. Abdul Kalam  [Available]
# 3. 'Atomic Habits' by James Clear  [Available]
