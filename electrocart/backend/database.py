import sqlite3
import json
from datetime import datetime

class Database:
    def __init__(self, db_path='electrocart.db'):
        self.db_path = db_path
        self.init_db()
    
    def init_db(self):
        """Initialize database tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Products table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT,
                price REAL NOT NULL,
                stock INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Cart table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS cart (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                product_id INTEGER NOT NULL,
                quantity INTEGER NOT NULL,
                added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(product_id) REFERENCES products(id)
            )
        ''')
        
        # Orders table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                total REAL NOT NULL,
                status TEXT DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Sample products
        cursor.execute('SELECT COUNT(*) FROM products')
        if cursor.fetchone()[0] == 0:
            sample_products = [
                ('Laptop Pro', 'High-performance laptop', 1299.99, 10),
                ('Wireless Mouse', 'Ergonomic wireless mouse', 29.99, 50),
                ('USB-C Cable', 'Fast charging cable', 15.99, 100),
                ('Monitor 4K', '27 inch 4K monitor', 399.99, 5),
                ('Keyboard Mechanical', 'RGB mechanical keyboard', 129.99, 20),
            ]
            cursor.executemany(
                'INSERT INTO products (name, description, price, stock) VALUES (?, ?, ?, ?)',
                sample_products
            )
        
        conn.commit()
        conn.close()
    
    def get_all_products(self):
        """Get all products"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM products')
        products = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return products
    
    def get_product(self, product_id):
        """Get a specific product"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM products WHERE id = ?', (product_id,))
        product = cursor.fetchone()
        conn.close()
        return dict(product) if product else None
    
    def add_to_cart(self, user_id, product_id, quantity):
        """Add item to cart"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            cursor.execute('INSERT INTO cart (user_id, product_id, quantity) VALUES (?, ?, ?)',
                          (user_id, product_id, quantity))
            conn.commit()
            conn.close()
            return {'success': True, 'message': 'Item added to cart'}
        except Exception as e:
            conn.close()
            return {'success': False, 'error': str(e)}
    
    def get_cart(self, user_id):
        """Get user's cart items"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute('''SELECT c.*, p.name, p.price FROM cart c 
                         JOIN products p ON c.product_id = p.id 
                         WHERE c.user_id = ?''', (user_id,))
        items = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return items
    
    def create_order(self, user_id, cart_items):
        """Create an order"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            total = sum(item.get('price', 0) * item.get('quantity', 0) for item in cart_items) if cart_items else 0
            cursor.execute('INSERT INTO orders (user_id, total) VALUES (?, ?)',
                          (user_id, total))
            order_id = cursor.lastrowid
            conn.commit()
            conn.close()
            return {'success': True, 'message': 'Order created', 'total': total, 'order_id': order_id}
        except Exception as e:
            conn.close()
            return {'success': False, 'error': str(e)}