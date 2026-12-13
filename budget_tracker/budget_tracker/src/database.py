import sqlite3
from budget_tracker.src.models import Transaction

DB_FILE='buget.db'
def get_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn
def init_db():
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        type TEXT NOT NULL,
        description TEXT NOT NULL CHECK (type IN ('revenue','expense')),
        amount REAL NOT NULL,
        date TEXT NOT NULL
    )
    ''')
    conn.commit()
    conn.close()
    print("Database initialized.")
def add_transaction(transaction: Transaction):
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute('''
    INSERT INTO transactions (type, description, amount, date)
    VALUES (?, ?, ?, ?)
    ''', (transaction.type, transaction.description, transaction.amount, transaction.date))
    conn.commit()
    conn.close()
    print (f"{transaction.type.capitalize()} added successfully.")
def get_all_transactions():
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute('SELECT * FROM transactions ORDER BY date DESC')
    rows=cursor.fetchall()
    conn.close()
    transactions=[
        Transaction(
            type=row['type'],
            description=row['description'],
            amount=row['amount'],
            date=row['date'],
            id=row['id']
        ) for row in rows
    ]
    return transactions