import os

library_catalog = {}

def clear_terminal():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


def add_book():
    while True:
        clear_terminal()
        isbn = input("Enter ISBN: ")
        title = input("Enter title: ")
        author = input("Enter author: ")

        library_catalog[isbn] = {
            "title": title,
            "author": author,
            "available": True
        }

        print(f"Book '{title}' by {author} added successfully.")

        choice = input("Do you want to add another book? (y/n): ")
        if choice.lower() != 'y':
            break


def check_out_book():
    while True:
        clear_terminal()
        isbn = input("Enter ISBN to check out: ")

        if isbn in library_catalog:
            if library_catalog[isbn]["available"]:
                library_catalog[isbn]["available"] = False
                print(
                    f"Book '{library_catalog[isbn]['title']}' "
                    f"by {library_catalog[isbn]['author']} checked out successfully."
                )
            else:
                print("Sorry, the book is currently checked out.")
        else:
            print("Book not found in the catalog.")

        choice = input("Do you want to check out another book? (y/n): ")
        if choice.lower() != 'y':
            break


def check_in_book():
    while True:
        clear_terminal()
        isbn = input("Enter ISBN to check in: ")

        if isbn in library_catalog:
            if not library_catalog[isbn]["available"]:
                library_catalog[isbn]["available"] = True
                print(f"Book '{library_catalog[isbn]['title']}' checked in successfully.")
            else:
                print("Book is already available in the library.")
        else:
            print("Book not found in the catalog.")

        choice = input("Do you want to check in another book? (y/n): ")
        if choice.lower() != 'y':
            break


def list_books():
    clear_terminal()
    if not library_catalog:
        print("Library catalog is empty.")
    else:
        print("\nLibrary Catalog:\n")
        for isbn, book in library_catalog.items():
            status = "Available" if book["available"] else "Checked out"
            print(f"ISBN: {isbn}")
            print(f"Title: {book['title']}")
            print(f"Author: {book['author']}")
            print(f"Status: {status}")
            print("-" * 30)
    input("\nPress Enter to return to menu...")


while True:
    clear_terminal()
    print("\nMenu:")
    print("1. Add Book")
    print("2. Check Out Book")
    print("3. Check In Book")
    print("4. List Books")
    print("5. Exit")

    choice = input("Enter choice (1-5): ")

    if choice == '1':
        add_book()
    elif choice == '2':
        check_out_book()
    elif choice == '3':
        check_in_book()
    elif choice == '4':
        list_books()
    elif choice == '5':
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 5.")
        input("Press Enter to continue...")
