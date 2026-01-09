"""
Logging configuration for Trading Bot
Logs API requests, responses, errors, and trading activities
"""
import logging
import os
from datetime import datetime
from config.settings import LOG_LEVEL, LOG_DIR, LOG_FILE

# Create logs directory if it doesn't exist
os.makedirs(LOG_DIR, exist_ok=True)

# Create logger
logger = logging.getLogger("TradingBot")
logger.setLevel(getattr(logging, LOG_LEVEL))

# Create formatters
detailed_formatter = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

simple_formatter = logging.Formatter(
    '%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# File handler
file_handler = logging.FileHandler(LOG_FILE)
file_handler.setLevel(getattr(logging, LOG_LEVEL))
file_handler.setFormatter(detailed_formatter)

# Console handler
console_handler = logging.StreamHandler()
console_handler.setLevel(getattr(logging, LOG_LEVEL))
console_handler.setFormatter(simple_formatter)

# Add handlers to logger
logger.addHandler(file_handler)
logger.addHandler(console_handler)

# Create specialized loggers
api_logger = logging.getLogger("API")
api_logger.setLevel(logging.DEBUG)
api_handler = logging.FileHandler(os.path.join(LOG_DIR, "api_requests.log"))
api_handler.setFormatter(detailed_formatter)
api_logger.addHandler(api_handler)

def log_api_request(method, endpoint, params=None):
    """Log API request details"""
    api_logger.info(f"REQUEST: {method} {endpoint} | Params: {params}")

def log_api_response(endpoint, status_code, response_data=None):
    """Log API response details"""
    api_logger.info(f"RESPONSE: {endpoint} | Status: {status_code} | Data: {response_data}")

def log_api_error(endpoint, error_message):
    """Log API errors"""
    api_logger.error(f"ERROR: {endpoint} | {error_message}")

def log_trade_action(action, details):
    """Log trading actions"""
    logger.info(f"TRADE ACTION: {action} | Details: {details}")

def log_order_status(order_id, status, details=None):
    """Log order status changes"""
    logger.info(f"ORDER {order_id}: {status} | {details or ''}")
