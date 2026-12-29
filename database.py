import sqlite3
import math

def connect_db():

    connection = sqlite3.connect('expense.db')
    
    return connection

# For creating the expenses table in the database
def create_table():

    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL
        )
    """)

    connection.commit()

    connection.close()
    
# For adding an expense to the database
def add_expense(description, amount, category):

    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO expenses (description, amount, category)
        VALUES (?, ?, ?)
    """, (description, amount, category))

    connection.commit()

    connection.close()

# For viewing all expenses in the database
def view_expenses():

        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM expenses")

        expenses = cursor.fetchall()

        connection.close()

        return expenses

# For updating an existing expense in the database
def update_expense(expense_id, description, amount, category):

        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE expenses
            SET description = ?, amount = ?, category = ?
            WHERE id = ?
        """, (description, amount, category, expense_id))

        connection.commit()

        updated = cursor.rowcount

        connection.close()

        return updated

# For deleting an expense from the database
def delete_expense(expense_id):

        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM expenses WHERE id = ?",
            (expense_id,)
        )

        connection.commit()

        deleted = cursor.rowcount

        connection.close()

        return deleted

def get_amount():
      while True:
        try:
            amount = float(input("Enter the amount: "))
            if not math.isfinite(amount):
                print("Please enter a finite number.")
                continue
            if amount <=0:
                 print("Ammount must be greater than zero.")
                 continue
            return amount
        except ValueError:
             print("Enter a valid number.")


def get_total_expenses():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT SUM(amount) FROM expenses")

    total = cursor.fetchone()[0]

    connection.close()

    return total            