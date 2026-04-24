from addbook import add
from issuebook import issue
from showbook import show
from returnbook import return_book
def library():
    while True:
        print("\n1.add book")
        print("2.show book")
        print("3. issue book")
        print("4.return book")
        choice=int(input("enter your choice:"))
        if choice==1:
            add()
        elif choice==2:
            show()
        elif choice==3:
            issue()
        elif choice==4:
            return_book()
        elif choice==5:
            print("Thank you")
            break
        else:
            print("invalid choice")
    library()