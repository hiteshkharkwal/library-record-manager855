import json
import os

DATA_FILE = "library_books.json"


def load_books():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_books(books):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(books, file, indent=4)


def find_book_by_id(books, book_id):
    for book in books:
        if book["id"].lower() == book_id.lower():
            return book
    return None


def add_book(books):
    book_id = input("Enter Book ID: ").strip()
    name = input("Enter Book Name: ").strip()
    author = input("Enter Author Name: ").strip()

    if not book_id or not name or not author:
        print("
Error: All fields (Book ID, Name, Author) are required.")
        return

    if find_book_by_id(books, book_id):
        print(f"
Error: Book ID '{book_id}' already exists.")
        return

    books.append({
        "id": book_id,
        "name": name,
        "author": author,
        "status": "Available"
    })
    save_books(books)
    print(f"
Book '{name}' added and saved successfully!")


def view_books(books):
    if not books:
        print("
No books available in the library.")
        return

    total = len(books)
    issued = sum(1 for b in books if b["status"] == "Issued")
    available = total - issued

    print("
======================================================================")
    print(f" LIBRARY BOOKS  |  Total: {total}  |  Available: {available}  |  Issued: {issued}")
    print("======================================================================")
    print(f"{'ID':<10} {'Book Name':<28} {'Author':<20} {'Status':<10}")
    print("-" * 70)

    for book in books:
        print(f"{book['id']:<10} {book['name'][:26]:<28} {book['author'][:18]:<20} {book['status']:<10}")
    print("======================================================================")


def search_book(books):
    query = input("Enter Book ID, Book Name, or Author to search: ").strip().lower()
    if not query:
        print("
Search query cannot be empty.")
        return

    matches = [
        book for book in books
        if query in book["id"].lower()
        or query in book["name"].lower()
        or query in book["author"].lower()
    ]

    if not matches:
        print("
No matching books found.")
        return

    print(f"
Found {len(matches)} matching book(s):")
    print("-" * 70)
    for book in matches:
        print(f"[{book['id']}] {book['name']} — {book['author']} ({book['status']})")


def issue_book(books):
    book_id = input("Enter Book ID to issue: ").strip()
    book = find_book_by_id(books, book_id)

    if not book:
        print("
Book not found.")
        return

    if book["status"] == "Available":
        book["status"] = "Issued"
        save_books(books)
        print(f"
Book '{book['name']}' issued successfully!")
    else:
        print("
This book is already issued.")


def return_book(books):
    book_id = input("Enter Book ID to return: ").strip()
    book = find_book_by_id(books, book_id)

    if not book:
        print("
Book not found.")
        return

    if book["status"] == "Issued":
        book["status"] = "Available"
        save_books(books)
        print(f"
Book '{book['name']}' returned successfully!")
    else:
        print("
This book is already marked as Available.")


def delete_book(books):
    book_id = input("Enter Book ID to delete: ").strip()
    book = find_book_by_id(books, book_id)

    if not book:
        print("
Book not found.")
        return

    confirm = input(f"Are you sure you want to delete '{book['name']}'? (y/n): ").strip().lower()
    if confirm == "y":
        books.remove(book)
        save_books(books)
        print("
Book deleted successfully!")
    else:
        print("
Deletion cancelled.")


def menu():
    books = load_books()

    while True:
        print("
================================")
        print("     LIBRARY RECORD MANAGER")
        print("================================")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Delete Book")
        print("7. Exit")

        choice = input("
Enter your choice (1-7): ").strip()

        if choice == "1":
            add_book(books)
        elif choice == "2":
            view_books(books)
        elif choice == "3":
            search_book(books)
        elif choice == "4":
            issue_book(books)
        elif choice == "5":
            return_book(books)
        elif choice == "6":
            delete_book(books)
        elif choice == "7":
            print("
Thank you for using Library Record Manager!")
            break
        else:
            print("
Invalid choice! Please enter a number between 1 and 7.")


if __name__ == "__main__":
    menu()
