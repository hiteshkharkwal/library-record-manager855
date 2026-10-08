books = []


def add_book():
    book_id = input("Enter Book ID: ")
    name = input("Enter Book Name: ")
    author = input("Enter Author Name: ")

    book = {
        "id": book_id,
        "name": name,
        "author": author,
        "status": "Available"
    }

    books.append(book)
    print("\nBook added successfully!")


def view_books():
    if len(books) == 0:
        print("\nNo books available in the library.")
        return

    print("\n========== LIBRARY BOOKS ==========")

    for book in books:
        print("\nBook ID:", book["id"])
        print("Book Name:", book["name"])
        print("Author:", book["author"])
        print("Status:", book["status"])
        print("-----------------------------------")


def search_book():
    search = input("Enter Book ID or Book Name to search: ")

    for book in books:
        if book["id"] == search or book["name"].lower() == search.lower():
            print("\nBook Found!")
            print("Book ID:", book["id"])
            print("Book Name:", book["name"])
            print("Author:", book["author"])
            print("Status:", book["status"])
            return

    print("\nBook not found.")


def issue_book():
    book_id = input("Enter Book ID to issue: ")

    for book in books:
        if book["id"] == book_id:
            if book["status"] == "Available":
                book["status"] = "Issued"
                print("\nBook issued successfully!")
            else:
                print("\nThis book is already issued.")
            return

    print("\nBook not found.")


def return_book():
    book_id = input("Enter Book ID to return: ")

    for book in books:
        if book["id"] == book_id:
            if book["status"] == "Issued":
                book["status"] = "Available"
                print("\nBook returned successfully!")
            else:
                print("\nThis book was not issued.")
            return

    print("\nBook not found.")


def delete_book():
    book_id = input("Enter Book ID to delete: ")

    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            print("\nBook deleted successfully!")
            return

    print("\nBook not found.")


def menu():
    while True:
        print("\n================================")
        print("     LIBRARY RECORD MANAGER")
        print("================================")

        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Delete Book")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            issue_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            delete_book()
        elif choice == "7":
            print("\nThank you for using Library Record Manager!")
            break
        else:
            print("\nInvalid choice! Please try again.")


menu()Updated library feature
