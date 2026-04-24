from utils import books
def add():
    book_name=input("Enter book name to add:").upper
    books.append(book_name)
    print(f"Book added: {book_name}")