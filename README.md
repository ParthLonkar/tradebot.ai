Binance Futures Trading Bot (USDT-M Testnet)

A modular CLI-based trading bot that integrates with Binance Futures (USDT-M) Demo/Testnet API to place MARKET and LIMIT orders.

This project demonstrates:

- Secure API integration
- Modular project structure
- Input validation
- Logging
- Error handling
- Optional Streamlit frontend (bonus)



Features

- Place MARKET orders
- Place LIMIT orders
- BUY / SELL support
- Input validation
- Logging to file
- Error handling
- Testnet (Demo) safe environment
- Optional Streamlit UI


Setup Instructions

Clone the repository

```bash
git clone <your-repo-url>
cd trading_bot
-----
Setup Environment Variables
BINANCE_API_KEY=your_testnet_api_key
BINANCE_SECRET_KEY=your_testnet_secret_key
-----
Install Dependencies
pip install -r requirements.txt
-----
run the streamlit run app.py
streamlit run app.py
----
for client command line prompts
market order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity quantity
limit order
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity quantity --price price

Added extra assignment of imporved CLI UX (menus, prompts, validation messages)
to verify this run:
python extra.py

folder structure
trading_bot/
│
├── bot/                     # Core business logic
│   ├── __init__.py
│   ├── client.py            # Binance client setup
│   ├── orders.py            # Order execution logic
│   ├── validators.py        # Input validation
│   ├── logging_config.py    # Logging configuration
│
├── logs/                    # Log files (auto-created)
│   └── trading.log
│
├── enhanced_cli.py          # Interactive CLI (menu-based)
├── cli.py                   # Basic CLI (argparse version)
├── app.py                   # Optional Streamlit frontend
├── testapikeys.py           # API test script
│
├── .env                     # Environment variables (NOT pushed)
├── .env.example             # Example env template (safe to push)
├── .gitignore               # Ignore secrets & venv
├── requirements.txt
├── README.md

