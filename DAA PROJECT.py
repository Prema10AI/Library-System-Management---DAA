

# Data storage
books = {}
users = {}
transactions = []


# Add Book
def add_book(book_id, title, author):
    if book_id in books:
        print("Book already exists")
    else:
        books[book_id] = {
            "title": title,
            "author": author,
            "available": True
        }
        print("Book added successfully")


# Add User
def add_user(user_id, name):
    if user_id in users:
        print("User already exists")
    else:
        users[user_id] = name
        print("User added successfully")


# Issue Book
def issue_book(book_id, user_id):
    if book_id not in books:
        print("Book not found")
        return

    if user_id not in users:
        print("User not found")
        return

    if not books[book_id]["available"]:
        print("Book already issued")
        return

    books[book_id]["available"] = False

    transactions.append({
        "book_id": book_id,
        "user_id": user_id,
        "status": "Taken"
    })

    print("Book issued successfully")


# Return Book
def return_book(book_id, user_id):
    if book_id not in books:
        print("Book not found")
        return

    if books[book_id]["available"]:
        print("Book already returned")
        return

    books[book_id]["available"] = True

    transactions.append({
        "book_id": book_id,
        "user_id": user_id,
        "status": "Returned"
    })

    print("Book returned successfully")


# Display Books
def display_books():
    print("\nBooks List:")
    for book_id, details in books.items():
        status = "Available" if details["available"] else "Issued"
        print(book_id, details["title"], details["author"], status)


# Display Users
def display_users():
    print("\nUsers List:")
    for user_id, name in users.items():
        print(user_id, name)


# Display Transactions
def display_transactions():
    print("\nTransactions:")
    for t in transactions:
        print(t)


# ---------------- MAIN PROGRAM ---------------- #

while True:
    print("\n1. Add Book")
    print("2. Add User")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Show Books")
    print("6. Show Users")
    print("7. Show Transactions")
    print("8. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        b_id = input("Book ID: ")
        title = input("Title: ")
        author = input("Author: ")
        add_book(b_id, title, author)

    elif choice == "2":
        u_id = input("User ID: ")
        name = input("Name: ")
        add_user(u_id, name)

    elif choice == "3":
        b_id = input("Book ID: ")
        u_id = input("User ID: ")
        issue_book(b_id, u_id)

    elif choice == "4":
        b_id = input("Book ID: ")
        u_id = input("User ID: ")
        return_book(b_id, u_id)

    elif choice == "5":
        display_books()

    elif choice == "6":
        display_users()

    elif choice == "7":
        display_transactions()

    elif choice == "8":
        print("Exiting...")
        break

    else:
        print("Invalid choice")