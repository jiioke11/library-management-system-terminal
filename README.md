# Library Management System (Terminal)

A command-line Library Management System built with **Python and SQLite**. The application allows users to manage a collection of books through a simple interactive terminal menu.

## Features

- **Register Books:** Add new books to the library.
- **Retrieve Books:** Display all registered books.
- **Search Books:** Find a book using its ID.
- **Modify Books:** Update existing book information.
- **Delete Books:** Remove books from the collection.
- **Data Validation:** Handle invalid inputs and database errors.
- **Duplicate Prevention:** Prevent registration of books with duplicate ISBNs.

## Technologies Used

- Python
- SQLite3
- SQL

## Database Structure

The application uses SQLite to store book records in a `books` table.

| Column | Data Type | Description |
|---|---|---|
| book_id | INTEGER | Primary key, auto-incremented |
| title | TEXT | Book title |
| author | TEXT | Author's name |
| isbn | TEXT | Unique book ISBN |
| year | INTEGER | Publication year |

## Getting Started

### Prerequisites

- Python 3 installed.

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/jiioke11/library-management-system-terminal.git
   ```

2. Navigate into the project directory:

   ```bash
   cd library_management_system
   ```

3. Run the application:

   ```bash
   python main.py
   ```

The SQLite database is created automatically when the application runs.

## How It Works

The application presents an interactive terminal menu through which users can perform the available book management operations.

Database operations are handled using Python's built-in `sqlite3` module, with parameterized SQL queries to safely handle user input.

## Project Structure

```text
library_management_system/
│
├── main.py
├── README.md
└── library.db  (generated when the application runs)
```

## Future Improvements

- Add a graphical user interface.
- Introduce book categories and availability tracking.
- Implement a borrowing and returning system.

---

**Author:** Marvellous Chijioke