#Library Management System

class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_issued = False

    def display(self):
        status = "Issued" if self.is_issued else "Not Issued"
        print(f"\n{self.book_id}\t{self.title}\t{self.author}\t{status}")

class Library:
    def __init__(self):
        self.books = []

    def add_book(self):
        book_id = int(input("Enter Book ID: "))
        title = input("Enter Book Title: ")
        author = input("Enter Book Author: ")
        book = Book(book_id, title, author)
        self.books.append(book)
        print("Book added successfully!")

    def display_books(self):
        if not self.books:
            print("No books available in the library.")
            return
        print("\nID \t Title \t Author \t Status")
        print("------------------------------------------")
        for book in self.books:
            book.display()

    def issue_book(self):
        book_id = int(input("Enter Book ID to issue: "))
        for book in self.books:
            if book.book_id == book_id:
                if not book.is_issued:
                    book.is_issued = True
                    print(f"Book '{book.title}' issued successfully!")
                    return
                else:
                    print("Book is already issued.")
                    return
        print("Book not found.")

    def return_book(self):
        book_id = int(input("Enter Book ID to return: "))
        for book in self.books:
            if book.book_id == book_id:
                if book.is_issued:
                    book.is_issued = False
                    print(f"Book '{book.title}' returned successfully!")
                    return
                else:
                    print("Book was not issued.")
                    return
        print("Book not found.")

    def search_book(self):
        keyword = input("Enter ID or Title to Search Book: ")
        Found = False
        for book in self.books:
            if str(book.book_id) == keyword or book.title.lower() == keyword.lower():
                print("\nBook Found:")
                book.display()
                Found = True
                break
        if not Found:
            print("Book not Found!")

library = Library()
while True:
    print("==========Library Management System==========")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Search Book")
    print("6. Exit")

    choice = int(input("Enter Your Choice:"))
    if choice == 1:
        library.add_book()
    elif choice == 2:
        library.display_books()
    elif choice == 3:
        library.issue_book()
    elif choice == 4:
        library.return_book()
    elif choice == 5:
        library.search_book()
    elif choice == 6:
        print("Thank Youu!")
        break
    else:
        print("Invalid choice. Please try again.")
