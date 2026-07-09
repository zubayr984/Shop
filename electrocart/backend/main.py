from flask import Flask, jsonify, request
from flask_cors import CORS
from database import Database
from telegram_notify import TelegramNotifier
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

# Initialize database and notifier
db = Database()
notifier = TelegramNotifier()

@app.route('/api/products', methods=['GET'])
def get_products():
    """Get all products"""
    products = db.get_all_products()
    return jsonify(products)

@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """Get a specific product"""
    product = db.get_product(product_id)
    if product:
        return jsonify(product)
    return jsonify({'error': 'Product not found'}), 404

@app.route('/api/cart', methods=['POST'])
def add_to_cart():
    """Add item to cart"""
    data = request.json
    result = db.add_to_cart(data['user_id'], data['product_id'], data['quantity'])
    return jsonify(result)

@app.route('/api/cart/<user_id>', methods=['GET'])
def get_cart(user_id):
    """Get user's cart"""
    cart = db.get_cart(user_id)
    return jsonify(cart)

@app.route('/api/checkout', methods=['POST'])
def checkout():
    """Process checkout"""
    data = request.json
    result = db.create_order(data['user_id'], data.get('cart_items', []))
    
    # Send Telegram notification
    if result.get('success'):
        notifier.send_order_notification({
            'order_id': result.get('order_id'),
            'user_id': data['user_id'],
            'total': result.get('total'),
            'item_count': len(data.get('cart_items', []))
        })
    
    return jsonify(result)

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'ElectroCart API is running'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)