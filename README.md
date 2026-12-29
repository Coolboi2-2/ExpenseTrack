# ExpenseTrack — Personal Finance Management System

A modular Python-based personal expense management application featuring SQLite database integration, CRUD operations, input validation, and structured exception handling.

## Features

- **Add Expenses:** Record new expenses with a description, validated amount, and category.
- **View Expenses:** Retrieve and display all saved expense records from the local database.
- **Update Expenses:** Modify existing entries by their unique ID.
- **Delete Expenses:** Remove specific expenses by ID with existence verification.
- **Total Spending:** Automatically calculate and display the sum of all recorded expenses.
- **Input Validation & Error Handling:** Prevents invalid entries (empty text, non-numeric values, negative or zero amounts, non-finite numbers) without crashing.
- **Persistent Storage:** All data is safely stored in a local SQLite database using parameterized queries.

## Technologies Used

- **Python 3** (standard library only — `sqlite3`, `math`)
- **SQLite** (relational database for local data persistence)

## Project Structure

```text
ExpenseTrack/
├── database.py      # SQLite connection, schema creation, and CRUD operations
├── main.py          # Command-line interface, menu loop, and input handling
├── test_db.py       # Database setup / testing script
├── .gitignore       # Excludes local database and cache files
└── README.md        # Project documentation
```
## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/Coolboi2-2/ExpenseTrack.git
   cd ExpenseTrack