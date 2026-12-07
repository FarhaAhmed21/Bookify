
class Book:
    total_books = 0

    def __init__(self, title, author, publication_year):
        self.title = title
        self.author = author
        self.publication_year = publication_year
        self._is_available = True

        Book.total_books += 1

    @property
    def is_available(self):
        return self._is_available

    def borrow(self):
        if not self._is_available:
            return False

        self._is_available = False
        return True

    def return_book(self):
        if self._is_available:
            return False

        self._is_available = True
        return True

    def display_info(self):
        availability = "Available" if self._is_available else "Not Available"

        print(
            f"Title: {self.title}, "
            f"Author: {self.author}, "
            f"Year: {self.publication_year}, "
            f"Status: {availability}"
        )

    def __str__(self):
        status = "Available" if self._is_available else "Not Available"
        return f"{self.title} by {self.author} ({self.publication_year}) - {status}"
