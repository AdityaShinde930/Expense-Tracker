import sqlite3 #handles database
def connect(): #creates connection with database
    return sqlite3.connect("expenses.db",check_same_thread=False) #opens file

def create_table(): 
    con = connect()  #creates connection with database SQLite
    cur = con.cursor() 
    cur.execute(""" 
    CREATE TABLE IF NOT EXISTS expenses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        amount REAL,
        category TEXT,
        description TEXT
    )
    """)
    con.commit() #saves changes
    con.close() #Closes database connection.

def add_expense(date, amount, category, desc): 
    con = connect()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO expenses(date,amount,category,description) VALUES(?,?,?,?)",
        (date,amount,category,desc)
    )
    con.commit()
    con.close()

def get_expenses():
    con = connect()
    cur = con.cursor()
    cur.execute("SELECT * FROM expenses")
    data = cur.fetchall()
    con.close()
    return data