class Book:
    def __init__(self, title, author, num_pages, genre):
        self.title = title
        self.author = author
        self.num_pages = num_pages
        self.genre = genre
        self.is_borrowed = False
    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            print(f"You have borrowed the book, {self.title}.")
            return True
        else:
            print(f"Sorry, this book, {self.title}, is already borrowed. Please choose another book, thank you.")
            return False
    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            print(f"You have already returned the book, {self.title}.")
            return True
        else:
            print(f"Sorry, this book, {self.title}, is not currently borrowed.")
            return False

obj1= Book("History of Hong Kong", "John Lee", 300, "History")
obj2 = Book("Charlie and the Chocolate Factory", "Roald Dahl", 250, "Fiction")
obj3 = Book("The Life of Beethoven", "Gordon Thompson", 400, "Biography")

obj1.borrow()
obj2.borrow()
obj1.borrow()
obj3.borrow()
obj3.return_book()
obj3.return_book()



