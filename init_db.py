import sqlite3
conn=sqlite3.connect('SalesDB/sales.db')
cursor=conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS sales(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL,
    total REAL NOT NULL,
    sale_date DATE NOT NULL
    )
''')
cursor.execute('''
INSERT INTO sales(customer_name,product_name, quantity, price, sale_date)
VALUES
('David'),
''')