# 💰 ExpenseTrack — Personal Expense Tracker

A simple command-line expense tracker built using **Python and SQLite** to manage personal expenses through a local database.

ExpenseTrack allows users to add, view, update, and delete expense records while keeping track of their total spending. The project focuses on understanding Python fundamentals, database operations, SQL queries, and modular programming.

---

## 🚀 Features

- **Add Expense:** Record a new expense with its description, amount, and category.
- **View Expenses:** Display all recorded expenses along with their details and unique IDs.
- **Update Expense:** Modify an existing expense using its unique ID.
- **Delete Expense:** Remove a specific expense using its ID.
- **View Total Spending:** Calculate the total amount spent across all recorded expenses.
- **Input Validation:** Handles invalid numerical inputs, non-positive amounts, and invalid expense IDs.
- **Persistent Storage:** Stores expense records in an SQLite database, so data remains available after restarting the program.

---

## 🛠️ Technologies Used

| Technology   | Purpose                                |
| ------------ | -------------------------------------- |
| Python       | Application logic and user interaction |
| SQLite       | Local database management              |
| SQL          | Database queries and CRUD operations   |
| Git & GitHub | Version control and project hosting    |

**Note:** This project uses Python's built-in `sqlite3` module. No external Python libraries are required.

---

## 📂 Project Structure

```text
ExpenseTrack/
│
├── main.py        # Main application and menu system
├── database.py    # Database operations and SQL queries
├── test_db.py     # Database initialization check
├── expense.db     # SQLite database (created automatically)
└── README.md      # Project documentation
```

### Understanding the Files

- **main.py:** Handles user interaction, menu selection, and application flow.
- **database.py:** Manages database connections, table creation, and expense-related operations.
- **test_db.py:** Runs a basic database initialization check.
- **expense.db:** Stores expense records locally. It is generated automatically when the application connects to the database.

---

## ⚙️ Getting Started

Follow these steps to run ExpenseTrack on your local machine.

### 1. Prerequisites

Make sure you have Python 3 installed.

Check your Python installation:

```bash
python --version
```

Or:

```bash
python3 --version
```

### 2. Clone the Repository

```bash
git clone https://github.com/Coolboi2-2/ExpenseTrack.git
```

### 3. Navigate to the Project Directory

```bash
cd ExpenseTrack
```

### 4. Run the Application

On Windows:

```bash
python main.py
```

On Linux/macOS:

```bash
python3 main.py
```

That's it! The application will automatically create the database table if it doesn't already exist.

---

## 🖥️ How to Use

Once the application starts, you'll see the following menu:

```text
================================
       PERSONAL EXPENSE TRACKER
================================

1. Add Expense
2. View Expenses
3. Update Expense
4. Delete Expense
5. View Total
6. Exit

Enter your choice (1-6):
```

Select an option by entering its corresponding number.

### Example Workflow

1. Select **Add Expense**.
2. Enter an expense description.
3. Enter the amount.
4. Enter the expense category.
5. Select **View Expenses** to see your saved records.
6. Use the expense ID to update or delete a particular record.
7. Select **View Total** to calculate your overall spending.

---

## 🗄️ Database Design

ExpenseTrack uses SQLite to store expense records in a table named `expenses`.

The table contains the following columns:

| Column      | Data Type | Description                             |
| ----------- | --------- | --------------------------------------- |
| id          | INTEGER   | Unique expense identifier (Primary Key) |
| description | TEXT      | Description of the expense              |
| amount      | REAL      | Expense amount                          |
| category    | TEXT      | Expense category                        |

The database uses `AUTOINCREMENT` for expense IDs, ensuring newly inserted records receive automatically generated IDs.

Database operations are performed using SQL queries through Python's `sqlite3` module.

---

## 🧠 Concepts Practiced

Building this project helped me understand and apply:

- Python functions and modular programming.
- Conditional statements and loops.
- Exception handling using `try` and `except`.
- User input handling and validation.
- SQLite database connections.
- SQL commands such as `INSERT`, `SELECT`, `UPDATE`, and `DELETE`.
- CRUD (Create, Read, Update, Delete) operations.
- Database cursors and query execution.
- Database transactions using `commit()`.
- Retrieving records using `fetchall()` and `fetchone()`.
- Managing database connections.

---

## 🔮 Future Improvements

Some features I would like to explore and implement in future versions:

- [ ] Expense filtering by category.
- [ ] Monthly and yearly expense summaries.
- [ ] Expense sorting and better display formatting.
- [ ] Search expenses by description.
- [ ] A graphical user interface (GUI).
- [ ] Expense visualization using charts.

---

## 👨‍💻 Author

**Dibes Halder**

BCA Student | Python Developer in Progress

- GitHub: [@Coolboi2-2](https://github.com/Coolboi2-2)

---

## ⭐ Acknowledgement

This project was built as part of my journey into Python programming and software development.

The main goal was to move beyond basic syntax and understand how different programming concepts work together in a practical application.

**Built with Python, SQLite, and a lot of learning.** 🚀

If you find this project useful, feel free to explore the repository!
