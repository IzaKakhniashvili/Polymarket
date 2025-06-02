#!/usr/bin/env python3
"""
Display order book data with probabilities and bid/ask prices
"""

import sys
import os
import json
from datetime import datetime

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    from src.polymarket.api_client import PolymarketAPIClient
except ImportError as e:
    print(f"Import error: {e}")
    sys.exit(1)

def display_order_book_data(url):
    """Display order book data with probabilities and bid/ask prices"""
    
    print(f"🎯 POLYMARKET ORDER BOOK ANALYSIS")
    print(f"📊 Market: {url}")
    print("=" * 80)
    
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
        print(f"📊 Total Markets: {len(markets)}")
        print()
        
        # Get order book data
        order_frames = client.get_order_frames(event_slug=slug)
        
        if not order_frames:
            print("❌ No order book data available")
            return
        
        print("💰 ORDER BOOK DATA & PROBABILITIES")
        print("=" * 80)
        
        # Process and display each market
        market_summary = []
        
        for question, frame in order_frames.items():
            print(f"\n📈 {question}")
            print("-" * 60)
            
            # Extract tweet range from question
            if "tweet" in question:
                # Try to extract range
                import re
                range_match = re.search(r'(\d+(?:–\d+)?)', question)
                tweet_range = range_match.group(1) if range_match else "Unknown"
                if "less than" in question:
                    tweet_range = f"< {tweet_range}"
                elif "or more" in question:
                    tweet_range = f"{tweet_range}+"
            else:
                tweet_range = "Unknown"
            
            # Process YES and NO outcomes
            yes_data = None
            no_data = None
            
            for outcome, data in frame.items():
                if isinstance(data, dict) and 'buy_orders' in data:
                    buy_orders = data.get('buy_orders', [])
                    sell_orders = data.get('sell_orders', [])
                    
                    if buy_orders or sell_orders:
                        best_bid = max([order['price'] for order in buy_orders]) if buy_orders else 0
                        best_ask = min([order['price'] for order in sell_orders]) if sell_orders else 0
                        
                        # Calculate liquidity
                        bid_liquidity = sum([order['size'] * order['price'] for order in buy_orders]) if buy_orders else 0
                        ask_liquidity = sum([order['size'] * order['price'] for order in sell_orders]) if sell_orders else 0
                        total_liquidity = bid_liquidity + ask_liquidity
                        
                        # Store data based on outcome
                        if outcome.lower() == 'yes':
                            yes_data = {
                                'best_bid': best_bid,
                                'best_ask': best_ask,
                                'bid_liquidity': bid_liquidity,
                                'ask_liquidity': ask_liquidity,
                                'total_liquidity': total_liquidity,
                                'buy_orders': len(buy_orders),
                                'sell_orders': len(sell_orders)
                            }
                        elif outcome.lower() == 'no':
                            no_data = {
                                'best_bid': best_bid,
                                'best_ask': best_ask,
                                'bid_liquidity': bid_liquidity,
                                'ask_liquidity': ask_liquidity,
                                'total_liquidity': total_liquidity,
                                'buy_orders': len(buy_orders),
                                'sell_orders': len(sell_orders)
                            }
            
            # Calculate probability and display data
            if yes_data:
                # Probability is based on YES market prices
                if yes_data['best_bid'] and yes_data['best_ask']:
                    probability = (yes_data['best_bid'] + yes_data['best_ask']) / 2
                    spread = yes_data['best_ask'] - yes_data['best_bid']
                elif yes_data['best_bid']:
                    probability = yes_data['best_bid']
                    spread = 0
                elif yes_data['best_ask']:
                    probability = yes_data['best_ask']
                    spread = 0
                else:
                    probability = 0
                    spread = 0
                
                print(f"  🎯 Probability: {probability:.1f}%")
                print(f"  💵 Best Bid: ${yes_data['best_bid']:.2f}")
                print(f"  💰 Best Ask: ${yes_data['best_ask']:.2f}")
                print(f"  📊 Spread: ${spread:.2f}")
                print(f"  💎 Total Liquidity: ${yes_data['total_liquidity']:,.0f}")
                print(f"  📦 Orders: {yes_data['buy_orders']} buy, {yes_data['sell_orders']} sell")
                
                market_summary.append({
                    'range': tweet_range,
                    'probability': probability,
                    'bid': yes_data['best_bid'],
                    'ask': yes_data['best_ask'],
                    'spread': spread,
                    'liquidity': yes_data['total_liquidity']
                })
        
        # Display summary table
        print("\n" + "=" * 80)
        print("📊 MARKET SUMMARY TABLE")
        print("=" * 80)
        print(f"{'Range':<15} {'Prob %':<8} {'Bid':<8} {'Ask':<8} {'Spread':<8} {'Liquidity':<12}")
        print("-" * 80)
        
        # Sort by probability (descending)
        market_summary.sort(key=lambda x: x['probability'], reverse=True)
        
        for market in market_summary:
            print(f"{market['range']:<15} {market['probability']:<8.1f} ${market['bid']:<7.2f} ${market['ask']:<7.2f} ${market['spread']:<7.2f} ${market['liquidity']:<11,.0f}")
        
        # Find most likely outcome
        if market_summary:
            most_likely = market_summary[0]
            print(f"\n🎯 MOST LIKELY OUTCOME: {most_likely['range']} tweets ({most_likely['probability']:.1f}%)")
            
            # Calculate expected value
            total_prob = sum([m['probability'] for m in market_summary])
            if total_prob > 0:
                # Normalize probabilities
                for m in market_summary:
                    m['norm_prob'] = m['probability'] / total_prob
                
                # Calculate expected value (using range midpoints)
                expected_value = 0
                for m in market_summary:
                    range_str = m['range']
                    if '–' in range_str:
                        parts = range_str.split('–')
                        midpoint = (float(parts[0]) + float(parts[1])) / 2
                    elif '<' in range_str:
                        midpoint = float(range_str.replace('< ', '')) / 2
                    elif '+' in range_str:
                        midpoint = float(range_str.replace('+', '')) + 50  # Assume +50 for "or more"
                    else:
                        try:
                            midpoint = float(range_str)
                        except:
                            midpoint = 0
                    
                    expected_value += midpoint * m['norm_prob']
                
                print(f"📈 EXPECTED TWEET COUNT: {expected_value:.1f}")
        
        print(f"\n⏰ Analysis completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    # Your specific market URL
    market_url = "https://polymarket.com/event/elon-musk-of-tweets-may-30-june-6?tid=1748852311796"
    
    display_order_book_data(market_url) 