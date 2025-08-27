class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True


class Member:
    def __init__(self, name):
        self.name = name
        self.loans = []

    def borrow(self, book):
        if book.is_available:
            loan = Loan(book, self)
            self.loans.append(loan)
            book.is_available = False
            print(self.name, "borrowed:", book.title)
        else:
            print("Book is not available.")

    def return_book(self, book):
        found = None
        for loan in self.loans:
            if loan.book == book:
                found = loan
                break

        if found:
            self.loans.remove(found)
            book.is_available = True
            print(self.name, "returned:", book.title)
        else:
            print("This member does not have that book.")


class Loan:
    def __init__(self, book, member):
        self.book = book
        self.member = member


# --- simple test ---
b1 = Book("The Hobbit", "J.R.R. Tolkien")
b2 = Book("1984", "George Orwell")

m1 = Member("Alice")
m2 = Member("Bob")

m1.borrow(b1)     # Alice borrows The Hobbit
m2.borrow(b1)     # Bob tries but book is taken

m1.return_book(b1)  # Alice returns it

m2.borrow(b1)     # now Bob can borrow it