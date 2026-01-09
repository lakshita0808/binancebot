# Installation & Setup Guide

## Prerequisites

- **Operating System**: macOS, Linux, or Windows
- **Python**: 3.8 or higher
- **Internet Connection**: Required for API access
- **Binance Account**: Testnet account (not mainnet)

## Step-by-Step Installation

### 1. Verify Python Installation

```bash
python3 --version
# Should show Python 3.8 or higher
```

If Python is not installed, download from: https://www.python.org/downloads/

### 2. Clone/Download the Project

If you have the project folder, navigate to it:

```bash
cd ~/Desktop/BinanceBot
```

### 3. Create Virtual Environment (Recommended)

Virtual environments isolate your project dependencies:

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows (PowerShell):
venv\Scripts\Activate.ps1

# On Windows (Command Prompt):
venv\Scripts\activate.bat
```

You should see `(venv)` at the start of your terminal prompt after activation.

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `python-binance` - Binance API wrapper
- `requests` - HTTP library
- `python-dotenv` - Environment variable management
- `cryptography` - For secure API communication
- `python-dateutil` - Date/time utilities

### 5. Configure API Credentials

#### Get Testnet Credentials

1. **Visit Binance Testnet**: https://testnet.binancefuture.com
2. **Sign Up**: Create a testnet account (different from mainnet)
3. **Navigate to API Management**:
   - Click your account icon (top right)
   - Select "API Management"
4. **Create New API Key**:
   - Click "Create API Key"
   - Label: "TradingBot" (or your preference)
   - Select restrictions:
     - Restrict to IP: Add your computer's IP (or 0.0.0.0 for testing)
     - Enable Futures: Yes
     - Click "Create"
5. **Copy Credentials**:
   - Copy **API Key** (starts with long alphanumeric string)
   - Click "Edit restrictions" to view **Secret Key**
   - Copy **Secret Key** (also long string)

#### Configure .env File

```bash
# Copy example file to create .env
cp .env.example .env

# Edit .env with your credentials
nano .env
# or
vi .env
# or open with your text editor
```

The `.env` file should look like:
```
BINANCE_TESTNET_KEY=your_actual_api_key_here
BINANCE_TESTNET_SECRET=your_actual_api_secret_here
LOG_LEVEL=INFO
```

**Replace**:
- `your_actual_api_key_here` with your API key
- `your_actual_api_secret_here` with your API secret

### 6. Verify Installation

```bash
# Test imports
python3 -c "from bot import BasicBot; print('✓ Bot imported successfully')"

# Or run a simple test
python3 examples.py
```

## Running the Bot

### Method 1: Interactive CLI (Recommended)

```bash
# Make sure virtual environment is activated
source venv/bin/activate  # macOS/Linux

# Run the bot
python3 cli.py
```

You should see:
```
======================================================================
  BINANCE TRADING BOT - MAIN MENU
======================================================================

    1. View Account Balance
    2. Get Current Price
    ...
```

### Method 2: Using Main Entry Point

```bash
python3 main.py
```

### Method 3: Programmatic Usage

Create a Python script:
```python
from bot import BasicBot

bot = BasicBot("YOUR_API_KEY", "YOUR_SECRET", testnet=True)
balance = bot.get_balance()
print(f"Balance: ${balance}")
```

## File Structure After Installation

```
BinanceBot/
├── venv/                      # Virtual environment (created by you)
│   ├── bin/
│   ├── lib/
│   └── ...
├── logs/                      # Application logs (auto-created)
│   ├── bot.log               # Main application log
│   └── api_requests.log      # Detailed API requests
├── config/                    # Configuration
│   ├── __init__.py
│   └── settings.py
├── bot.py                    # Core bot class
├── cli.py                    # Interactive CLI
├── logger.py                 # Logging setup
├── main.py                   # Entry point
├── examples.py               # Code examples
├── .env                      # Your API credentials (created by you)
├── .env.example             # Template
├── .gitignore               # Git ignore rules
├── requirements.txt         # Python dependencies
├── setup.py                 # Setup script
├── README.md                # Full documentation
├── QUICKSTART.md            # Quick start guide
└── INSTALL.md              # This file
```

## Troubleshooting Installation

### Issue: `pip: command not found`
**Solution**: Python or pip not installed correctly
```bash
# Try with python3
python3 -m pip install -r requirements.txt

# Or reinstall Python from https://www.python.org/downloads/
```

### Issue: `ModuleNotFoundError: No module named 'binance'`
**Solution**: Dependencies not installed
```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

### Issue: `Permission denied: '.venv/bin/activate'`
**Solution**: Update file permissions
```bash
chmod +x venv/bin/activate
source venv/bin/activate
```

### Issue: `ERROR: API credentials not configured`
**Solution**: Check .env file
```bash
# Verify .env exists
ls -la .env

# Check it has credentials (not placeholder values)
cat .env

# Make sure you're using actual API key/secret, not the example values
```

### Issue: `Connection refused` or `ConnectionError`
**Solution**: Check internet and API status
```bash
# Test internet connection
ping google.com

# Verify Binance Testnet is up
curl https://testnet.binancefuture.com

# Check your firewall/VPN isn't blocking Binance
```

## Environment Setup Options

### Option A: Manual Setup (Recommended for Learning)
Follow the steps above - you'll understand the setup better.

### Option B: Automated Setup Script
```bash
# Make setup script executable
chmod +x setup.py

# Run setup script
python3 setup.py
```

## Post-Installation

### First Time Checklist

- [ ] Virtual environment created and activated
- [ ] Dependencies installed: `pip list | grep binance`
- [ ] `.env` file created with real API credentials
- [ ] Test connection: `python3 examples.py`
- [ ] Binance Testnet balance visible in CLI
- [ ] Read QUICKSTART.md for common tasks

### Verify Everything Works

```bash
# Activate virtual environment
source venv/bin/activate

# Test bot connection
python3 -c "
from bot import BasicBot
from config.settings import BINANCE_TESTNET_KEY, BINANCE_TESTNET_SECRET

bot = BasicBot(BINANCE_TESTNET_KEY, BINANCE_TESTNET_SECRET)
print('✓ Connection successful!')
print(f'✓ Account balance: {bot.get_balance()} USDT')
"
```

## Security Notes

🔐 **Never commit `.env` file** to version control
```bash
# .env is already in .gitignore, but double-check
cat .gitignore | grep .env
```

🔐 **Keep API Secret confidential**
- Don't share with anyone
- Don't paste in public forums
- Don't hardcode in scripts

🔐 **Use Testnet for Testing**
- Testnet funds are simulated
- Safe place to learn trading
- No real money at risk

🔐 **Restrict API Access**
- IP whitelist your computer
- Enable Futures trading only
- Disable withdrawal permissions

## Next Steps

1. ✓ Installation complete
2. → Read QUICKSTART.md for first trades
3. → Check examples.py for code patterns
4. → Review README.md for full documentation
5. → Start trading on testnet!

## Getting Help

### Check Logs
```bash
# View application log
tail -f logs/bot.log

# View API request log
tail -f logs/api_requests.log
```

### Review Documentation
- QUICKSTART.md - Get started fast
- README.md - Complete reference
- examples.py - Code examples
- Binance Docs: https://binance-docs.github.io/apidocs/futures/en/

### Verify Setup
```bash
# Check Python version
python3 --version

# Check virtual environment
which python3

# Check installed packages
pip list

# Test imports
python3 -c "import binance; from bot import BasicBot; print('✓ All imports OK')"
```

## Updating Packages

Keep packages up to date:
```bash
# Update all packages
pip install -r requirements.txt --upgrade

# Or update specific package
pip install python-binance --upgrade
```

## Deactivating Virtual Environment

When done, deactivate the virtual environment:
```bash
deactivate
```

Your terminal prompt should return to normal.

## Common Commands Reference

```bash
# Activate virtual environment
source venv/bin/activate

# Run the bot
python3 cli.py

# Run examples
python3 examples.py

# Check logs
tail -f logs/bot.log

# List installed packages
pip list

# Update packages
pip install -r requirements.txt --upgrade

# Deactivate virtual environment
deactivate
```

---

**Installation Complete!** Ready to trade on Binance Testnet? 🚀

Start with: `python3 cli.py`
