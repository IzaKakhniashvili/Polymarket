#!/usr/bin/env python3
"""
Custom script to fetch market data from a specific Polymarket URL
"""

import sys
import json
import os

# Add the parent directory to the path so we can import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.polymarket.api_client import PolymarketAPIClient

def fetch_market_data(url):
    """
    Fetch comprehensive market data from a Polymarket URL
    
    Args:
        url (str): The Polymarket event URL
        
    Returns:
        dict: Market data including order books, probabilities, and options
    """
    print(f"🎯 Fetching market data from: {url}")
    print("=" * 80)
    
    # Extract event slug from URL
    slug = PolymarketAPIClient.extract_slug_from_url(url)
    if not slug:
        print("❌ Could not extract event slug from URL")
        return None
    
    print(f"✅ Event slug extracted: {slug}")
    
    # Get market details first
    market_details, event_title = PolymarketAPIClient.get_market_details_from_gamma(slug)
    
    if not market_details:
        print("❌ Could not fetch market details")
        return None
        
    print(f"📊 Event: {event_title}")
    print(f"📈 Found {len(market_details)} market outcomes")
    print()
    
    # Get order frames (comprehensive market data)
    print("📦 Fetching order book data...")
    order_frames = PolymarketAPIClient.get_order_frames(event_slug=slug)
    
    if not order_frames:
        print("❌ Could not fetch order book data")
        return None
    
    print(f"✅ Successfully fetched data for {len(order_frames)} markets")
    print("=" * 80)
    
    # Display market information
    results = {
        "event_title": event_title,
        "event_slug": slug,
        "url": url,
        "markets": {}
    }
    
    for i, (question, data) in enumerate(order_frames.items(), 1):
        print(f"\n{i}. {question}")
        print("-" * 60)
        
        # Order book analysis
        buy_orders = data.get('buy_orders', [])
        sell_orders = data.get('sell_orders', [])
        
        print(f"📊 Buy Orders: {len(buy_orders)}")
        print(f"📊 Sell Orders: {len(sell_orders)}")
        
        if buy_orders:
            best_bid = max(buy_orders, key=lambda x: x['price'])
            print(f"💰 Best Bid: {best_bid['price']:.2f}% (Size: {best_bid['size']:.2f})")
        
        if sell_orders:
            best_ask = min(sell_orders, key=lambda x: x['price'])
            print(f"💰 Best Ask: {best_ask['price']:.2f}% (Size: {best_ask['size']:.2f})")
            
        # Calculate midpoint probability
        if buy_orders and sell_orders:
            midpoint = (best_bid['price'] + best_ask['price']) / 2
            spread = best_ask['price'] - best_bid['price']
            print(f"🎯 Midpoint Probability: {midpoint:.2f}%")
            print(f"📏 Spread: {spread:.2f}%")
        
        # Store in results
        market_data = {
            "question": question,
            "buy_orders_count": len(buy_orders),
            "sell_orders_count": len(sell_orders),
            "market_id": data.get('market_id'),
            "token_id": data.get('token_id'),
            "yes_token_id": data.get('yes_token_id'),
            "no_token_id": data.get('no_token_id'),
            "order_book": {
                "buy_orders": buy_orders[:5],  # Top 5 for display
                "sell_orders": sell_orders[:5]  # Top 5 for display
            }
        }
        
        if buy_orders:
            market_data["best_bid"] = best_bid['price']
            market_data["best_bid_size"] = best_bid['size']
            
        if sell_orders:
            market_data["best_ask"] = best_ask['price']
            market_data["best_ask_size"] = best_ask['size']
            
        if buy_orders and sell_orders:
            market_data["midpoint_probability"] = midpoint
            market_data["spread"] = spread
            
        results["markets"][question] = market_data
    
    return results

def main():
    # Default URL - can be overridden with command line argument
    default_url = "https://polymarket.com/event/elon-musk-of-tweets-june-6-13?tid=1749399484377"
    
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = default_url
    
    # Fetch market data
    results = fetch_market_data(url)
    
    if results:
        print("\n" + "=" * 80)
        print("📋 SUMMARY")
        print("=" * 80)
        print(f"Event: {results['event_title']}")
        print(f"Total Markets: {len(results['markets'])}")
        
        # Show most likely outcomes
        market_probs = []
        for question, data in results['markets'].items():
            if 'midpoint_probability' in data:
                market_probs.append((question, data['midpoint_probability']))
        
        if market_probs:
            market_probs.sort(key=lambda x: x[1], reverse=True)
            print(f"\n🏆 TOP 3 MOST LIKELY OUTCOMES:")
            for i, (question, prob) in enumerate(market_probs[:3], 1):
                print(f"{i}. {question}: {prob:.2f}%")
        
        # Save results to JSON file
        with open('market_data_results.json', 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\n💾 Results saved to: market_data_results.json")
        
    else:
        print("❌ Failed to fetch market data")
        sys.exit(1)

if __name__ == "__main__":
    main() 