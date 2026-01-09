"""
Example usage of the Trading Bot
This file shows how to use the BasicBot class programmatically
"""
from bot import BasicBot
from config.settings import BINANCE_TESTNET_KEY, BINANCE_TESTNET_SECRET
from logger import logger


def example_basic_operations():
    """Example: Basic bot operations"""
    print("\n=== EXAMPLE: Basic Operations ===\n")
    
    # Initialize bot
    bot = BasicBot(BINANCE_TESTNET_KEY, BINANCE_TESTNET_SECRET, testnet=True)
    
    try:
        # Get account balance
        balance = bot.get_balance()
        print(f"Account Balance: ${balance:,.2f}")
        
        # Get current price
        price = bot.get_ticker_price("BTCUSDT")
        print(f"BTC/USDT Current Price: ${price:,.2f}")
        
        # Get account info
        account = bot.get_account_info()
        print(f"Total Wallet Balance: ${account.get('totalWalletBalance', 0)}")
        
    except Exception as e:
        print(f"Error: {str(e)}")


def example_market_order():
    """Example: Place market order"""
    print("\n=== EXAMPLE: Market Order ===\n")
    
    bot = BasicBot(BINANCE_TESTNET_KEY, BINANCE_TESTNET_SECRET, testnet=True)
    
    try:
        # Place market buy order
        order = bot.place_market_order("BTCUSDT", "BUY", 0.001)
        formatted = bot.format_order_output(order)
        
        print(f"Order Placed Successfully!")
        print(f"Order ID: {formatted['order_id']}")
        print(f"Status: {formatted['status']}")
        print(f"Executed: {formatted['executed_quantity']} BTC")
        
    except Exception as e:
        print(f"Error placing order: {str(e)}")


def example_limit_order():
    """Example: Place limit order"""
    print("\n=== EXAMPLE: Limit Order ===\n")
    
    bot = BasicBot(BINANCE_TESTNET_KEY, BINANCE_TESTNET_SECRET, testnet=True)
    
    try:
        # Place limit buy order at specific price
        order = bot.place_limit_order(
            symbol="BTCUSDT",
            side="BUY",
            quantity=0.001,
            price=30000,
            time_in_force="GTC"
        )
        formatted = bot.format_order_output(order)
        
        print(f"Limit Order Placed!")
        print(f"Order ID: {formatted['order_id']}")
        print(f"Price: ${formatted['price']:,.2f}")
        print(f"Status: {formatted['status']}")
        
    except Exception as e:
        print(f"Error placing limit order: {str(e)}")


def example_stop_limit_order():
    """Example: Place stop-limit order"""
    print("\n=== EXAMPLE: Stop-Limit Order ===\n")
    
    bot = BasicBot(BINANCE_TESTNET_KEY, BINANCE_TESTNET_SECRET, testnet=True)
    
    try:
        # Place stop-limit sell order
        order = bot.place_stop_limit_order(
            symbol="BTCUSDT",
            side="SELL",
            quantity=0.001,
            price=45000,  # Limit price
            stop_price=46000,  # Trigger price
            time_in_force="GTC"
        )
        formatted = bot.format_order_output(order)
        
        print(f"Stop-Limit Order Placed!")
        print(f"Order ID: {formatted['order_id']}")
        print(f"Limit Price: ${formatted['price']:,.2f}")
        print(f"Stop Price: ${formatted['stop_price']:,.2f}")
        
    except Exception as e:
        print(f"Error placing stop-limit order: {str(e)}")


def example_oco_order():
    """Example: Place OCO order"""
    print("\n=== EXAMPLE: OCO Order ===\n")
    
    bot = BasicBot(BINANCE_TESTNET_KEY, BINANCE_TESTNET_SECRET, testnet=True)
    
    try:
        # Place OCO order: take profit at 50k or stop at 44k
        order = bot.place_oco_order(
            symbol="BTCUSDT",
            side="SELL",
            quantity=0.001,
            price=50000,  # Take profit limit
            stop_price=44000,  # Stop trigger
            stop_limit_price=43900  # Stop limit
        )
        formatted = bot.format_order_output(order)
        
        print(f"OCO Order Placed!")
        print(f"Order ID: {formatted['order_id']}")
        print(f"Take Profit: ${formatted['price']:,.2f}")
        print(f"Stop Loss: ${formatted['stop_price']:,.2f}")
        
    except Exception as e:
        print(f"Error placing OCO order: {str(e)}")


def example_view_orders():
    """Example: View open orders"""
    print("\n=== EXAMPLE: View Open Orders ===\n")
    
    bot = BasicBot(BINANCE_TESTNET_KEY, BINANCE_TESTNET_SECRET, testnet=True)
    
    try:
        orders = bot.get_open_orders("BTCUSDT")
        
        if not orders:
            print("No open orders found")
            return
        
        print(f"Found {len(orders)} open order(s):\n")
        for order in orders:
            formatted = bot.format_order_output(order)
            print(f"ID: {formatted['order_id']} | {formatted['symbol']} | "
                  f"{formatted['side']} {formatted['type']} | "
                  f"Qty: {formatted['quantity']} | Status: {formatted['status']}")
        
    except Exception as e:
        print(f"Error fetching orders: {str(e)}")


def example_view_positions():
    """Example: View positions"""
    print("\n=== EXAMPLE: View Positions ===\n")
    
    bot = BasicBot(BINANCE_TESTNET_KEY, BINANCE_TESTNET_SECRET, testnet=True)
    
    try:
        positions = bot.get_position_info()
        
        if not positions:
            print("No active positions found")
            return
        
        print(f"Active Positions:\n")
        for pos in positions:
            symbol = pos['symbol']
            amount = float(pos['positionAmt'])
            entry_price = float(pos['entryPrice'])
            mark_price = float(pos['markPrice'])
            unrealized_pnl = float(pos['unRealizedProfit'])
            
            side = "LONG" if amount > 0 else "SHORT"
            print(f"{symbol} | {side} | Qty: {abs(amount)} @ ${entry_price:,.2f} | "
                  f"Mark: ${mark_price:,.2f} | PnL: ${unrealized_pnl:,.2f}")
        
    except Exception as e:
        print(f"Error fetching positions: {str(e)}")


def example_cancel_order():
    """Example: Cancel an order"""
    print("\n=== EXAMPLE: Cancel Order ===\n")
    
    bot = BasicBot(BINANCE_TESTNET_KEY, BINANCE_TESTNET_SECRET, testnet=True)
    
    try:
        # First, get an open order
        orders = bot.get_open_orders("BTCUSDT")
        
        if not orders:
            print("No open orders to cancel")
            return
        
        order_id = orders[0]['orderId']
        
        # Cancel the order
        result = bot.cancel_order("BTCUSDT", order_id)
        print(f"Order {order_id} cancelled successfully!")
        
    except Exception as e:
        print(f"Error cancelling order: {str(e)}")


if __name__ == "__main__":
    print("\n" + "="*70)
    print("  BINANCE TRADING BOT - USAGE EXAMPLES")
    print("="*70)
    
    # Uncomment the examples you want to run
    # Note: Make sure API credentials are configured in .env
    
    example_basic_operations()
    # example_market_order()
    # example_limit_order()
    # example_stop_limit_order()
    # example_oco_order()
    # example_view_orders()
    # example_view_positions()
    # example_cancel_order()
    
    print("\n" + "="*70)
    print("For interactive usage, run: python cli.py")
    print("="*70 + "\n")
