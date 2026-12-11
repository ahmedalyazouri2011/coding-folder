class Book:
    def __init__(self, title, author, is_borrowed=False):
        self.title = title
        self.author = author
        self.is_borrowed = is_borrowed

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            print(f'You have borrowed "{self.title}" by {self.author}.')
        else:
            print(f'"{self.title}" is already borrowed')

    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            print(f'You have returned "{self.title}" by {self.author}.')
        else:
            print(f'"{self.title}" is already available')

book1 = Book("1984", "George Orwell")
book2 = Book("The Hobbit", "J.R.R. Tolkien")
book3 = Book("To kill a Mockingbird", "Harper Lee")

book1.borrow()
book2.borrow()
book3.borrow()

book1.return_book()
book2.return_book()

book3.borrow()
book1.borrow()