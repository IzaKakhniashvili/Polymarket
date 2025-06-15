#!/usr/bin/env python3
"""
Automated trading script for Polymarket that combines market analysis and trade execution.
"""

import os
import json
import logging
import sys
from dotenv import load_dotenv

# Add the parent directory to the path so we can import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.polymarket.api_client import PolymarketAPIClient
from src.polymarket.bidding import PolymarketClient, MarketBuyOrder, MarketSellOrder
from src.polymarket.balance import check_wallet_balance

class AutomatedTrader:
    def __init__(self, log_level=logging.INFO):
        """
        Initialize the automated trader.
        
        Args:
            log_level: Logging level for the trader
        """
        # Set up logging
        self.logger = logging.getLogger('AutomatedTrader')
        self.logger.setLevel(log_level)
        
        # Load environment variables
        load_dotenv()
        
        # Check wallet configuration
        if not os.getenv("WALLET_PRIVATE_KEY"):
            raise ValueError("WALLET_PRIVATE_KEY not found in environment variables")
        if not os.getenv("WALLET_ADDRESS"):
            raise ValueError("WALLET_ADDRESS not found in environment variables")
        
        # Initialize clients
        self.api_client = PolymarketAPIClient()
        self.trading_client = PolymarketClient()
        
        # Check wallet balance
        self.wallet_address = self.trading_client.get_wallet_address()
        self.logger.info(f"Connected with wallet: {self.wallet_address}")
        
        balance_info = check_wallet_balance(self.wallet_address)
        self.logger.info(f"Wallet Balance:")
        self.logger.info(f"MATIC: {balance_info['matic_balance']:.4f}")
        self.logger.info(f"USDC: {balance_info['usdc_balance']:.2f}")
    
    def analyze_market(self, url):
        """
        Analyze a specific market and return detailed information.
        
        Args:
            url (str): The Polymarket event URL
            
        Returns:
            dict: Market analysis data
        """
        self.logger.info(f"Analyzing market: {url}")
        from fetch_custom_market import fetch_market_data
        return fetch_market_data(url)
    
    def execute_buy_order(self, token_id, amount):
        """
        Execute a market buy order.
        
        Args:
            token_id (str): The token ID to buy
            amount (float): The amount to buy
            
        Returns:
            dict: Order execution response
        """
        self.logger.info(f"Executing buy order for token {token_id} with amount {amount}")
        market_buy = MarketBuyOrder(self.trading_client)
        return market_buy.execute_order(token_id, amount)
    
    def execute_sell_order(self, token_id, amount):
        """
        Execute a market sell order.
        
        Args:
            token_id (str): The token ID to sell
            amount (float): The amount to sell
            
        Returns:
            dict: Order execution response
        """
        self.logger.info(f"Executing sell order for token {token_id} with amount {amount}")
        market_sell = MarketSellOrder(self.trading_client)
        return market_sell.execute_order(token_id, amount)

def main():
    # Set up logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    try:
        # Initialize trader
        trader = AutomatedTrader()
        
        # Get market URL from user
        url = input("Enter Polymarket event URL: ")
        
        # Analyze market
        market_data = trader.analyze_market(url)
        
        if not market_data:
            print("Failed to analyze market")
            return
        
        # Display market information
        print("\nMarket Analysis:")
        print("=" * 80)
        print(f"Event: {market_data['event_title']}")
        print(f"Total Markets: {len(market_data['markets'])}")
        
        # Show available options
        print("\nAvailable Options:")
        for i, (question, data) in enumerate(market_data['markets'].items(), 1):
            print(f"\n{i}. {question}")
            if 'midpoint_probability' in data:
                print(f"   Current Probability: {data['midpoint_probability']:.2f}%")
            if 'best_bid' in data:
                print(f"   Best Bid: {data['best_bid']:.2f}% (Size: {data['best_bid_size']:.2f})")
            if 'best_ask' in data:
                print(f"   Best Ask: {data['best_ask']:.2f}% (Size: {data['best_ask_size']:.2f})")
        
        # Get user's choice
        choice = int(input("\nEnter the number of the option you want to trade (0 to exit): "))
        if choice == 0:
            return
        
        # Get the selected market data
        selected_question = list(market_data['markets'].keys())[choice - 1]
        selected_data = market_data['markets'][selected_question]
        
        # Get trade details
        action = input("Enter action (buy/sell): ").lower()
        amount = float(input("Enter amount to trade: "))
        
        # Get the correct token ID for trading
        token_id = None
        if 'yes_token_id' in selected_data and selected_data['yes_token_id']:
            token_id = selected_data['yes_token_id']
        elif 'token_id' in selected_data and selected_data['token_id']:
            token_id = selected_data['token_id']
        else:
            print("Error: No valid token ID found for this market")
            return
        
        print(f"Using token ID: {token_id}")
        
        # Execute trade
        if action == 'buy':
            response = trader.execute_buy_order(token_id, amount)
        elif action == 'sell':
            response = trader.execute_sell_order(token_id, amount)
        else:
            print("Invalid action")
            return
        
        # Display result
        print("\nTrade Execution Result:")
        print(json.dumps(response, indent=2))
        
    except ValueError as e:
        print(f"Error: {str(e)}")
        print("\nPlease make sure your .env file contains:")
        print("WALLET_PRIVATE_KEY=your_private_key_here")
        print("WALLET_ADDRESS=your_wallet_address_here")
    except Exception as e:
        print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    main() 