import os
from dotenv import load_dotenv

load_dotenv()

class TelegramNotifier:
    def __init__(self):
        self.bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
        self.chat_id = os.getenv('TELEGRAM_CHAT_ID')
        self.enabled = bool(self.bot_token and self.chat_id)
    
    def send_order_notification(self, order_data):
        """Send order notification to Telegram"""
        if not self.enabled:
            print("Telegram notifications not configured")
            return False
        
        try:
            # For demonstration, we'll just log it
            # In production, you would use telegram.Bot
            message = f"""
            📦 New Order Received!
            Order ID: {order_data.get('order_id', 'N/A')}
            User: {order_data.get('user_id', 'N/A')}
            Total: ${order_data.get('total', 0):.2f}
            Items: {order_data.get('item_count', 0)}
            """
            print(f"[Telegram Notification] {message}")
            return True
        except Exception as e:
            print(f"Error sending Telegram notification: {e}")
            return False
    
    def send_inventory_alert(self, product_name, stock):
        """Send inventory alert"""
        if not self.enabled:
            print("Telegram notifications not configured")
            return False
        
        try:
            message = f"⚠️ Low Stock Alert\nProduct: {product_name}\nRemaining: {stock} units"
            print(f"[Telegram Alert] {message}")
            return True
        except Exception as e:
            print(f"Error sending alert: {e}")
            return False
