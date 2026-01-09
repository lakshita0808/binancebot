#!/usr/bin/env python3
"""
Main entry point for Binance Trading Bot
Handles startup and initialization
"""
import os
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

def check_env_file():
    """Check if .env file exists with configured credentials"""
    env_path = Path(".env")
    
    if not env_path.exists():
        print("\n" + "="*70)
        print("ERROR: .env file not found!")
        print("="*70)
        print("\nPlease set up your environment:")
        print("1. Copy .env.example to .env")
        print("2. Edit .env with your Binance Testnet API credentials")
        print("3. Run this script again")
        print("\nTo get credentials: https://testnet.binancefuture.com")
        print("="*70 + "\n")
        return False
    
    # Check if credentials are set
    with open(env_path, 'r') as f:
        content = f.read()
        if "your_" in content.lower() or "your_api_key" in content.lower():
            print("\n" + "="*70)
            print("ERROR: API credentials in .env appear to be placeholder values!")
            print("="*70)
            print("\nPlease update .env with your actual credentials:")
            print("1. Open .env file")
            print("2. Replace 'your_api_key_here' with your actual API key")
            print("3. Replace 'your_api_secret_here' with your actual API secret")
            print("4. Save and run again")
            print("\nTo get credentials: https://testnet.binancefuture.com")
            print("="*70 + "\n")
            return False
    
    return True


def main():
    """Main entry point"""
    # Check environment setup
    if not check_env_file():
        sys.exit(1)
    
    # Import after checking env
    from cli import TradingBotCLI
    
    # Run CLI
    cli = TradingBotCLI()
    cli.run()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n✓ Bot interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\n✗ Fatal error: {str(e)}")
        sys.exit(1)
