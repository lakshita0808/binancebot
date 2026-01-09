"""
Core Trading Bot implementation for Binance Futures Testnet
"""
import requests
import json
from datetime import datetime
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from logger import logger, log_api_request, log_api_response, log_api_error, log_trade_action, log_order_status
from config.settings import (
    BINANCE_TESTNET_KEY, BINANCE_TESTNET_SECRET, 
    BINANCE_TESTNET_URL, ORDER_TYPES, ORDER_SIDES, POSITION_SIDES
)


class BasicBot:
    """
    Simplified Trading Bot for Binance Futures Testnet
    Supports market, limit, stop-limit, and OCO orders
    """
    
    def __init__(self, api_key, api_secret, testnet=True):
        """
        Initialize the trading bot with API credentials
        
        Args:
            api_key (str): Binance API key
            api_secret (str): Binance API secret
            testnet (bool): Use testnet if True, mainnet if False
        """
        self.api_key = api_key
        self.api_secret = api_secret
        self.testnet = testnet
        self.base_url = BINANCE_TESTNET_URL if testnet else "https://fapi.binance.com"
        
        # Initialize Binance client with testnet configuration
        try:
            self.client = Client(api_key, api_secret, testnet=testnet)
            logger.info(f"Bot initialized | Testnet: {testnet} | URL: {self.base_url}")
            log_trade_action("BOT_INIT", f"Testnet={testnet}")
        except Exception as e:
            logger.error(f"Failed to initialize bot: {str(e)}")
            raise
        
        self.session = requests.Session()
        self.session.headers.update({
            'X-MBX-APIKEY': api_key
        })
        self.orders = {}
    
    def get_account_info(self):
        """
        Get account information including balance and positions
        
        Returns:
            dict: Account information
        """
        try:
            log_api_request("GET", "/fapi/v1/account", None)
            response = self.client.futures_account()
            log_api_response("/fapi/v1/account", 200, "Account data retrieved")
            logger.info(f"Account balance fetched - Total assets: {response.get('totalWalletBalance', 0)}")
            return response
        except BinanceAPIException as e:
            error_msg = f"API Error: {e.status_code} - {e.message}"
            log_api_error("/fapi/v1/account", error_msg)
            logger.error(error_msg)
            raise
        except Exception as e:
            error_msg = f"Unexpected error fetching account: {str(e)}"
            log_api_error("/fapi/v1/account", error_msg)
            logger.error(error_msg)
            raise
    
    def get_balance(self):
        """
        Get USDT balance in futures account
        
        Returns:
            float: Available USDT balance
        """
        try:
            account = self.get_account_info()
            for asset in account.get('assets', []):
                if asset['asset'] == 'USDT':
                    available = float(asset['availableBalance'])
                    logger.info(f"USDT balance: {available}")
                    return available
            return 0.0
        except Exception as e:
            logger.error(f"Error getting balance: {str(e)}")
            raise
    
    def get_ticker_price(self, symbol):
        """
        Get current price for a symbol
        
        Args:
            symbol (str): Trading pair (e.g., BTCUSDT)
            
        Returns:
            float: Current price
        """
        try:
            log_api_request("GET", f"/fapi/v1/ticker/price", {"symbol": symbol})
            response = self.client.futures_symbol_ticker(symbol=symbol)
            price = float(response['price'])
            log_api_response(f"/fapi/v1/ticker/price", 200, f"Price: {price}")
            logger.info(f"Price for {symbol}: {price}")
            return price
        except BinanceAPIException as e:
            error_msg = f"API Error getting price for {symbol}: {e.message}"
            log_api_error(f"/fapi/v1/ticker/price", error_msg)
            logger.error(error_msg)
            raise
        except Exception as e:
            error_msg = f"Error getting ticker price for {symbol}: {str(e)}"
            log_api_error(f"/fapi/v1/ticker/price", error_msg)
            logger.error(error_msg)
            raise
    
    def place_market_order(self, symbol, side, quantity):
        """
        Place a market order on Binance Futures
        
        Args:
            symbol (str): Trading pair (e.g., BTCUSDT)
            side (str): BUY or SELL
            quantity (float): Order quantity
            
        Returns:
            dict: Order details
        """
        try:
            side = side.upper()
            if side not in ['BUY', 'SELL']:
                raise ValueError(f"Invalid side: {side}. Must be BUY or SELL")
            
            log_api_request("POST", "/fapi/v1/order", 
                          {"symbol": symbol, "side": side, "type": "MARKET", "quantity": quantity})
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            
            log_api_response("/fapi/v1/order", 200, order)
            order_id = order.get('orderId')
            self.orders[order_id] = order
            
            log_trade_action("MARKET_ORDER_PLACED", 
                           f"Symbol: {symbol}, Side: {side}, Quantity: {quantity}, OrderID: {order_id}")
            logger.info(f"Market order placed - ID: {order_id}, Status: {order.get('status')}")
            
            return order
        except BinanceOrderException as e:
            error_msg = f"Order Error: {e.message}"
            log_api_error("/fapi/v1/order", error_msg)
            logger.error(f"Failed to place market order: {error_msg}")
            raise
        except BinanceAPIException as e:
            error_msg = f"API Error: {e.status_code} - {e.message}"
            log_api_error("/fapi/v1/order", error_msg)
            logger.error(f"Failed to place market order: {error_msg}")
            raise
        except Exception as e:
            error_msg = f"Unexpected error placing market order: {str(e)}"
            log_api_error("/fapi/v1/order", error_msg)
            logger.error(error_msg)
            raise
    
    def place_limit_order(self, symbol, side, quantity, price, time_in_force="GTC"):
        """
        Place a limit order on Binance Futures
        
        Args:
            symbol (str): Trading pair (e.g., BTCUSDT)
            side (str): BUY or SELL
            quantity (float): Order quantity
            price (float): Limit price
            time_in_force (str): GTC, IOC, FOK (default: GTC)
            
        Returns:
            dict: Order details
        """
        try:
            side = side.upper()
            if side not in ['BUY', 'SELL']:
                raise ValueError(f"Invalid side: {side}. Must be BUY or SELL")
            if time_in_force not in ['GTC', 'IOC', 'FOK']:
                raise ValueError(f"Invalid time_in_force: {time_in_force}")
            
            log_api_request("POST", "/fapi/v1/order", 
                          {"symbol": symbol, "side": side, "type": "LIMIT", 
                           "quantity": quantity, "price": price, "timeInForce": time_in_force})
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce=time_in_force,
                quantity=quantity,
                price=price
            )
            
            log_api_response("/fapi/v1/order", 200, order)
            order_id = order.get('orderId')
            self.orders[order_id] = order
            
            log_trade_action("LIMIT_ORDER_PLACED", 
                           f"Symbol: {symbol}, Side: {side}, Quantity: {quantity}, Price: {price}, OrderID: {order_id}")
            logger.info(f"Limit order placed - ID: {order_id}, Status: {order.get('status')}")
            
            return order
        except BinanceOrderException as e:
            error_msg = f"Order Error: {e.message}"
            log_api_error("/fapi/v1/order", error_msg)
            logger.error(f"Failed to place limit order: {error_msg}")
            raise
        except BinanceAPIException as e:
            error_msg = f"API Error: {e.status_code} - {e.message}"
            log_api_error("/fapi/v1/order", error_msg)
            logger.error(f"Failed to place limit order: {error_msg}")
            raise
        except Exception as e:
            error_msg = f"Unexpected error placing limit order: {str(e)}"
            log_api_error("/fapi/v1/order", error_msg)
            logger.error(error_msg)
            raise
    
    def place_stop_limit_order(self, symbol, side, quantity, price, stop_price, time_in_force="GTC"):
        """
        Place a stop-limit order on Binance Futures
        
        Args:
            symbol (str): Trading pair (e.g., BTCUSDT)
            side (str): BUY or SELL
            quantity (float): Order quantity
            price (float): Limit price (the price at which order will execute)
            stop_price (float): Stop price (trigger price)
            time_in_force (str): GTC, IOC, FOK (default: GTC)
            
        Returns:
            dict: Order details
        """
        try:
            side = side.upper()
            if side not in ['BUY', 'SELL']:
                raise ValueError(f"Invalid side: {side}. Must be BUY or SELL")
            
            log_api_request("POST", "/fapi/v1/order", 
                          {"symbol": symbol, "side": side, "type": "STOP", 
                           "quantity": quantity, "price": price, "stopPrice": stop_price})
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                timeInForce=time_in_force,
                quantity=quantity,
                price=price,
                stopPrice=stop_price
            )
            
            log_api_response("/fapi/v1/order", 200, order)
            order_id = order.get('orderId')
            self.orders[order_id] = order
            
            log_trade_action("STOP_LIMIT_ORDER_PLACED", 
                           f"Symbol: {symbol}, Side: {side}, Quantity: {quantity}, Price: {price}, StopPrice: {stop_price}, OrderID: {order_id}")
            logger.info(f"Stop-limit order placed - ID: {order_id}, Status: {order.get('status')}")
            
            return order
        except BinanceOrderException as e:
            error_msg = f"Order Error: {e.message}"
            log_api_error("/fapi/v1/order", error_msg)
            logger.error(f"Failed to place stop-limit order: {error_msg}")
            raise
        except BinanceAPIException as e:
            error_msg = f"API Error: {e.status_code} - {e.message}"
            log_api_error("/fapi/v1/order", error_msg)
            logger.error(f"Failed to place stop-limit order: {error_msg}")
            raise
        except Exception as e:
            error_msg = f"Unexpected error placing stop-limit order: {str(e)}"
            log_api_error("/fapi/v1/order", error_msg)
            logger.error(error_msg)
            raise
    
    def place_oco_order(self, symbol, side, quantity, price, stop_price, stop_limit_price, time_in_force="GTC"):
        """
        Place an OCO (One-Cancels-Other) order on Binance Futures
        
        Args:
            symbol (str): Trading pair (e.g., BTCUSDT)
            side (str): BUY or SELL
            quantity (float): Order quantity
            price (float): Limit price for the main order
            stop_price (float): Stop price (trigger price)
            stop_limit_price (float): Limit price for the stop order
            time_in_force (str): GTC, IOC, FOK (default: GTC)
            
        Returns:
            dict: Order details
        """
        try:
            side = side.upper()
            if side not in ['BUY', 'SELL']:
                raise ValueError(f"Invalid side: {side}. Must be BUY or SELL")
            
            log_api_request("POST", "/fapi/v1/order", 
                          {"symbol": symbol, "side": side, "type": "OCO", 
                           "quantity": quantity, "price": price, "stopPrice": stop_price})
            
            # OCO orders in futures
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce=time_in_force,
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                stopLimitPrice=stop_limit_price,
                stopLimitTimeInForce=time_in_force
            )
            
            log_api_response("/fapi/v1/order", 200, order)
            order_id = order.get('orderId')
            self.orders[order_id] = order
            
            log_trade_action("OCO_ORDER_PLACED", 
                           f"Symbol: {symbol}, Side: {side}, Quantity: {quantity}, Price: {price}, StopPrice: {stop_price}, OrderID: {order_id}")
            logger.info(f"OCO order placed - ID: {order_id}, Status: {order.get('status')}")
            
            return order
        except BinanceOrderException as e:
            error_msg = f"Order Error: {e.message}"
            log_api_error("/fapi/v1/order", error_msg)
            logger.error(f"Failed to place OCO order: {error_msg}")
            raise
        except BinanceAPIException as e:
            error_msg = f"API Error: {e.status_code} - {e.message}"
            log_api_error("/fapi/v1/order", error_msg)
            logger.error(f"Failed to place OCO order: {error_msg}")
            raise
        except Exception as e:
            error_msg = f"Unexpected error placing OCO order: {str(e)}"
            log_api_error("/fapi/v1/order", error_msg)
            logger.error(error_msg)
            raise
    
    def cancel_order(self, symbol, order_id):
        """
        Cancel an open order
        
        Args:
            symbol (str): Trading pair
            order_id (int): Order ID to cancel
            
        Returns:
            dict: Cancelled order details
        """
        try:
            log_api_request("DELETE", "/fapi/v1/order", 
                          {"symbol": symbol, "orderId": order_id})
            
            order = self.client.futures_cancel_order(symbol=symbol, orderId=order_id)
            
            log_api_response("/fapi/v1/order", 200, order)
            log_order_status(order_id, "CANCELLED", f"Symbol: {symbol}")
            logger.info(f"Order {order_id} cancelled successfully")
            
            return order
        except BinanceOrderException as e:
            error_msg = f"Order Error: {e.message}"
            log_api_error("/fapi/v1/order", error_msg)
            logger.error(f"Failed to cancel order {order_id}: {error_msg}")
            raise
        except BinanceAPIException as e:
            error_msg = f"API Error: {e.status_code} - {e.message}"
            log_api_error("/fapi/v1/order", error_msg)
            logger.error(f"Failed to cancel order {order_id}: {error_msg}")
            raise
        except Exception as e:
            error_msg = f"Unexpected error cancelling order: {str(e)}"
            log_api_error("/fapi/v1/order", error_msg)
            logger.error(error_msg)
            raise
    
    def get_order_status(self, symbol, order_id):
        """
        Get status of an order
        
        Args:
            symbol (str): Trading pair
            order_id (int): Order ID
            
        Returns:
            dict: Order details
        """
        try:
            log_api_request("GET", "/fapi/v1/order", 
                          {"symbol": symbol, "orderId": order_id})
            
            order = self.client.futures_get_order(symbol=symbol, orderId=order_id)
            
            log_api_response("/fapi/v1/order", 200, order)
            logger.info(f"Order {order_id} status: {order.get('status')}")
            
            return order
        except BinanceAPIException as e:
            error_msg = f"API Error: {e.status_code} - {e.message}"
            log_api_error("/fapi/v1/order", error_msg)
            logger.error(error_msg)
            raise
        except Exception as e:
            error_msg = f"Unexpected error getting order status: {str(e)}"
            log_api_error("/fapi/v1/order", error_msg)
            logger.error(error_msg)
            raise
    
    def get_open_orders(self, symbol=None):
        """
        Get all open orders
        
        Args:
            symbol (str): Optional symbol filter
            
        Returns:
            list: List of open orders
        """
        try:
            log_api_request("GET", "/fapi/v1/openOrders", {"symbol": symbol})
            
            if symbol:
                orders = self.client.futures_get_open_orders(symbol=symbol)
            else:
                orders = self.client.futures_get_open_orders()
            
            log_api_response("/fapi/v1/openOrders", 200, f"Retrieved {len(orders)} orders")
            logger.info(f"Retrieved {len(orders)} open orders")
            
            return orders
        except BinanceAPIException as e:
            error_msg = f"API Error: {e.status_code} - {e.message}"
            log_api_error("/fapi/v1/openOrders", error_msg)
            logger.error(error_msg)
            raise
        except Exception as e:
            error_msg = f"Unexpected error getting open orders: {str(e)}"
            log_api_error("/fapi/v1/openOrders", error_msg)
            logger.error(error_msg)
            raise
    
    def get_position_info(self, symbol=None):
        """
        Get position information
        
        Args:
            symbol (str): Optional symbol filter
            
        Returns:
            list: List of positions
        """
        try:
            log_api_request("GET", "/fapi/v2/positionRisk", {"symbol": symbol})
            
            if symbol:
                positions = self.client.futures_position_information(symbol=symbol)
            else:
                positions = self.client.futures_position_information()
            
            # Filter out zero positions for clarity
            active_positions = [p for p in positions if float(p['positionAmt']) != 0]
            
            log_api_response("/fapi/v2/positionRisk", 200, f"Retrieved {len(active_positions)} positions")
            logger.info(f"Retrieved {len(active_positions)} active positions")
            
            return active_positions
        except BinanceAPIException as e:
            error_msg = f"API Error: {e.status_code} - {e.message}"
            log_api_error("/fapi/v2/positionRisk", error_msg)
            logger.error(error_msg)
            raise
        except Exception as e:
            error_msg = f"Unexpected error getting positions: {str(e)}"
            log_api_error("/fapi/v2/positionRisk", error_msg)
            logger.error(error_msg)
            raise
    
    def format_order_output(self, order):
        """
        Format order details for display
        
        Args:
            order (dict): Order data
            
        Returns:
            dict: Formatted order details
        """
        return {
            'order_id': order.get('orderId'),
            'symbol': order.get('symbol'),
            'side': order.get('side'),
            'type': order.get('type'),
            'status': order.get('status'),
            'quantity': float(order.get('origQty', 0)),
            'price': float(order.get('price', 0)) if order.get('price') else None,
            'stop_price': float(order.get('stopPrice', 0)) if order.get('stopPrice') else None,
            'executed_quantity': float(order.get('executedQty', 0)),
            'time': datetime.fromtimestamp(order.get('time', 0) / 1000).strftime('%Y-%m-%d %H:%M:%S')
        }
