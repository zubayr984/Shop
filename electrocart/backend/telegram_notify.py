import os
from telegram import Bot
from telegram.error import TelegramError
from dotenv import load_dotenv

load_dotenv()

class TelegramNotifier:
    def __init__(self):
        self.bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
        self.chat_id = os.getenv('TELEGRAM_CHAT_ID')
        self.bot = Bot(token=self.bot_token)
    
    def send_order_notification(self, order_data):
        """Send order notification to Telegram"""
        try:
            message = f"""
            📦 New Order Received!
            Order ID: {order_data['order_id']}
            User: {order_data['user_id']}
            Total: ${order_data['total']:.2f}
            Items: {order_data['item_count']}
            """
            self.bot.send_message(chat_id=self.chat_id, text=message)
            return True
        except TelegramError as e:
            print(f"Error sending Telegram notification: {e}")
            return False
    
    def send_inventory_alert(self, product_name, stock):
        """Send inventory alert"""
        try:
            message = f"⚠️ Low Stock Alert\nProduct: {product_name}\nRemaining: {stock} units"
            self.bot.send_message(chat_id=self.chat_id, text=message)
            return True
        except TelegramError as e:
            print(f"Error sending alert: {e}")
            return False