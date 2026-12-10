# 12_dunder_methods.py
# Topic: OOP - __str__, __repr__, __len__ and __eq__
# This program shows the most useful dunder (double underscore)
# methods: readable printing, unambiguous repr, len() and ==.

class Book:
    """A book with a title, an author and a page count."""

    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        """Nice for users: print(book)."""
        return f"'{self.title}' by {self.author}"

    def __repr__(self):
        """Unambiguous for developers: repr(book)."""
        return f"Book({self.title!r}, {self.author!r}, {self.pages})"

    def __len__(self):
        """len(book) gives the page count."""
        return self.pages

    def __eq__(self, other):
        """Two books are equal if title and author match."""
        return (self.title, self.author) == (other.title, other.author)


book1 = Book("Python 101", "Asha", 350)  # change these values to try your own input
book2 = Book("Python 101", "Asha", 400)
book3 = Book("Java Basics", "Rahul", 300)

print("str(book1):", book1)
print("repr(book1):", repr(book1))
print("len(book1):", len(book1), "pages")
print("book1 == book2:", book1 == book2)
print("book1 == book3:", book1 == book3)

# Sample run:
#   $ python3 12_dunder_methods.py
#   Output:
#   str(book1): 'Python 101' by Asha
#   repr(book1): Book('Python 101', 'Asha', 350)
#   len(book1): 350 pages
#   book1 == book2: True
#   book1 == book3: False
