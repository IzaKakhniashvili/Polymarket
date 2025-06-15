#!/usr/bin/env python3
"""
Script to check current positions and bids on Polymarket.
"""

import os
import json
import logging
import sys
from dotenv import load_dotenv

# Add the parent directory to the path so we can import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.polymarket.my_positions import PolymarketPositionTracker
from src.polymarket.my_orders import get_all_orders

def main():
    # Set up logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Load environment variables
    load_dotenv()
    
    try:
        # Initialize position tracker
        tracker = PolymarketPositionTracker()
        
        # Get all open orders
        print("\nFetching open orders...")
        orders = get_all_orders()
        
        if orders:
            print("\nOpen Orders:")
            print("=" * 80)
            for order in orders:
                print(f"\nMarket: {order.get('market', 'Unknown')}")
                print(f"Type: {order.get('type', 'Unknown')}")
                print(f"Amount: {order.get('amount', 0)}")
                print(f"Price: {order.get('price', 0)}%")
                print("-" * 40)
        else:
            print("No open orders found.")
        
        # Get all positions
        print("\nFetching positions...")
        positions = tracker.get_all_positions()
        
        if positions:
            print("\nCurrent Positions:")
            print("=" * 80)
            for position in positions:
                print(f"\nMarket: {position.get('market', 'Unknown')}")
                print(f"Position Size: {position.get('size', 0)}")
                print(f"Average Price: {position.get('avg_price', 0)}%")
                print(f"Current Value: {position.get('current_value', 0)} USDC")
                print("-" * 40)
        else:
            print("No positions found.")
            
    except Exception as e:
        print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    main() 