#creating a menu system
from library import library
from member import Member

library = library()
member = Member()

while(True):
        print("\nLibrary Management System")
        print("1 Add Book")
        print("2 View Books")
        print("3 Register Member")
        print("4 Issue Book")
        print("7 View Members")
        print("5 Return Book")
        print("6 Search Book")
        print("8 Exit")

        choice = input("Enter choice: ")

        if choice == "1":
                library.add_book()
        elif choice == "2":
               library.view_books()
        elif choice == "3":
                member.register_member()
        elif choice == "4":
                library.issue_book()                       
        elif choice == "6":
                library.search_book()
        elif choice == "7":
                member.view_members()   
        elif choice == "8":
            break
        else:
            print("Invalid option")