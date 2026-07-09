# ElectroCart - Full Stack E-Commerce Platform

A complete e-commerce solution with Python Flask backend, HTML/CSS/JavaScript frontend, and Telegram bot integration for real-time notifications.

## 🌟 Features

- 🛍️ **Product Catalog** - Browse and search electronics
- 🛒 **Shopping Cart** - Add/remove items with real-time updates
- 💳 **Checkout System** - Process orders seamlessly
- 📱 **Telegram Integration** - Receive order notifications instantly
- 📊 **Inventory Management** - Track stock levels
- 🎨 **Responsive Design** - Works on all devices
- ⚡ **RESTful API** - Scalable backend architecture

## 📁 Project Structure

```
electrocart/
├── backend/
│   ├── main.py                 # Flask API server
│   ├── database.py             # SQLite database layer
│   ├── telegram_notify.py      # Telegram notifications
│   ├── requirements.txt        # Python dependencies
│   └── .env.example            # Environment template
├── frontend/
│   ├── index.html              # Main HTML page
│   ├── styles.css              # Styling
│   └── app.js                  # Frontend logic
├── telegram_bot/
│   ├── texts.py                # Bot messages
│   └── requirements.txt         # Bot dependencies
└── README.md                   # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- Node.js (optional, for frontend server)
- Telegram Bot Token (for notifications)

### Backend Setup

```bash
# Navigate to backend directory
cd electrocart/backend

# Install dependencies
pip install -r requirements.txt

# Create .env file from template
cp .env.example .env

# Edit .env with your configuration
# Add your Telegram Bot Token and Chat ID

# Run the server
python main.py
```

The API will be available at `http://localhost:5000`

### Frontend Setup

```bash
# Option 1: Using Python's built-in server
cd electrocart/frontend
python -m http.server 8000

# Option 2: Using Node.js http-server
cd electrocart/frontend
npx http-server -p 8000
```

Access the app at `http://localhost:8000`

## 🔌 API Endpoints

### Products
- `GET /api/products` - Get all products
- `GET /api/products/<id>` - Get product details

### Cart
- `POST /api/cart` - Add item to cart
  ```json
  {
    "user_id": "user123",
    "product_id": 1,
    "quantity": 2
  }
  ```
- `GET /api/cart/<user_id>` - Get user's cart

### Orders
- `POST /api/checkout` - Process checkout
  ```json
  {
    "user_id": "user123",
    "cart_items": [
      {"product_id": 1, "quantity": 2, "price": 29.99}
    ]
  }
  ```

### Health
- `GET /api/health` - API health check

## 🔑 Configuration

Create a `.env` file in the `backend` directory:

```env
FLASK_ENV=development
FLASK_APP=main.py
DATABASE_URL=sqlite:///electrocart.db

TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_CHAT_ID=your_chat_id_here

API_HOST=0.0.0.0
API_PORT=5000
SECRET_KEY=your_secret_key_here
```

### Getting Telegram Credentials

1. Create a bot with [@BotFather](https://t.me/botfather)
2. Get your Chat ID from [@userinfobot](https://t.me/userinfobot)
3. Add them to your `.env` file

## 💻 Technology Stack

- **Backend**: Python, Flask, SQLite
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Database**: SQLite (lightweight, no setup required)
- **Notifications**: Telegram Bot API
- **API**: RESTful JSON

## 📦 Sample Data

The database is automatically populated with sample products:
- Laptop Pro - $1,299.99
- Wireless Mouse - $29.99
- USB-C Cable - $15.99
- Monitor 4K - $399.99
- Keyboard Mechanical - $129.99

## 🔒 Security Notes

- Change `SECRET_KEY` in production
- Use environment variables for sensitive data
- Enable HTTPS in production
- Implement proper authentication
- Add input validation and sanitization

## 🐛 Troubleshooting

### Port already in use
```bash
# Kill process on port 5000
lsof -ti:5000 | xargs kill -9

# Or use different port
FLASK_RUN_PORT=5001 python main.py
```

### Database issues
```bash
# Reset database
rm electrocart.db
python main.py
```

### CORS errors
Make sure Flask-CORS is installed:
```bash
pip install Flask-CORS
```

## 📚 Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [SQLite Documentation](https://www.sqlite.org/docs.html)

## 📄 License

MIT License - Feel free to use this project for personal or commercial purposes.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

## 📧 Support

For issues or questions:
1. Check existing issues on GitHub
2. Create a new issue with detailed description
3. Include error messages and screenshots

---

**Happy coding! 🚀**
