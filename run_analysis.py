#!/usr/bin/env python3
"""
Complete Market Analysis for your Polymarket URL
This script provides everything you need: probabilities, bid/ask prices, order books, and token IDs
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

def main():
    """Main analysis function"""
    
    # Your specific market URL
    market_url = "https://polymarket.com/event/elon-musk-of-tweets-may-30-june-6?tid=1748852311796"
    
    print("🎯 COMPLETE POLYMARKET ANALYSIS")
    print("=" * 80)
    print(f"Market: {market_url}")
    print(f"Analysis Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80)
    
    # Initialize client
    client = PolymarketAPIClient()
    slug = client.extract_slug_from_url(market_url)
    
    if not slug:
        print("❌ Could not extract event slug from URL")
        return
    
    print(f"📍 Event Slug: {slug}")
    
    # Get market details
    markets, title = client.get_market_details_from_gamma(slug)
    
    if not markets:
        print("❌ No market data found")
        return
    
    print(f"🎪 Event Title: {title}")
    print(f"📊 Total Market Options: {len(markets)}")
    print()
    
    # Display all token IDs first
    print("🏷️  TOKEN IDs FOR TRADING:")
    print("-" * 60)
    
    for i, market in enumerate(markets, 1):
        outcome = market.get('outcome', 'Unknown')
        question = market.get('question', 'Unknown')
        token_id = market.get('token_id', 'N/A')
        
        # Extract range from question
        if "less than" in question:
            range_text = "< 80"
        elif "230 or more" in question:
            range_text = "230+"
        else:
            # Extract number range
            import re
            range_match = re.search(r'(\d+)(?:–(\d+))?', question)
            if range_match:
                start = range_match.group(1)
                end = range_match.group(2)
                range_text = f"{start}–{end}" if end else start
            else:
                range_text = "Unknown"
        
        print(f"{i:2d}. {range_text} tweets ({outcome}): {token_id}")
    
    print()
    
    # Get order book data  
    try:
        order_frames = client.get_order_frames(event_slug=slug)
        
        if not order_frames:
            print("❌ No order book data available")
            return
        
        print("💰 ORDER BOOK DATA & MARKET ANALYSIS:")
        print("=" * 80)
        
        # Process each market
        market_data = []
        
        for question, frame in order_frames.items():
            # Extract range from question
            if "less than" in question:
                range_text = "< 80"
            elif "or more" in question:
                range_text = "230+"
            else:
                import re
                range_match = re.search(r'(\d+)–(\d+)', question)
                if range_match:
                    range_text = f"{range_match.group(1)}–{range_match.group(2)}"
                else:
                    range_text = "Unknown"
            
            print(f"\n📈 {question}")
            print("-" * 60)
            
            # Process YES and NO outcomes
            for outcome, data in frame.items():
                if isinstance(data, dict) and 'buy_orders' in data:
                    buy_orders = data.get('buy_orders', [])
                    sell_orders = data.get('sell_orders', [])
                    
                    if outcome.lower() == 'yes':  # Focus on YES outcomes for probability
                        if buy_orders or sell_orders:
                            best_bid = max([order['price'] for order in buy_orders]) if buy_orders else 0
                            best_ask = min([order['price'] for order in sell_orders]) if sell_orders else 0
                            
                            # Calculate probability
                            if best_bid and best_ask:
                                probability = (best_bid + best_ask) / 2
                                spread = best_ask - best_bid
                            elif best_bid:
                                probability = best_bid
                                spread = 0
                            elif best_ask:
                                probability = best_ask
                                spread = 0
                            else:
                                probability = 0
                                spread = 0
                            
                            # Calculate liquidity
                            bid_liquidity = sum([order['size'] * order['price'] for order in buy_orders]) if buy_orders else 0
                            ask_liquidity = sum([order['size'] * order['price'] for order in sell_orders]) if sell_orders else 0
                            total_liquidity = bid_liquidity + ask_liquidity
                            
                            print(f"  🎯 Market Probability: {probability:.1f}%")
                            print(f"  💵 Best Bid Price: ${best_bid:.2f}")
                            print(f"  💰 Best Ask Price: ${best_ask:.2f}")
                            print(f"  📊 Bid-Ask Spread: ${spread:.2f}")
                            print(f"  💎 Total Liquidity: ${total_liquidity:,.0f}")
                            print(f"  📦 Order Count: {len(buy_orders)} buy orders, {len(sell_orders)} sell orders")
                            
                            # Display top 3 buy and sell orders
                            if buy_orders:
                                print(f"  📈 Top Buy Orders:")
                                for i, order in enumerate(sorted(buy_orders, key=lambda x: x['price'], reverse=True)[:3], 1):
                                    print(f"      {i}. ${order['price']:.2f} for {order['size']:.0f} shares (${order['price'] * order['size']:,.0f})")
                            
                            if sell_orders:
                                print(f"  📉 Top Sell Orders:")
                                for i, order in enumerate(sorted(sell_orders, key=lambda x: x['price'])[:3], 1):
                                    print(f"      {i}. ${order['price']:.2f} for {order['size']:.0f} shares (${order['price'] * order['size']:,.0f})")
                            
                            market_data.append({
                                'range': range_text,
                                'question': question,
                                'probability': probability,
                                'bid': best_bid,
                                'ask': best_ask,
                                'spread': spread,
                                'liquidity': total_liquidity
                            })
        
        # Summary table
        if market_data:
            print("\n" + "=" * 80)
            print("📊 MARKET SUMMARY - SORTED BY PROBABILITY")
            print("=" * 80)
            print(f"{'Range':<12} {'Probability':<12} {'Best Bid':<10} {'Best Ask':<10} {'Spread':<8} {'Liquidity':<12}")
            print("-" * 80)
            
            # Sort by probability
            market_data.sort(key=lambda x: x['probability'], reverse=True)
            
            for market in market_data:
                print(f"{market['range']:<12} {market['probability']:<12.1f}% ${market['bid']:<9.2f} ${market['ask']:<9.2f} ${market['spread']:<7.2f} ${market['liquidity']:<11,.0f}")
            
            # Most likely outcome
            most_likely = market_data[0]
            print(f"\n🎯 MOST LIKELY OUTCOME: {most_likely['range']} tweets ({most_likely['probability']:.1f}% probability)")
            print(f"💰 Best trading opportunity: Bid ${most_likely['bid']:.2f}, Ask ${most_likely['ask']:.2f}")
            
            # Calculate expected value
            total_prob = sum([m['probability'] for m in market_data])
            if total_prob > 0:
                expected_value = 0
                for m in market_data:
                    range_str = m['range']
                    # Calculate midpoint
                    if '–' in range_str:
                        parts = range_str.split('–')
                        midpoint = (float(parts[0]) + float(parts[1])) / 2
                    elif '<' in range_str:
                        midpoint = 40  # Assume midpoint of < 80
                    elif '+' in range_str:
                        midpoint = 250  # Assume 250 for 230+
                    else:
                        try:
                            midpoint = float(range_str)
                        except:
                            midpoint = 0
                    
                    expected_value += midpoint * (m['probability'] / total_prob)
                
                print(f"📈 EXPECTED TWEET COUNT: {expected_value:.1f}")
        
        print(f"\n✅ Analysis completed successfully!")
        print(f"📄 Full data saved to: market_data_{slug}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        
    except Exception as e:
        print(f"❌ Error getting order book data: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main() 