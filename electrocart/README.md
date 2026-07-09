# ElectroCart - Full Stack E-Commerce Platform

## Overview
ElectroCart is a full-stack e-commerce platform built with Python Flask backend, HTML/CSS/JavaScript frontend, and Telegram bot integration for notifications.

## Project Structure
```
electrocart/
├── backend/
│   ├── main.py              # Flask API server
│   ├── database.py          # Database operations
│   ├── telegram_notify.py   # Telegram notifications
│   ├── requirements.txt     # Python dependencies
│   └── .env.example         # Environment variables template
├── frontend/
│   ├── index.html           # Main page
│   ├── styles.css           # Styling
│   └── app.js              # Frontend logic
├── telegram_bot/
│   ├── texts.py            # Bot messages
│   └── requirements.txt     # Bot dependencies
└── README.md
```

## Features
- 🛍️ Product browsing and search
- 🛒 Shopping cart management
- 💳 Checkout process
- 📱 Telegram notifications for orders
- 📊 Inventory management
- 🔐 User authentication

## Setup

### Backend Setup
```bash
cd electrocart/backend
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your configuration
python main.py
```

### Frontend Setup
```bash
# Serve the frontend files
python -m http.server 8000
```

### Telegram Bot Setup
```bash
cd electrocart/telegram_bot
pip install -r requirements.txt
python bot.py
```

## Configuration
Create a `.env` file based on `.env.example` and fill in your configuration:
- Database URL
- Telegram Bot Token
- API endpoints
- Security keys

## API Endpoints
- `GET /api/products` - Get all products
- `GET /api/products/<id>` - Get product details
- `POST /api/cart` - Add to cart
- `GET /api/cart/<user_id>` - Get user cart
- `POST /api/checkout` - Process checkout

## Technologies
- **Backend**: Python, Flask, SQLite
- **Frontend**: HTML, CSS, JavaScript
- **Notifications**: Telegram Bot API
- **Database**: SQLite

## License
MIT License - feel free to use this project for your own purposes.

## Support
For issues or questions, please create an issue in the repository.
