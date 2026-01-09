"""
Configuration settings for Binance Trading Bot
"""
import os
from pathlib import Path

# Load environment variables from .env file
from dotenv import load_dotenv
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

# Binance Testnet Configuration
BINANCE_TESTNET_URL = "https://testnet.binancefuture.com"
BINANCE_TESTNET_KEY = os.getenv("BINANCE_TESTNET_KEY", "your_api_key_here")
BINANCE_TESTNET_SECRET = os.getenv("BINANCE_TESTNET_SECRET", "your_api_secret_here")

# Logging Configuration
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_DIR = os.path.join(os.path.dirname(__file__), "..", "logs")
LOG_FILE = os.path.join(LOG_DIR, "bot.log")

# Trading Configuration
DEFAULT_SYMBOL = "BTCUSDT"
DEFAULT_QUANTITY = 0.01
DEFAULT_LEVERAGE = 1

# Order Types
ORDER_TYPES = {
    "market": "MARKET",
    "limit": "LIMIT",
    "stop_limit": "STOP",
    "oco": "OCO"
}

# Order Sides
ORDER_SIDES = {
    "buy": "BUY",
    "sell": "SELL"
}

# Position Sides (for futures)
POSITION_SIDES = {
    "long": "LONG",
    "short": "SHORT"
}
