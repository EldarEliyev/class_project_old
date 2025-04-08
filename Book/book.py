class Book:#Ozum yazmisam
    def __init__(self, title:str, author:str, isbn, is_available=True):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = is_available

   
    def __str__(self):
        return f"Title: {self.title}. Author: {self.author}. Isbn: {self.isbn}. Is available : {self.is_available}"
    
class Member:#Ozum yazmisam kisi kimi sadece eror verirdi nedense mende xetami bilmek istedim
    def __init__(self, name, member_id, borrowed_books:list):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = borrowed_books

    def borrow_book(self, book:Book):
        if book.is_available:
            book.is_available = False
            self.borrowed_books.append(book.title)
            return f"✔️ {book.title} kitabını borc aldınız."#Eror verirdi Chat Gpt deyisdi
        else:
            return f"❌ {book.title} kitabı artıq borcda."

    def return_book(self, book: Book):
        if book.title in self.borrowed_books:
            book.is_available = True
            self.borrowed_books.remove(book.title)
            return f"✔️ {book.title} kitabını qaytardınız." #Eror verirdi Chat Gpt deyisdi 
        else:
            return f"❌ {book.title} kitabı borcda deyil."
    

class Library:
    def __init__(self, name):
        self.name = name
        self.books = []
        self.members = []

    def add_book(self, book:Book):#Ozum yazmisam
        self.books.append(book)
        return self.books
    
    def add_member(self, member:Member):#Ozum yazmisam
        self.members.append(member)
        return self.members
    
    def display_available_books(self):#Ozum yazmisam
        return f"Name : {self.name}. Books: {self.books}. Members: {self.members}"
    

book1 = Book("Cirtdan", "Eldar", 123, is_available=True)

book2 = Book("Memmed", "Müəllif", 456, is_available=True)

member1 = Member("Eldar", 3421, borrowed_books=["Cirtdan"])
library = Library("History")
library = Library("History" )

library.add_book(book1)
library.add_book(book2)
library.add_member(member1)

print(member1.borrow_book(book1))  
print(member1.return_book(book1)) 

library.display_available_books()
