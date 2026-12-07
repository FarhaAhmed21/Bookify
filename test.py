class Book:
    total_books = 0

    def __init__(self, title, author, publication_year):
        self.title = title
        self.author = author
        self.publication_year = publication_year
        self._is_avaliable = True
        Book.total_books += 1

    def borrow(self):
        if self._is_avaliable:
            self._is_avaliable = False
            print(f"You have borrowed '{self.title}' by {self.author}.")
            return True
        else:
            return False

    def return_book(self):
        self._is_avaliable = True
        print(f"You have returned '{self.title}' by {self.author}.")

    def display_info(self):
        availability = "Available" if self._is_avaliable else "Not Available"
        print(f"Title: {self.title}, Author: {self.author}, Year: {self.publication_year}, Status: {availability}")    

    def __str__(self):
        return f"'{self.title}' by {self.author} ({self.publication_year}) - {'Available' if self._is_avaliable else 'Not Available'}"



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
            print(f"{self.name} has borrowed '{book.title}'.")
        else:
            print(f"Sorry, '{book.title}' is not available for borrowing.")

    def return_book(self, book):
        if book in self.borrowed_books:
            book.return_book()
            self.borrowed_books.remove(book)
            print(f"{self.name} has returned '{book.title}'.")
        else:
            print(f"{self.name} did not borrow '{book.title}'.")

    def display_borrowed_books(self):
        if self.borrowed_books:
            print(f"{self.name} has borrowed the following books:")
            for book in self.borrowed_books:
                print(f"- {book}")
        else:
            print(f"{self.name} has not borrowed any books.")             


class NormalMember(Member):
    def __init__(self, name, member_id):
        super().__init__(name, member_id)
        self.borrow_limit = 3

    def borrow_book(self, book):
        if len(self.borrowed_books) < self.borrow_limit:
            super().borrow_book(book)
        else:
            print(f"{self.name} has reached the borrowing limit of {self.borrow_limit} books.")


class PremiumMember(Member):
    def __init__(self, name, member_id):
        super().__init__(name, member_id)
        self.borrow_limit = 5

    def borrow_book(self, book):
        if len(self.borrowed_books) < self.borrow_limit:
            super().borrow_book(book)
        else:
            print(f"{self.name} has reached the borrowing limit of {self.borrow_limit} books.")     

class Library:
    def __init__(self,name):
        self.name = name
        self.books = []
        self.members = []

    def add_book(self, book):
        if book.title in [x.title for x in self.books]:
            print(f"'{book.title}' is already in the library.")
            return
        self.books.append(book)
        print(f"Added '{book.title}' to the library.")

    def register_member(self, member):
        self.members.append(member)
        print(f"Registered member '{member.name}' Successfully.")

    def find_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None    

    def display_books(self):
        if self.books:
            print("Books in the library:")
            for book in self.books:
                print(f"- {book}")
        else:
            print("No books in the library.")

    def display_members(self):
        if self.members:
            print("Library members:")
            for member in self.members:
                print(f"- {member.name} (ID: {member.id})")
        else:
            print("No members in the library.")            



def main():
    library = Library("Alx Library")
    print(f"Welcome to {library.name}!")
    print("#"*30)

    book1 = Book("AI", "Ahmed", 1960)
    book2 = Book("Machine Learning", "Ali", 1949)
    book3 = Book("Deep Learning", "Zaki", 1925)

    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)
    book4 = Book("Deep Learning", "Zaki", 1925)
    library.add_book(book4)
    print("-"*30)
    member1 = NormalMember("Ahmed", 1)
    member2 = PremiumMember("Farha", 2)


    library.register_member(member1)
    library.register_member(member2)
    print("-"*30)

    library.display_books()
    print("-"*30)
    library.display_members()

    member1.borrow_book(book1) 
    member1.borrow_book(book2) 
    member1.borrow_book(book3)
    member2.borrow_book(book3)
    print("-"*30)
    member1.display_borrowed_books()
    print("-"*30)
    member2.display_borrowed_books()

    member1.return_book(book1)
    member1.display_borrowed_books()



if __name__ == "__main__":
    main()    