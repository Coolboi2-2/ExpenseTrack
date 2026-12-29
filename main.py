import database
def get_expense_id():
    while True:
        try:
            expense_id = int(input("Enter expense ID: "))

            if expense_id <= 0:
                print("Expense ID must be greater than zero.")
                continue

            return expense_id

        except ValueError:
            print("Please enter a valid whole number.")
database.create_table()

print("================================")
print("       PERSONAL EXPENSE TRACKER")
print("================================")

while True:

    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Update Expense")
    print("4. Delete Expense")
    print("5. View Total")
    print("6. Exit")

    Choice = input("Enter your choice (1-6): ")
    if Choice == '1':

        description = input("Enter description: ").strip()

        if not description:
            print("Description cannot be empty!")
            continue

        amount = database.get_amount()

        category = input("Enter category: ").strip()

        if not category:
            print("Category cannot be empty!")
            continue

        database.add_expense(description, amount, category)

        print("Expense added successfully!")


    elif Choice == '2':

        expenses = database.view_expenses()

        if expenses == []:
            print("No expenses found.")
        
        else:
            for expense in expenses:
                print(expense)

                
    elif Choice == '3':
        expense_id = get_expense_id()
        description = input("Enter new description: ").strip()

        if not description:
            print("Description cannot be empty!")
            continue
        amount = database.get_amount()
        category = input("Enter new category: ").strip()

        if not category:
            print("Category cannot be empty!")
            continue
        updated = database.update_expense(expense_id, description, amount, category)
        
        if updated:
            print("Expense updated successfully!")
        
        else:
            print("Expense ID not found.")


    elif Choice == '4':
        expense_id = get_expense_id()

        deleted = database.delete_expense(expense_id)

        if deleted:
            print("Expense deleted successfully!")
        else:
            print("Expense ID not found.")


    elif Choice == '5':
        total = database.get_total_expenses()

        if total is None:
            print("No expenses recorded yet.")
        
        else:
            print("Total spending:", total)


    elif Choice == '6':
        print("Thank you for using the program. Goodbye!")
        break    


    else:
        print("Invalid choice. Please try again.")