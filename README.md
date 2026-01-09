# Binance Futures Trading Bot

A simplified, production-ready Python trading bot for Binance Futures Testnet with support for multiple order types, comprehensive logging, and interactive CLI.

## Features

**Core Features**
- Market and Limit order placement on Binance Futures Testnet
- Buy and Sell order sides support
- Real-time account balance and position monitoring
- Order status tracking and cancellation
- Comprehensive API request/response logging

**Advanced Features (Bonus)**
- Stop-Limit orders for risk management
- OCO (One-Cancels-Other) orders for advanced trading strategies
- Position information and unrealized P&L tracking
- Open orders management

**User Experience**
- Interactive command-line interface (CLI)
- Input validation and error handling
- Clear order output formatting
- Professional logging system

## Project Structure

```
BinanceBot/
├── bot.py                 # Core trading bot implementation
├── cli.py                 # Interactive CLI interface
├── logger.py              # Logging configuration
├── config/
│   ├── __init__.py
│   └── settings.py        # Configuration settings
├── logs/                  # Automatic log directory
│   ├── bot.log           # Main application log
│   └── api_requests.log  # Detailed API log
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── .gitignore            # Git ignore file
└── README.md             # This file
```

## Prerequisites

- Python 3.8+
- A Binance Testnet account
- Testnet API credentials (key and secret)

## Installation

### 1. Clone/Extract the Project
```bash
cd ~/Desktop/BinanceBot
```

### 2. Create Virtual Environment (Recommended)
```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate  # On Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure API Credentials

#### Step 1: Get Testnet Credentials
1. Go to https://testnet.binancefuture.com
2. Sign up for a testnet account
3. Navigate to API Management
4. Create new API key and secret
5. Make sure to restrict IP (optional but recommended)

#### Step 2: Set Environment Variables
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your credentials
nano .env
```

Your `.env` file should look like:
```
BINANCE_TESTNET_KEY=your_actual_api_key_here
BINANCE_TESTNET_SECRET=your_actual_api_secret_here
LOG_LEVEL=INFO
```

## Usage

### Run the Interactive CLI
```bash
python cli.py
```

### Menu Options

```
1. View Account Balance        # Check your USDT balance
2. Get Current Price           # Get price for any symbol
3. Place Market Order          # Place market buy/sell
4. Place Limit Order           # Place limit buy/sell
5. Place Stop-Limit Order      # Advanced order with stop
6. Place OCO Order             # One-Cancels-Other strategy
7. View Open Orders            # See all open orders
8. Cancel Order                # Cancel specific order
9. View Positions              # Check active positions
10. View Order Status          # Check specific order status
11. Exit                       # Close the bot
```

## API Credentials Setup Guide

### Creating Binance Testnet Account

1. **Visit Binance Testnet**: https://testnet.binancefuture.com
2. **Sign Up**: Create a new account (different from mainnet)
3. **Access API Management**:
   - Click on your account icon (top right)
   - Select "API Management"
4. **Create API Key**:
   - Set a label (e.g., "TradingBot")
   - Choose "Restricted" IP
   - Add your machine's IP (or use 0.0.0.0 for testing)
5. **Copy Credentials**:
   - Copy API Key and Secret to `.env` file
   - Keep Secret safe and never share

### Important Security Notes

**Never commit `.env` file to version control**
**Keep API secrets confidential**
**Use IP whitelisting for API keys**
**Testnet funds are not real - for testing only**

## Code Examples

### Using the Bot Programmatically

```python
from bot import BasicBot

# Initialize bot
bot = BasicBot(api_key="YOUR_KEY", api_secret="YOUR_SECRET", testnet=True)

# Get account balance
balance = bot.get_balance()
print(f"Balance: ${balance}")

# Get current price
price = bot.get_ticker_price("BTCUSDT")
print(f"BTC Price: ${price}")

# Place market order
order = bot.place_market_order("BTCUSDT", "BUY", 0.01)
print(f"Order ID: {order['orderId']}")

# Place limit order
limit_order = bot.place_limit_order("BTCUSDT", "BUY", 0.01, 40000)

# Place stop-limit order
stop_order = bot.place_stop_limit_order(
    symbol="BTCUSDT",
    side="SELL",
    quantity=0.01,
    price=45000,
    stop_price=44000
)

# Place OCO order
oco_order = bot.place_oco_order(
    symbol="BTCUSDT",
    side="SELL",
    quantity=0.01,
    price=46000,
    stop_price=44000,
    stop_limit_price=43900
)

# Cancel order
cancelled = bot.cancel_order("BTCUSDT", 12345678)

# Get open orders
orders = bot.get_open_orders("BTCUSDT")

# Get positions
positions = bot.get_position_info()

# Get order status
status = bot.get_order_status("BTCUSDT", 12345678)
```

## Logging

The bot maintains comprehensive logs in two files:

### `logs/bot.log` - Main Application Log
```
2024-01-10 14:32:15 - INFO - Bot initialized | Testnet: True | URL: https://testnet.binancefuture.com
2024-01-10 14:32:20 - INFO - TRADE ACTION: MARKET_ORDER_PLACED | Details: Symbol: BTCUSDT, Side: BUY, Quantity: 0.01, OrderID: 12345678
2024-01-10 14:32:25 - INFO - Market order placed - ID: 12345678, Status: FILLED
```

### `logs/api_requests.log` - Detailed API Log
```
2024-01-10 14:32:15 - INFO - REQUEST: POST /fapi/v1/order | Params: {'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.01}
2024-01-10 14:32:20 - INFO - RESPONSE: /fapi/v1/order | Status: 200 | Data: {...}
```

## Order Types Explained

### 1. Market Orders
- Executes immediately at current market price
- **When to use**: Quick entry/exit, no price guarantee
- **Example**: Buy 0.01 BTC at market price now

### 2. Limit Orders
- Executes only at specified price or better
- **When to use**: Precise entry at specific price
- **Example**: Buy 0.01 BTC only if price reaches $40,000
- **Time in Force**:
  - `GTC`: Good Till Cancelled (default)
  - `IOC`: Immediate or Cancel
  - `FOK`: Fill or Kill

### 3. Stop-Limit Orders
- Triggers limit order when price reaches stop price
- **When to use**: Risk management, stop losses
- **Example**: If BTC falls to $40,000 (stop), sell at $39,900 (limit)

### 4. OCO Orders (One-Cancels-Other)
- Two orders: one limit order and one stop order
- When one executes, the other is cancelled
- **When to use**: Profit taking with built-in stop loss
- **Example**: Sell at $45,000 (profit) OR $44,000 with stop at $43,900 (loss)

## Error Handling

The bot handles common errors gracefully:

```
✗ API Connection Error
✗ Invalid API Credentials
✗ Insufficient Balance
✗ Invalid Order Parameters
✗ Network Timeouts
✗ Rate Limiting
```

All errors are logged to `logs/bot.log` with full stack traces.

## Troubleshooting

### Issue: "API credentials not configured"
**Solution**: 
1. Make sure `.env` file exists (copy from `.env.example`)
2. Add your actual API key and secret
3. Restart the bot

### Issue: "Connection refused"
**Solution**:
1. Check internet connection
2. Verify Binance Testnet is accessible: https://testnet.binancefuture.com
3. Check if API credentials are correct

### Issue: "Insufficient Balance"
**Solution**:
1. Request testnet funds from Binance faucet
2. Reduce order quantity
3. Check current balance with option 1

### Issue: "Invalid quantity"
**Solution**:
1. Check minimum order size for the trading pair
2. Verify quantity format (no special characters)
3. Ensure quantity is positive number

## Binance API Documentation

For more information about Binance Futures API:
- Official Docs: https://binance-docs.github.io/apidocs/futures/en/
- WebSocket Guide: https://binance-docs.github.io/apidocs/futures/en/#websocket-market-streams
- Order Types: https://binance-docs.github.io/apidocs/futures/en/#new-order-trade

## Testing on Testnet

The testnet is perfect for:
- Testing strategies without real money
- Learning order placement mechanics
- Testing API integration
- Practicing trading workflows

**Important**: Testnet funds are simulated and have no real value.

## Advanced Features

### Custom Order Validation
You can extend the bot with custom validation:

```python
def validate_order(symbol, quantity, price):
    if quantity < 0.001:
        raise ValueError("Quantity too small")
    if price <= 0:
        raise ValueError("Price must be positive")
    return True
```

### Order History
Implement order history tracking:

```python
# Get trade history
trades = bot.client.futures_account_trades(symbol="BTCUSDT")
for trade in trades:
    print(f"Trade {trade['id']}: {trade['qty']} @ {trade['price']}")
```

### Risk Management
Implement position sizing:

```python
def calculate_position_size(balance, risk_percent, entry_price, stop_price):
    risk_amount = balance * (risk_percent / 100)
    price_diff = abs(entry_price - stop_price)
    position_size = risk_amount / price_diff
    return position_size
```

## Performance Considerations

- **Rate Limits**: Binance has rate limits (typically 1200 requests per minute)
- **Websockets**: For real-time data, consider using websocket streams
- **Order Execution**: Market orders execute faster than limit orders
- **Slippage**: Market orders may execute at different prices

## Security Best Practices

1. **API Key Management**
   - Use restricted API keys (not full account access)
   - IP whitelist your trading machine
   - Regularly rotate API keys

2. **Credential Storage**
   - Never hardcode API credentials
   - Use `.env` files (don't commit)
   - Consider environment variables in production

3. **Trading Limits**
   - Use leverage carefully
   - Implement position sizing
   - Set stop losses for all trades

4. **Testing**
   - Always test on testnet first
   - Start with small amounts on mainnet
   - Monitor all trades
