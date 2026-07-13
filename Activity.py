class BookStore():
    def __init__(self, title, author, is_borrowed):
        self.title = title
        self.author = author
        self.is_borrowed = is_borrowed
    
    def Borrow(self):
        if self.is_borrowed == True:
            print(f"This book {self.title} is not available now.")
            self.is_borrowed = True
    
    def Return(self):
        if self.is_borrowed == False:
            print("You can take the book: ",self.title)
            self.is_borrowed = True

Book1 = BookStore("Animal Farm", "George Orwell", False)
Book2 = BookStore("Geronimo Stilton", "Geronimo Stilton", True)
Book3 = BookStore("1984", "George Orwell", True)

Book1.Return()
Book2.Borrow()
Book3.Borrow()