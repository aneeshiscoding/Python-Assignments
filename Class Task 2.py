import sqlite3
con=sqlite3.connect("Expenses_Tracker.db")
c=con.cursor()
# c.execute ("""
# CREATE TABLE EXPENSES (
# EXPENSE_ID INTEGER PRIMARY KEY,
# EXPENSE TEXT,
# AMOUNT TEXT,
# DATE INTEGER);
# """)


def add_exp()   
c.execute(
    "INSERT INTO EXPENSES (EXPENSE, AMOUNT, DATA) VALUES (?, ?, ?)",
    ("EGGS", 100,"2026-12-02")
    )
con.commit()
con.close()
