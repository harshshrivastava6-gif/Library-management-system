books = []
members = []
issued_books = []

def add_book():
    title = input("Enter the book title: ")
    author = input("Enter the book author: ")
    book_id = input("Enter the book ID: ")
    
    book = {
        "title": title,
        "author": author,
        "book_id": book_id,
        "available": True
    }
    books.append(book)
    print("Book added successfully!")

def search_book():
    search = input("Enter book title to search: ")
    found = False
    
    for book in books:
        if book["title"].lower() == search.lower():
            print("Book Found:", book)
            found = True
    
    if not found:
        print("Book not found")

def add_member():
    name = input("Enter member name: ")
    member_id = input("Enter member ID: ")
    
    member = {
        "name": name,
        "member_id": member_id
    }
    members.append(member)
    print("Member added successfully!")

def issue_book():
    book_id = input("Enter book ID: ")
    member_id = input("Enter member ID: ")
    
    for book in books:
        if book["book_id"] == book_id and book["available"]:
            book["available"] = False
            
            issued_books.append({
                "book_id": book_id,
                "member_id": member_id
            })
            
            print("Book issued successfully!")
            return
    
    print("Book not available")

def return_book():
    book_id = input("Enter book ID to return: ")
    
    for book in books:
        if book["book_id"] == book_id:
            book["available"] = True
            
            for record in issued_books:
                if record["book_id"] == book_id:
                    issued_books.remove(record)
                    break
            
            print("Book returned successfully!")
            return
    
    print("Invalid book ID")

def menu():
    while True:
        print("\n1. Add Book")
        print("2. Search Book")
        print("3. Add Member")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            search_book()
        elif choice == "3":
            add_member()
        elif choice == "4":
            issue_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice")

menu()

