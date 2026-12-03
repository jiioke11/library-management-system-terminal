import sqlite3

# 1. CONNECT TO DATABASE
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# 2. CREATE BOOKS TABLE
cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        book_id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        isbn TEXT UNIQUE,
        year INTEGER
    )
""")

conn.commit()

# 3. BOOK REGISTRATION
def register_book():
    title = input("Enter book title: ")
    author = input("Enter author: ")
    isbn = input("Enter ISBN: ")
    year = int(input("Enter publication year: "))

    try:
        cursor.execute("""
            INSERT INTO books (title, author, isbn, year)
            VALUES (?, ?, ?, ?)
        """, (title, author, isbn, year))

        conn.commit()
        print("Book registered successfully!")

    except sqlite3.IntegrityError as e:
        print("Registration failed:", e)

# 4. BOOK RETRIEVAL
def retrieve_books():
    cursor.execute("SELECT * FROM books")

    books = cursor.fetchall()

    print("\n--- ALL REGISTERED BOOKS ---")

    if books:
        for book in books:
            print(book)
    else:
        print("No books found.")

# 5. BOOK SEARCHING
# ==========================================

def search_book():
    book_id = int(input("Enter book ID to search: "))

    cursor.execute("""
        SELECT * FROM books
        WHERE book_id = ?
    """, (book_id,))

    book = cursor.fetchone()

    if book:
        print("\nBook found:")
        print(book)
    else:
        print("Book not found.")

# 6. BOOK MODIFICATION
# ==========================================

def modify_book():
    book_id = int(input("Enter book ID to modify: "))

    # Check if book exists
    cursor.execute("""
        SELECT * FROM books
        WHERE book_id = ?
    """, (book_id,))

    book = cursor.fetchone()

    if book:
        title = input("Enter new title: ")
        author = input("Enter new author: ")
        isbn = input("Enter new ISBN: ")
        year = int(input("Enter new publication year: "))

        try:
            cursor.execute("""
                UPDATE books
                SET title = ?, author = ?, isbn = ?, year = ?
                WHERE book_id = ?
            """, (title, author, isbn, year, book_id))

            conn.commit()
            print("Book modified successfully!")

        except sqlite3.IntegrityError as e:
            print("Modification failed:", e)

    else:
        print("Book not found.")

# 7. BOOK DELETION
def delete_book():
    book_id = int(input("Enter book ID to delete: "))

    cursor.execute("""
        SELECT * FROM books
        WHERE book_id = ?
    """, (book_id,))

    book = cursor.fetchone()

    if book:
        cursor.execute("""
            DELETE FROM books
            WHERE book_id = ?
        """, (book_id,))

        conn.commit()
        print("Book deleted successfully!")

    else:
        print("Book not found.")

# 8. EXCEPTION HANDLING
def safe_run(function):
    try:
        function()

    except ValueError:
        print("Invalid input. Please enter the correct data type.")

    except sqlite3.Error as e:
        print("Database error:", e)


# 9. MAIN MENU
while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Register Book")
    print("2. Retrieve All Books")
    print("3. Search Book")
    print("4. Modify Book")
    print("5. Delete Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        safe_run(register_book)

    elif choice == "2":
        safe_run(retrieve_books)

    elif choice == "3":
        safe_run(search_book)

    elif choice == "4":
        safe_run(modify_book)

    elif choice == "5":
        safe_run(delete_book)

    elif choice == "6":
        print("Exiting Library Management System...")
        break

    else:
        print("Invalid choice. Try again.")

# 10. CLOSE DATABASE

cursor.close()
conn.close()
