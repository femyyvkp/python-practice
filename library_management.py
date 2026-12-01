class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.issued = False


class Library:
    def __init__(self):
        self.books = []

    def add_book(self):
        title = input("Enter book title: ")
        author = input("Enter author name: ")

        book = Book(title, author)
        self.books.append(book)

        print("Book added successfully!")

    def show_books(self):
        if not self.books:
            print("No books available.")
            return

        for i, book in enumerate(self.books, start=1):
            status = "Issued" if book.issued else "Available"
            print(i, book.title, "-", book.author, "-", status)

    def issue_book(self):
        self.show_books()

        if not self.books:
            return

        try:
            number = int(input("Enter book number to issue: "))

            if number < 1 or number > len(self.books):
                print("Invalid book number.")
            elif self.books[number - 1].issued:
                print("Book is already issued.")
            else:
                self.books[number - 1].issued = True
                print("Book issued successfully!")

        except ValueError:
            print("Please enter a valid number.")

    def return_book(self):
        self.show_books()

        if not self.books:
            return

        try:
            number = int(input("Enter book number to return: "))

            if number < 1 or number > len(self.books):
                print("Invalid book number.")
            elif not self.books[number - 1].issued:
                print("This book was not issued.")
            else:
                self.books[number - 1].issued = False
                print("Book returned successfully!")

        except ValueError:
            print("Please enter a valid number.")


library = Library()

while True:
    print("\n===== LIBRARY MANAGEMENT =====")
    print("1. Add Book")
    print("2. Show Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        library.add_book()
    elif choice == "2":
        library.show_books()
    elif choice == "3":
        library.issue_book()
    elif choice == "4":
        library.return_book()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")