from database.db import get_connection, DB_PATH
import shutil
from datetime import datetime
import os

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_code TEXT UNIQUE,
        product_name TEXT NOT NULL,
        company_name TEXT,
        batch_no TEXT,
        purchase_price REAL,
        sale_price REAL,
        stock_qty INTEGER DEFAULT 0,
        min_stock INTEGER DEFAULT 5,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sales (
        sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
        total_amount REAL,
        sale_date DATETIME DEFAULT CURRENT_TIMESTAMP,
        customer_phone TEXT    
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sale_items (
        item_id INTEGER PRIMARY KEY AUTOINCREMENT,
        sale_id INTEGER,
        product_id INTEGER,
        quantity INTEGER,
        unit_price REAL,
        subtotal REAL
    )
    """)
    cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)
""")
    
    cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT,
    customer_phone TEXT UNIQUE
)
""") 
    cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses(
    expense_id INTEGER PRIMARY KEY AUTOINCREMENT,
    expense_name TEXT,
    amount REAL,
    expense_date DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")
    cursor.execute("""
CREATE TABLE IF NOT EXISTS purchases(
    purchase_id INTEGER PRIMARY KEY AUTOINCREMENT,
    supplier_id INTEGER,
    purchase_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    grand_total REAL
)
""")
    cursor.execute("""
CREATE TABLE IF NOT EXISTS purchase_items(
    item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    purchase_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    purchase_price REAL,
    subtotal REAL
)
""")
    cursor.execute("""
CREATE TABLE IF NOT EXISTS suppliers(
    supplier_id INTEGER PRIMARY KEY AUTOINCREMENT,
    supplier_name TEXT,
    phone TEXT,
    address TEXT
)
""")

    conn.commit()
    conn.close()
    create_default_admin()
    print("Database tables created successfully!")
# ---------------- PRODUCTS ----------------

def add_product(code, name, company, purchase, sale, stock):

    if not code.strip():
        raise Exception("Product code required")

    if not name.strip():
        raise Exception("Product name required")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO products
        (product_code, product_name, company_name,
         purchase_price, sale_price, stock_qty)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (code, name, company, purchase, sale, stock))
    

    conn.commit()
    conn.close()


def get_products():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM products ORDER BY product_id DESC")
    rows = cur.fetchall()
    conn.close()
    return rows


def search_products(keyword):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM products
        WHERE product_name LIKE ? OR product_code LIKE ?
    """, (f"%{keyword}%", f"%{keyword}%"))

    rows = cur.fetchall()
    conn.close()
    return rows


def delete_product(product_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM products WHERE product_id=?", (product_id,))
    conn.commit()
    conn.close()


def update_product(pid, code, name, company, purchase, sale, stock):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE products
        SET product_code=?, product_name=?, company_name=?,
            purchase_price=?, sale_price=?, stock_qty=?
        WHERE product_id=?
    """, (code, name, company, purchase, sale, stock, pid))

    conn.commit()
    conn.close()


def get_product_by_code(code):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM products WHERE product_code=?", (code,))
    row = cur.fetchone()
    conn.commit()
    conn.close()
    return row


# ---------------- SALES ----------------
def save_sale(total, customer_phone):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO sales
    (
        total_amount,
        sale_date,
        customer_phone
    )
    VALUES
    (
        ?,
        datetime('now'),
        ?
    )
    """, (total, customer_phone))

    conn.commit()

    sale_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return sale_id
def save_sale_item(sale_id, product_id, qty, price, subtotal):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO sale_items
    (
        sale_id,
        product_id,
        quantity,
        unit_price,
        subtotal
    )
    VALUES (?, ?, ?, ?, ?)
    """,
    (
        sale_id,
        product_id,
        qty,
        price,
        subtotal
    ))

    conn.commit()
    conn.close()


def reduce_stock(product_id, sold_qty):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT stock_qty FROM products WHERE product_id = ?
    """, (product_id,))

    stock = cursor.fetchone()[0]

    if stock < sold_qty:
        conn.close()
        raise Exception("Not enough stock")

    cursor.execute("""
        UPDATE products
        SET stock_qty = stock_qty - ?
        WHERE product_id = ?
    """, (sold_qty, product_id))

    conn.commit()
    conn.close()
def get_last_invoice_id():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT MAX(sale_id) FROM sales")
    val = cur.fetchone()[0]
    conn.commit()
    conn.close()
    return val or 0


# ---------------- DASHBOARD ----------------

def get_today_sales():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(total_amount)
        FROM sales
        WHERE DATE(sale_date)=DATE('now')
    """)

    result = cursor.fetchone()[0]
    conn.commit()
    conn.close()

    return result or 0


def get_total_products():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM products")
    val = cur.fetchone()[0]
    conn.commit()
    conn.close()
    return val
def get_all_sales():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT sale_id, sale_date, total_amount
        FROM sales
        ORDER BY sale_id DESC
    """)

    rows = cursor.fetchall()
    conn.commit()
    conn.close()
    return rows


def get_stock_value():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT SUM(purchase_price * stock_qty)
        FROM products
    """)

    val = cur.fetchone()[0]
    conn.commit()
    conn.close()
    return val or 0


def get_profit_report():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT SUM((sale_price - purchase_price) * stock_qty)
        FROM products
    """)

    val = cur.fetchone()[0]
    conn.commit()
    conn.close()
    return val or 0



def get_low_stock_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM products
        WHERE stock_qty <= min_stock
    """)

    rows = cursor.fetchall()
    conn.commit()

    conn.close()

    return rows    


# ---------------- BACKUP ----------------

def backup_database():

    import os
    os.makedirs("backup", exist_ok=True)

    date = datetime.now().strftime("%Y%m%d_%H%M%S")

    backup_path = f"backup/shop_{date}.db"

    shutil.copy(DB_PATH, backup_path)

    return backup_path
def create_users_table():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        role TEXT
    )
    """)

    conn.commit()
    conn.close()
def create_default_admin():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=?",
        ("admin",)
    )

    if not cursor.fetchone():

        cursor.execute("""
        INSERT INTO users
        (username,password,role)
        VALUES (?,?,?)
        """,
        ("admin", "1234", "admin"))

    conn.commit()
    conn.close()    
def validate_user(username, password):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM users
    WHERE username=?
    AND password=?
    """,
    (username, password))

    user = cursor.fetchone()
    conn.commit()
    conn.close()

    return user
def add_customer(name, phone):

    conn = get_connection()
    cursor = conn.cursor()

   
    conn.commit()
    conn.close()


       
def save_customer(name, phone):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT OR IGNORE INTO customers
    (customer_name, customer_phone)
    VALUES (?, ?)
    """, (name, phone))

    conn.commit()
    conn.close()
def get_customers():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM customers
    ORDER BY customer_name
    """)

    rows = cursor.fetchall()
    conn.commit()
    conn.close()

    return rows  
def get_customer_history(phone):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        sale_id,
        sale_date,
        total_amount
    FROM sales
    WHERE customer_phone = ?
    ORDER BY sale_id DESC
    """,
    (phone,)
    )

    rows = cursor.fetchall()
    conn.commit()
    conn.close()

    return rows
def get_customer_total(phone):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT SUM(total_amount)
    FROM sales
    WHERE customer_phone = ?
    """,
    (phone,)
    )

    total = cursor.fetchone()[0]
    conn.commit()
    conn.close()

    return total or 0

def get_out_of_stock_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM products
    WHERE stock_qty = 0
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows
def get_top_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        p.product_name,
        SUM(s.quantity) as qty
    FROM sale_items s
    JOIN products p
    ON p.product_id = s.product_id
    GROUP BY s.product_id
    ORDER BY qty DESC
    LIMIT 10
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows
def get_best_customers():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        customer_phone,
        SUM(total_amount) as total
    FROM sales
    GROUP BY customer_phone
    ORDER BY total DESC
    LIMIT 10
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows
def add_expense(name, amount):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO expenses
    (
        expense_name,
        amount
    )
    VALUES
    (
        ?,
        ?
    )
    """,
    (
        name,
        amount
    ))

    conn.commit()
    conn.close()
def get_expenses():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM expenses
    ORDER BY expense_id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows    
def get_today_expenses():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT SUM(amount)
    FROM expenses
    WHERE DATE(expense_date)=DATE('now')
    """)

    total = cursor.fetchone()[0]

    conn.close()

    return total or 0
def get_today_profit():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(total_amount)
        FROM sales
        WHERE DATE(sale_date)=DATE('now')
    """)

    sales = cursor.fetchone()[0] or 0

    cursor.execute("""
        SELECT SUM(amount)
        FROM expenses
        WHERE DATE(expense_date)=DATE('now')
    """)

    expenses = cursor.fetchone()[0] or 0

    conn.close()

    return sales - expenses
def add_supplier(name, phone, address):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO suppliers
    (supplier_name, phone, address)
    VALUES (?, ?, ?)
    """, (name, phone, address))

    conn.commit()
    conn.close()
def get_suppliers():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM suppliers
    ORDER BY supplier_name
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows    
def delete_supplier(supplier_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM suppliers
    WHERE supplier_id=?
    """, (supplier_id,))

    conn.commit()
    conn.close()
def save_purchase(supplier_id, total):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO purchases (supplier_id, grand_total)
        VALUES (?, ?)
    """, (supplier_id, total))

    conn.commit()
    purchase_id = cursor.lastrowid
    conn.close()

    return purchase_id

  
def save_purchase_item(purchase_id, product_id, qty, price):

    subtotal = qty * price

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO purchase_items
        (purchase_id, product_id, quantity, purchase_price, subtotal)
        VALUES (?, ?, ?, ?, ?)
    """, (purchase_id, product_id, qty, price, subtotal))

    conn.commit()
    conn.close()
def increase_stock(product_id, qty):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE products
        SET stock_qty = stock_qty + ?
        WHERE product_id = ?
    """, (qty, product_id))

    conn.commit()
    conn.close()
def get_purchase_history():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM purchases
    ORDER BY purchase_id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows    
def get_purchase_history():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        p.purchase_id,
        p.purchase_date,
        s.supplier_name,
        pr.product_name,
        pi.quantity,
        pi.purchase_price
    FROM purchases p

    JOIN suppliers s
        ON p.supplier_id = s.supplier_id

    JOIN purchase_items pi
        ON p.purchase_id = pi.purchase_id

    JOIN products pr
        ON pi.product_id = pr.product_id

    ORDER BY p.purchase_id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows
def get_sales_by_date(from_date, to_date):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        sale_id,
        sale_date,
        total_amount
    FROM sales
    WHERE DATE(sale_date)
    BETWEEN DATE(?) AND DATE(?)
    ORDER BY sale_id DESC
    """, (from_date, to_date))

    rows = cursor.fetchall()

    conn.close()

    return rows
def get_product_by_id(product_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM products WHERE product_id=?
    """, (product_id,))

    row = cur.fetchone()
    conn.close()

    return row
def get_supplier_history(supplier_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT purchase_id, purchase_date, grand_total
        FROM purchases
        WHERE supplier_id = ?
        ORDER BY purchase_id DESC
    """, (supplier_id,))

    rows = cursor.fetchall()
    conn.close()
    return rows
def increase_stock(product_id, qty):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE products
        SET stock_qty = stock_qty + ?
        WHERE product_id = ?
    """, (qty, product_id))

    conn.commit()
    conn.close()