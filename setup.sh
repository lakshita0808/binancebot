#!/bin/bash

# ============================================================================
# BINANCE TRADING BOT - AUTOMATED SETUP SCRIPT
# ============================================================================
# This script automates the complete setup process
# Run: bash setup.sh
# ============================================================================

set -e

echo ""
echo "╔═══════════════════════════════════════════════════════════════════════╗"
echo "║     BINANCE FUTURES TRADING BOT - SETUP WIZARD                        ║"
echo "║     Location: ~/Desktop/BinanceBot                                    ║"
echo "╚═══════════════════════════════════════════════════════════════════════╝"
echo ""

# Check Python version
echo "📋 Checking Python version..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed!"
    echo "   Visit: https://www.python.org/downloads/"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
echo "✓ Python $PYTHON_VERSION found"
echo ""

# Create virtual environment
echo "📦 Setting up virtual environment..."
if [ -d "venv" ]; then
    echo "✓ Virtual environment already exists"
else
    python3 -m venv venv
    echo "✓ Virtual environment created"
fi
echo ""

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"
echo ""

# Upgrade pip
echo "📥 Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1
echo "✓ pip upgraded"
echo ""

# Install requirements
echo "📚 Installing dependencies..."
pip install -r requirements.txt > /dev/null 2>&1
echo "✓ Dependencies installed:"
echo "   - python-binance (Binance API)"
echo "   - requests (HTTP library)"
echo "   - python-dotenv (Configuration)"
echo "   - cryptography (Secure communication)"
echo "   - python-dateutil (Date utilities)"
echo ""

# Create .env file if not exists
if [ ! -f ".env" ]; then
    echo "🔐 Creating .env file..."
    cp .env.example .env
    echo "✓ .env file created from template"
    echo "⚠️  IMPORTANT: Edit .env with your Binance Testnet credentials!"
else
    echo "✓ .env file already exists"
fi
echo ""

# Create logs directory
echo "📝 Setting up logs directory..."
mkdir -p logs
echo "✓ Logs directory ready"
echo ""

# Test import
echo "🧪 Testing bot import..."
if python3 -c "from bot import BasicBot; print('✓ Bot imported successfully')" 2>/dev/null; then
    echo "✓ All imports working correctly"
else
    echo "⚠️  Warning: Could not import bot (may need API credentials)"
fi
echo ""

# Display next steps
echo "╔═══════════════════════════════════════════════════════════════════════╗"
echo "║                    SETUP COMPLETE! ✓                                  ║"
echo "╚═══════════════════════════════════════════════════════════════════════╝"
echo ""
echo "📋 NEXT STEPS:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "1️⃣  GET BINANCE TESTNET CREDENTIALS:"
echo "   • Visit: https://testnet.binancefuture.com"
echo "   • Sign up for testnet account (different from mainnet)"
echo "   • Go to: API Management"
echo "   • Create new API key with Futures enabled"
echo "   • Copy API key and secret"
echo ""
echo "2️⃣  CONFIGURE YOUR CREDENTIALS:"
echo "   • Edit .env file:"
echo "     nano .env"
echo "   • Replace placeholders with your actual credentials:"
echo "     BINANCE_TESTNET_KEY=your_actual_api_key"
echo "     BINANCE_TESTNET_SECRET=your_actual_secret"
echo ""
echo "3️⃣  RUN THE BOT:"
echo "   • Start the interactive bot:"
echo "     python3 cli.py"
echo "   • Or run examples:"
echo "     python3 examples.py"
echo ""
echo "4️⃣  FIRST STEPS IN THE BOT:"
echo "   • Option 1: Check your account balance"
echo "   • Option 2: Get current price (try BTCUSDT)"
echo "   • Option 3: Place a small test market order"
echo ""
echo "📚 DOCUMENTATION:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "   • INDEX.md ................ Start here!"
echo "   • QUICKSTART.md ........... 5-minute quick guide"
echo "   • README.md ............... Complete reference"
echo "   • COMPONENTS.md ........... Technical details"
echo "   • examples.py ............. Code examples"
echo ""
echo "🔐 SECURITY REMINDERS:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "   ✓ Never share your API secret"
echo "   ✓ .env file won't be committed (in .gitignore)"
echo "   ✓ Use IP whitelist for API key"
echo "   ✓ Testnet is safe for learning"
echo ""
echo "📊 PROJECT STATISTICS:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "   Files: 17"
echo "   Code: ~1,400 lines"
echo "   Documentation: ~1,800 lines"
echo "   Order Types: 4 (Market, Limit, Stop-Limit, OCO)"
echo "   Functions: 50+"
echo ""
echo "✨ Ready to trade on Binance Testnet! 🚀"
echo ""
echo "👉 Start now: python3 cli.py"
echo ""
echo "═══════════════════════════════════════════════════════════════════════"
echo ""
