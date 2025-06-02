#!/usr/bin/env python3
"""
Simple script to get market data for your specific Polymarket URL
"""

import sys
import os
import json
import requests
from datetime import datetime

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    from src.polymarket.api_client import PolymarketAPIClient
    from src.polymarket.order_book.show_market_status import get_market_data_json
except ImportError as e:
    print(f"Import error: {e}")
    sys.exit(1)

def get_market_info(url):
    """Get comprehensive market info for the given URL"""
    
    print(f"🎯 Analyzing Market: {url}")
    print("=" * 60)
    
    # Extract slug from URL
    client = PolymarketAPIClient()
    slug = client.extract_slug_from_url(url)
    
    if not slug:
        print("❌ Could not extract event slug from URL")
        return
    
    print(f"📍 Event Slug: {slug}")
    
    # Get market details
    try:
        markets, title = client.get_market_details_from_gamma(slug)
        
        if not markets:
            print("❌ No market data found")
            return
            
        print(f"🎪 Event Title: {title}")
        print(f"📊 Found {len(markets)} market options")
        print()
        
        # Display market options
        print("📋 MARKET OPTIONS:")
        print("-" * 40)
        for i, market in enumerate(markets, 1):
            print(f"{i:2d}. {market.get('outcome', 'Unknown')}")
            print(f"    Question: {market.get('question', 'Unknown')}")
            print(f"    Token ID: {market.get('token_id', 'N/A')}")
            print()
        
        # Try to get order book data
        print("💰 GETTING ORDER BOOK DATA...")
        print("-" * 40)
        
        try:
            order_frames = client.get_order_frames(event_slug=slug)
            
            if order_frames:
                print("✅ Order book data available!")
                
                # Display order book summary
                for question, frame in order_frames.items():
                    print(f"\n📈 {question}")
                    
                    for outcome, data in frame.items():
                        if isinstance(data, dict) and 'buy_orders' in data:
                            buy_orders = data.get('buy_orders', [])
                            sell_orders = data.get('sell_orders', [])
                            
                            best_bid = max([order['price'] for order in buy_orders]) if buy_orders else 0
                            best_ask = min([order['price'] for order in sell_orders]) if sell_orders else 0
                            
                            probability = (best_bid + best_ask) / 2 if best_bid and best_ask else best_bid
                            spread = best_ask - best_bid if best_bid and best_ask else 0
                            
                            print(f"  {outcome}:")
                            print(f"    🎯 Probability: ~{probability:.1f}%")
                            print(f"    💵 Best Bid: ${best_bid:.2f}")
                            print(f"    💰 Best Ask: ${best_ask:.2f}")
                            print(f"    📊 Spread: ${spread:.2f}")
                            print(f"    📦 Buy Orders: {len(buy_orders)}")
                            print(f"    📤 Sell Orders: {len(sell_orders)}")
            else:
                print("⚠️  No order book data available for this market")
                
        except Exception as e:
            print(f"⚠️  Could not fetch order book data: {e}")
            
        # Save to JSON file
        output_data = {
            "timestamp": datetime.now().isoformat(),
            "url": url,
            "event_slug": slug,
            "event_title": title,
            "markets": markets,
            "order_frames": order_frames if 'order_frames' in locals() else None
        }
        
        filename = f"market_data_{slug}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        with open(filename, 'w') as f:
            json.dump(output_data, f, indent=2, default=str)
            
        print(f"\n💾 Data saved to: {filename}")
        
    except Exception as e:
        print(f"❌ Error getting market data: {e}")

if __name__ == "__main__":
    # Your specific market URL
    market_url = "https://polymarket.com/event/elon-musk-of-tweets-may-30-june-6?tid=1748852311796"
    
    get_market_info(market_url) 