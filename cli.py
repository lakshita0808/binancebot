"""
Command-line Interface for Binance Trading Bot
Provides interactive CLI for placing orders and managing trades
"""
import os
import sys
from typing import Optional
from bot import BasicBot
from logger import logger
from config.settings import BINANCE_TESTNET_KEY, BINANCE_TESTNET_SECRET
import json


class TradingBotCLI:
    """
    Interactive CLI for the Trading Bot
    """
    
    def __init__(self, api_key: str = None, api_secret: str = None):
        """
        Initialize the CLI with API credentials
        
        Args:
            api_key (str): Binance Testnet API key
            api_secret (str): Binance Testnet API secret
        """
        self.api_key = api_key or BINANCE_TESTNET_KEY
        self.api_secret = api_secret or BINANCE_TESTNET_SECRET
        
        # Validate credentials (detect placeholders or missing values)
        def _is_placeholder(val: Optional[str]) -> bool:
            if not val:
                return True
            v = val.strip().lower()
            return v.startswith("your") or "your_" in v or "testnet" in v or v in ("none", "")

        if _is_placeholder(self.api_key) or _is_placeholder(self.api_secret):
            print("\n" + "="*70)
            print("ERROR: API credentials not configured!")
            print("="*70)
            print("\nPlease set your Binance Testnet credentials:")
            print("1. Copy or rename `.env.example` to `.env`")
            print("2. Add your API key and secret to `.env` file")
            print("3. Run the bot again")
            print("\nTo get testnet credentials:")
            print("   Visit: https://testnet.binancefuture.com")
            print("="*70 + "\n")
            sys.exit(1)
        
        try:
            self.bot = BasicBot(self.api_key, self.api_secret, testnet=True)
            print("\n✓ Connected to Binance Futures Testnet")
        except Exception as e:
            print(f"\n✗ Failed to connect to Binance: {str(e)}")
            sys.exit(1)
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def print_header(self, title: str):
        """Print formatted header"""
        print("\n" + "="*70)
        print(f"  {title}")
        print("="*70)
    
    def print_menu(self):
        """Display main menu"""
        self.print_header("BINANCE TRADING BOT - MAIN MENU")
        print("""
    1. View Account Balance
    2. Get Current Price
    3. Place Market Order
    4. Place Limit Order
    5. Place Stop-Limit Order
    6. Place OCO Order
    7. View Open Orders
    8. Cancel Order
    9. View Positions
    10. View Order Status
    11. Exit
        """)
    
    def get_account_balance(self):
        """Fetch and display account balance"""
        self.print_header("ACCOUNT BALANCE")
        try:
            balance = self.bot.get_balance()
            print(f"\nAvailable USDT Balance: ${balance:,.2f}")
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def get_current_price(self):
        """Get current price for a symbol"""
        self.print_header("GET CURRENT PRICE")
        try:
            symbol = input("\nEnter symbol (e.g., BTCUSDT): ").strip().upper()
            if not symbol:
                print("Invalid symbol")
                return
            
            price = self.bot.get_ticker_price(symbol)
            print(f"\n{symbol} Current Price: ${price:,.2f}")
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def place_market_order(self):
        """Place a market order"""
        self.print_header("PLACE MARKET ORDER")
        try:
            symbol = input("\nEnter symbol (e.g., BTCUSDT): ").strip().upper()
            side = input("Enter side (BUY/SELL): ").strip().upper()
            quantity = float(input("Enter quantity: "))
            
            if not symbol or side not in ['BUY', 'SELL'] or quantity <= 0:
                print("Invalid input")
                return
            
            print(f"\nPlacing {side} market order: {quantity} {symbol}...")
            order = self.bot.place_market_order(symbol, side, quantity)
            self.print_order_details(order)
        except ValueError:
            print("Invalid quantity. Please enter a number.")
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def place_limit_order(self):
        """Place a limit order"""
        self.print_header("PLACE LIMIT ORDER")
        try:
            symbol = input("\nEnter symbol (e.g., BTCUSDT): ").strip().upper()
            side = input("Enter side (BUY/SELL): ").strip().upper()
            quantity = float(input("Enter quantity: "))
            price = float(input("Enter limit price: "))
            time_in_force = input("Enter time in force (GTC/IOC/FOK) [default: GTC]: ").strip().upper() or "GTC"
            
            if not symbol or side not in ['BUY', 'SELL'] or quantity <= 0 or price <= 0:
                print("Invalid input")
                return
            
            if time_in_force not in ['GTC', 'IOC', 'FOK']:
                print("Invalid time in force")
                return
            
            print(f"\nPlacing {side} limit order: {quantity} {symbol} @ ${price:,.2f}...")
            order = self.bot.place_limit_order(symbol, side, quantity, price, time_in_force)
            self.print_order_details(order)
        except ValueError:
            print("Invalid input. Please enter valid numbers.")
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def place_stop_limit_order(self):
        """Place a stop-limit order"""
        self.print_header("PLACE STOP-LIMIT ORDER")
        try:
            symbol = input("\nEnter symbol (e.g., BTCUSDT): ").strip().upper()
            side = input("Enter side (BUY/SELL): ").strip().upper()
            quantity = float(input("Enter quantity: "))
            price = float(input("Enter limit price: "))
            stop_price = float(input("Enter stop price (trigger): "))
            time_in_force = input("Enter time in force (GTC/IOC/FOK) [default: GTC]: ").strip().upper() or "GTC"
            
            if not symbol or side not in ['BUY', 'SELL'] or quantity <= 0 or price <= 0 or stop_price <= 0:
                print("Invalid input")
                return
            
            if time_in_force not in ['GTC', 'IOC', 'FOK']:
                print("Invalid time in force")
                return
            
            print(f"\nPlacing {side} stop-limit order: {quantity} {symbol}...")
            print(f"  Limit Price: ${price:,.2f}")
            print(f"  Stop Price: ${stop_price:,.2f}")
            
            order = self.bot.place_stop_limit_order(symbol, side, quantity, price, stop_price, time_in_force)
            self.print_order_details(order)
        except ValueError:
            print("Invalid input. Please enter valid numbers.")
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def place_oco_order(self):
        """Place an OCO (One-Cancels-Other) order"""
        self.print_header("PLACE OCO ORDER (One-Cancels-Other)")
        try:
            symbol = input("\nEnter symbol (e.g., BTCUSDT): ").strip().upper()
            side = input("Enter side (BUY/SELL): ").strip().upper()
            quantity = float(input("Enter quantity: "))
            price = float(input("Enter limit price: "))
            stop_price = float(input("Enter stop price (trigger): "))
            stop_limit_price = float(input("Enter stop limit price: "))
            time_in_force = input("Enter time in force (GTC/IOC/FOK) [default: GTC]: ").strip().upper() or "GTC"
            
            if not symbol or side not in ['BUY', 'SELL'] or quantity <= 0 or price <= 0 or stop_price <= 0:
                print("Invalid input")
                return
            
            if time_in_force not in ['GTC', 'IOC', 'FOK']:
                print("Invalid time in force")
                return
            
            print(f"\nPlacing {side} OCO order: {quantity} {symbol}...")
            print(f"  Limit Price: ${price:,.2f}")
            print(f"  Stop Price: ${stop_price:,.2f}")
            print(f"  Stop Limit Price: ${stop_limit_price:,.2f}")
            
            order = self.bot.place_oco_order(symbol, side, quantity, price, stop_price, stop_limit_price, time_in_force)
            self.print_order_details(order)
        except ValueError:
            print("Invalid input. Please enter valid numbers.")
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def view_open_orders(self):
        """View all open orders"""
        self.print_header("OPEN ORDERS")
        try:
            symbol = input("\nEnter symbol filter (leave empty for all): ").strip().upper() or None
            orders = self.bot.get_open_orders(symbol)
            
            if not orders:
                print("\nNo open orders found.")
                return
            
            print(f"\nFound {len(orders)} open order(s):\n")
            for order in orders:
                formatted = self.bot.format_order_output(order)
                self.print_order_summary(formatted)
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def cancel_order_prompt(self):
        """Cancel an order"""
        self.print_header("CANCEL ORDER")
        try:
            symbol = input("\nEnter symbol (e.g., BTCUSDT): ").strip().upper()
            order_id = int(input("Enter order ID: "))
            
            if not symbol or order_id <= 0:
                print("Invalid input")
                return
            
            confirm = input(f"\nCancel order {order_id}? (yes/no): ").strip().lower()
            if confirm != 'yes':
                print("Cancelled.")
                return
            
            result = self.bot.cancel_order(symbol, order_id)
            print(f"\n✓ Order {order_id} cancelled successfully")
            self.print_order_details(result)
        except ValueError:
            print("Invalid order ID. Please enter a number.")
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def view_positions(self):
        """View active positions"""
        self.print_header("ACTIVE POSITIONS")
        try:
            symbol = input("\nEnter symbol filter (leave empty for all): ").strip().upper() or None
            positions = self.bot.get_position_info(symbol)
            
            if not positions:
                print("\nNo active positions found.")
                return
            
            print(f"\nFound {len(positions)} active position(s):\n")
            for pos in positions:
                self.print_position_summary(pos)
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def view_order_status(self):
        """Check status of a specific order"""
        self.print_header("ORDER STATUS")
        try:
            symbol = input("\nEnter symbol (e.g., BTCUSDT): ").strip().upper()
            order_id = int(input("Enter order ID: "))
            
            if not symbol or order_id <= 0:
                print("Invalid input")
                return
            
            order = self.bot.get_order_status(symbol, order_id)
            formatted = self.bot.format_order_output(order)
            self.print_order_details(formatted)
        except ValueError:
            print("Invalid order ID. Please enter a number.")
        except Exception as e:
            print(f"Error: {str(e)}")
    
    def print_order_details(self, order):
        """Print detailed order information"""
        if isinstance(order, dict) and 'order_id' not in order:
            # Raw order response
            formatted = self.bot.format_order_output(order)
        else:
            formatted = order
        
        print("\n" + "-"*70)
        print(f"Order ID:        {formatted.get('order_id')}")
        print(f"Symbol:          {formatted.get('symbol')}")
        print(f"Side:            {formatted.get('side')}")
        print(f"Type:            {formatted.get('type')}")
        print(f"Status:          {formatted.get('status')}")
        print(f"Quantity:        {formatted.get('quantity', 0):.8f}")
        if formatted.get('price'):
            print(f"Price:           ${formatted.get('price', 0):,.2f}")
        if formatted.get('stop_price'):
            print(f"Stop Price:      ${formatted.get('stop_price', 0):,.2f}")
        print(f"Executed:        {formatted.get('executed_quantity', 0):.8f}")
        print(f"Time:            {formatted.get('time')}")
        print("-"*70)
    
    def print_order_summary(self, order):
        """Print summary of an order"""
        print(f"ID: {order['order_id']} | {order['symbol']} | {order['side']} {order['type']} | Qty: {order['quantity']:.8f} | Status: {order['status']}")
    
    def print_position_summary(self, position):
        """Print summary of a position"""
        symbol = position['symbol']
        amount = float(position['positionAmt'])
        entry_price = float(position['entryPrice'])
        mark_price = float(position['markPrice'])
        unrealized_pnl = float(position['unRealizedProfit'])
        
        side = "LONG" if amount > 0 else "SHORT"
        print(f"{symbol} | {side} | Qty: {abs(amount):.8f} @ ${entry_price:,.2f} | Mark: ${mark_price:,.2f} | PnL: ${unrealized_pnl:,.2f}")
    
    def run(self):
        """Run the CLI menu loop"""
        while True:
            try:
                self.print_menu()
                choice = input("\nEnter your choice (1-11): ").strip()
                
                if choice == '1':
                    self.get_account_balance()
                elif choice == '2':
                    self.get_current_price()
                elif choice == '3':
                    self.place_market_order()
                elif choice == '4':
                    self.place_limit_order()
                elif choice == '5':
                    self.place_stop_limit_order()
                elif choice == '6':
                    self.place_oco_order()
                elif choice == '7':
                    self.view_open_orders()
                elif choice == '8':
                    self.cancel_order_prompt()
                elif choice == '9':
                    self.view_positions()
                elif choice == '10':
                    self.view_order_status()
                elif choice == '11':
                    print("\n✓ Exiting Trading Bot. Goodbye!")
                    break
                else:
                    print("\nInvalid choice. Please try again.")
                
                if choice in ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']:
                    input("\nPress Enter to continue...")
            
            except KeyboardInterrupt:
                print("\n\n✓ Bot interrupted by user. Exiting...")
                break
            except Exception as e:
                logger.error(f"Unexpected error in CLI: {str(e)}")
                print(f"\nUnexpected error: {str(e)}")
                input("\nPress Enter to continue...")


def main():
    """Main entry point"""
    print("\n" + "="*70)
    print("  BINANCE FUTURES TRADING BOT (TESTNET)")
    print("="*70)
    
    cli = TradingBotCLI()
    cli.run()


if __name__ == "__main__":
    main()
