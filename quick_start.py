#!/usr/bin/env python3
"""
Quick Start Script for Polymarket Trading Bot

This script helps new users get started quickly by:
1. Checking if everything is set up correctly
2. Running basic tests
3. Guiding users through their first trade
"""

import os
import sys
from dotenv import load_dotenv

def check_setup():
    """Check if the bot is properly set up"""
    print("🔍 Checking setup...")
    
    issues = []
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        issues.append("❌ .env file not found")
    else:
        print("✅ .env file found")
        
        # Check environment variables
        load_dotenv()
        if not os.getenv('WALLET_PRIVATE_KEY'):
            issues.append("❌ WALLET_PRIVATE_KEY not set in .env")
        else:
            print("✅ WALLET_PRIVATE_KEY configured")
            
        if not os.getenv('WALLET_ADDRESS'):
            issues.append("❌ WALLET_ADDRESS not set in .env")
        else:
            print("✅ WALLET_ADDRESS configured")
    
    # Check if required modules can be imported
    try:
        from src.polymarket.balance import check_wallet_balance
        print("✅ Core modules can be imported")
    except ImportError as e:
        issues.append(f"❌ Import error: {e}")
    
    return issues

def test_connection():
    """Test connection to Polymarket"""
    print("\n🌐 Testing connection...")
    
    try:
        from src.polymarket.balance import check_wallet_balance
        balance = check_wallet_balance()
        
        print(f"✅ Connected to wallet: {balance['wallet'][:10]}...")
        print(f"   MATIC Balance: {balance['matic_balance']:.4f}")
        print(f"   USDC Balance: {balance['usdc_balance']:.2f}")
        
        if balance['usdc_balance'] < 1.0:
            print("⚠️  Warning: Low USDC balance for trading")
        
        return True
        
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return False

def guide_first_trade():
    """Guide user through their first trade"""
    print("\n🎯 Ready for your first trade!")
    print("\nOptions:")
    print("1. Run automated trading bot (interactive)")
    print("2. Analyze a market first (recommended)")
    print("3. Check current positions")
    print("4. Exit")
    
    choice = input("\nEnter your choice (1-4): ").strip()
    
    if choice == "1":
        print("\n🤖 Starting automated trading bot...")
        print("Run: python scripts/automated_trading.py")
        
    elif choice == "2":
        print("\n📊 Starting market analysis...")
        print("Run: python scripts/fetch_custom_market.py \"https://polymarket.com/event/your-url\"")
        
    elif choice == "3":
        print("\n📈 Checking positions...")
        print("Run: python scripts/check_positions.py")
        
    elif choice == "4":
        print("👋 Goodbye!")
        
    else:
        print("❌ Invalid choice")

def main():
    print("🚀 Polymarket Trading Bot - Quick Start")
    print("=" * 50)
    
    # Check setup
    issues = check_setup()
    
    if issues:
        print("\n❌ Setup issues found:")
        for issue in issues:
            print(f"   {issue}")
        
        print("\n🛠️  To fix these issues:")
        print("1. Run: python tools/setup_wallet.py")
        print("2. Follow the setup guide: docs/SETUP_GUIDE.md")
        print("3. Install dependencies: pip install -r requirements.txt")
        return
    
    print("\n✅ Setup looks good!")
    
    # Test connection
    if not test_connection():
        print("\n🛠️  Connection issues. Check:")
        print("1. Your internet connection")
        print("2. Your .env file configuration")
        print("3. Your wallet has funds on Polygon network")
        return
    
    print("\n✅ Connection successful!")
    
    # Guide first trade
    guide_first_trade()
    
    print("\n📚 Useful commands:")
    print("   python scripts/automated_trading.py    # Interactive trading")
    print("   python scripts/check_positions.py      # Check positions")
    print("   python examples/basic_trading_example.py  # Basic example")
    print("   python examples/market_analysis_example.py  # Market analysis")
    
    print("\n🔗 Documentation:")
    print("   README.md                    # Main documentation")
    print("   docs/SETUP_GUIDE.md         # Detailed setup guide")
    
    print("\n⚠️  Remember:")
    print("   - Start with small amounts")
    print("   - Only trade what you can afford to lose")
    print("   - Monitor your positions regularly")

if __name__ == "__main__":
    main() 