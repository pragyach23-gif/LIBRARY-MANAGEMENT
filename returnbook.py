from utils import issue_books,books
def return_book():
    limit_day=14
    fine_per_day=10
    days=input("enter the number of days was with you:")
    book_name=input("enter book name:").upper()
    if book_name in issue_books:
        issue_books.remove(book_name)
        books.append(book_name)
        print("book returned")
    elif days>limit:
        extra_day=day-limit_day
        fine=extra_day*fine_per_day
        print("fine charged:",fine)
    else:
        print("no fine charged")