from datetime import datetime

class library:
    def add_book(self):
        book_id = input("Enter book id:")
        book_name = input("Enter book name:")
        copies = input("Enter number of copies:")

        with open("books.txt","a") as book:
            book.write(f"{book_id},{book_name},{copies}\n")
        print("Book added successfully")

    def view_books(self):
        print("Printing the list of books details in the library")
        with open("books.txt","r") as read_book:
            for line in read_book:
                book_id, book_name, author, copies = line.strip().split(",")
                print(f"{book_id} | {book_name} | {author} | copies: {copies}")

    def issue_book(self):

        book_id = input("Enter Book ID: ")
        member_id = input("Enter Member ID: ")

        try:

            with open("books.txt", "r") as file:
                books = file.readlines()

            with open("books.txt", "w") as file:

                book_found = False

                for line in books:

                    b_id, title, copies = line.strip().split(",")

                    if b_id == book_id:

                        book_found = True
                        copies = int(copies)

                        if copies > 0:

                            copies -= 1
                            print("Book issued successfully")

                            from datetime import datetime
                            date = datetime.now().strftime("%Y-%m-%d")

                            with open("transactions.txt", "a") as t:
                                t.write(f"{book_id},{member_id},{date}\n")

                        else:
                            print("Book not available")

                    file.write(f"{b_id},{title},{copies}\n")

            if not book_found:
                print("Book not found")

        except FileNotFoundError:
            print("Books database not found")

    def return_book():

        pass

    def search_book(self):
        keyword = input("Enter book title to search: ").lower()

        with open("books.txt","r") as books:
            found = False
            for book in books:
                book_id, title, copies = book.strip().split(",")

                if keyword in title.lower():
                    print(book_id, title, copies)
                    found = True

            if not found:
                print("No Book is found")