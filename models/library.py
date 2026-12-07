
class Library:
    def __init__(self, name):
        self.name = name
        self.books = []
        self.members = []

    def add_book(self, book):
        if self.find_book(book.title):
            return False

        self.books.append(book)
        return True

    def register_member(self, member):
        if any(m.id == member.id for m in self.members):
            return False

        self.members.append(member)
        return True

    def find_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book

        return None

    def find_member(self, member_id):
        for member in self.members:
            if member.id == member_id:
                return member

        return None
