from . import database
from . models import Transaction
def display_menu():
    print("Budget Tracker")
    print("1.Add Revenue")
    print("2. Add Expense")
    print("3. View All Transactions")
    print("4. View Balance")
    print("5. Exit")

def get_trasaction_details(type):
    while True:
        describtion=input("Enter {type} description: ")
        if describtion:
            break
        else:
            print("Description cannot be empty.")
    while True:
        amount_str=input("Enter {type} amount: ")
        amount =float(amount_str)
        if amount >=0:
            return describtion, amount
        else:
            print("Amount must be a positive number.")
def add_revenue():
    print("Add Revenue")
    description, amount = get_trasaction_details('revenue')
    transaction=Transaction(type='revenue', description=description, amount=amount)
    database.add_transaction(transaction)
def add_expense():
    print("Add Expense")
    description, amount = get_trasaction_details('expense')
    transaction=Transaction(type='expense', description=description, amount=amount)
    database.add_transaction(transaction)
def view_transactions():
    print("All Transactions")
    transactions=database.get_all_transactions()
    if not transactions:
        print("No transactions found.")
        return
    for transaction in transactions:
        print(transaction.display())
def view_balance():
    transactions=database.get_all_transactions()
    total_revenue=sum(t.amount for t in transactions if t.type=='revenue')
    total_expense=sum(t.amount for t in transactions if t.type=='expense')
    balance=total_revenue - total_expense
    print(f"Total Revenue: ${total_revenue:.2f}")
    print(f"Total Expense: ${total_expense:.2f}")
    print(f"Balance: ${balance:.2f}")
def run_app():
    while True:
        display_menu()
        choice=input("Select an option (1-5): ")
        if choice=='1':
            add_revenue()
        elif choice=='2':
            add_expense()
        elif choice=='3':
            view_transactions()
        elif choice=='4':
            view_balance()
        elif choice=='5':
            print("Exiting Budget Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a valid option.")
        input("Press Enter to continue...")
