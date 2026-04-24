from utils import books,issue_books
def issue():
    book_name=input("enter book name:").upper
    if book_name in books:
        books.remove(book_name)
        issue_books.append(book_name)
        print("book assigned successfully")
    else:
        print("book not available")