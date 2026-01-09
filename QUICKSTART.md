# Quick Start Guide

## 5-Minute Setup

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Configure API Credentials

Create a `.env` file (copy from `.env.example`):
```bash
cp .env.example .env
```

Edit `.env` with your Binance Testnet credentials:
```
BINANCE_TESTNET_KEY=your_api_key_here
BINANCE_TESTNET_SECRET=your_api_secret_here
LOG_LEVEL=INFO
```

### Step 3: Run the Bot
```bash
python cli.py
```

You should see:
```
======================================================================
  BINANCE TRADING BOT - MAIN MENU
======================================================================

    1. View Account Balance
    2. Get Current Price
    3. Place Market Order
    ...
```

## Common Tasks

### Get Your Account Balance
```
Menu > Option 1 > View Account Balance
```

### Place a Buy Order
```
Menu > Option 3 (Market) or 4 (Limit)
Symbol: BTCUSDT
Side: BUY
Quantity: 0.001
(Price for limit orders)
```

### Check Your Positions
```
Menu > Option 9 > View Positions
```

### Set a Stop Loss
```
Menu > Option 5 > Place Stop-Limit Order
Symbol: BTCUSDT
Side: SELL
Quantity: 0.001
Limit Price: 39000
Stop Price: 40000
```

## Getting API Credentials

1. Go to: https://testnet.binancefuture.com
2. Sign up (testnet account, separate from mainnet)
3. Click account icon → API Management
4. Create new API key
5. Copy key and secret to `.env`

## Example Commands

### View Current Price
```
1. Option 2: Get Current Price
2. Enter symbol: ETHUSDT
3. Get price in USDT
```

### Place Market Order
```
1. Option 3: Place Market Order
2. Symbol: BTCUSDT
3. Side: BUY
4. Quantity: 0.01
5. Order executes immediately at market price
```

### Place Limit Order
```
1. Option 4: Place Limit Order
2. Symbol: BTCUSDT
3. Side: BUY
4. Quantity: 0.01
5. Price: 35000
6. Order waits until price reaches 35000
```

## Troubleshooting

### "API credentials not configured"
- Check `.env` file exists
- Verify it has your actual API key and secret
- Restart the bot

### "Connection failed"
- Check internet connection
- Verify Binance Testnet is up: https://testnet.binancefuture.com
- Check if API credentials are correct

### "Insufficient Balance"
- You may need testnet funds
- Check current balance (Option 1)
- Use smaller order quantities

## Test Workflow

1. **Check Balance** (Option 1)
2. **Get Price** (Option 2) - see current BTCUSDT price
3. **Place Market Order** (Option 3) - buy 0.001 BTC
4. **View Orders** (Option 7) - see your order
5. **View Positions** (Option 9) - see your position
6. **Cancel Order** (Option 8) - cancel if needed

## Advanced Orders

### Stop-Limit Order (Option 5)
Sell 0.01 BTC if price drops to 40000 at price 39900

### OCO Order (Option 6)
Sell at 50000 (profit) OR 44000 trigger with 43900 limit

## Tips

- Start with small quantities (0.001 BTC)
- Use GTC (Good Till Cancelled) for persistent orders
- Always set stop losses for protection
- Test on testnet thoroughly before mainnet
- Monitor logs in `logs/` directory

## Files & Locations

```
BinanceBot/
├── cli.py           - Run this to start bot
├── bot.py           - Core trading logic
├── logger.py        - Logging setup
├── examples.py      - Code examples
├── .env             - Your API credentials (create this!)
├── logs/            - App logs saved here
├── config/
│   └── settings.py  - Configuration
└── requirements.txt - Python packages
```

## Next Steps

1. ✓ Install dependencies
2. ✓ Configure `.env` 
3. ✓ Run `python cli.py`
4. ✓ Test basic operations
5. ✓ Read full README.md
6. ✓ Check examples.py for code usage
7. ✓ Monitor logs for activity

## Support

- Check logs: `logs/bot.log`
- See examples: `examples.py`
- Read full docs: `README.md`
- Binance API docs: https://binance-docs.github.io/apidocs/futures/en/

**You're ready to trade on Binance Testnet!** 🚀
