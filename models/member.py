
class Member:
    total_members = 0

    def __init__(self, name, member_id):
        self.name = name
        self.id = member_id
        self.borrowed_books = []

        Member.total_members += 1

    def borrow_book(self, book):
        if book.borrow():
            self.borrowed_books.append(book)
            return True

        return False

    def return_book(self, book):
        if book not in self.borrowed_books:
            return False

        if book.return_book():
            self.borrowed_books.remove(book)
            return True

        return False

    def display_borrowed_books(self):
        if not self.borrowed_books:
            return f"{self.name} has not borrowed any books."

        result = [f"{self.name} has borrowed:"]

        for book in self.borrowed_books:
            result.append(f"- {book}")

        return "\n".join(result)


class NormalMember(Member):
    def __init__(self, name, member_id):
        super().__init__(name, member_id)
        self.borrow_limit = 3

    def borrow_book(self, book):
        if len(self.borrowed_books) >= self.borrow_limit:
            return False

        return super().borrow_book(book)


class PremiumMember(Member):
    def __init__(self, name, member_id):
        super().__init__(name, member_id)
        self.borrow_limit = 5

    def borrow_book(self, book):
        if len(self.borrowed_books) >= self.borrow_limit:
            return False

        return super().borrow_book(book)
