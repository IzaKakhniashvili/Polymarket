#!/usr/bin/env python3
"""
Extract Live Probabilities from Saved Market Data
This script reads the JSON file with order book data and calculates live probabilities
"""

import json
import glob
import os
from datetime import datetime

def calculate_probability_from_order_book(buy_orders, sell_orders):
    """Calculate probability from buy and sell orders"""
    if not buy_orders and not sell_orders:
        return None, None, None, None
    
    # Get best bid (highest buy price) and best ask (lowest sell price)
    best_bid = max([order['price'] for order in buy_orders]) if buy_orders else 0
    best_ask = min([order['price'] for order in sell_orders]) if sell_orders else 0
    
    # Calculate mid-price probability
    if best_bid > 0 and best_ask > 0:
        probability = (best_bid + best_ask) / 2
        spread = best_ask - best_bid
    elif best_bid > 0:
        probability = best_bid
        spread = 0
    elif best_ask > 0:
        probability = best_ask
        spread = 0
    else:
        probability = 0
        spread = 0
    
    # Calculate liquidity
    bid_liquidity = sum([order['total'] for order in buy_orders[:5]]) if buy_orders else 0
    ask_liquidity = sum([order['total'] for order in sell_orders[:5]]) if sell_orders else 0
    
    return probability, best_bid, best_ask, spread, bid_liquidity, ask_liquidity

def extract_tweet_range(question):
    """Extract tweet range from question text"""
    import re
    
    if "less than" in question.lower():
        return "< 80"
    elif "or more" in question.lower():
        return "230+"
    else:
        # Look for range pattern like "80–94"
        range_match = re.search(r'(\d+)–(\d+)', question)
        if range_match:
            return f"{range_match.group(1)}–{range_match.group(2)}"
    
    return "Unknown"

def main():
    """Main function to extract probabilities"""
    
    print("🎯 LIVE MARKET PROBABILITIES FROM ORDER BOOK DATA")
    print("=" * 80)
    
    # Find the most recent JSON file
    json_files = glob.glob("market_data_elon-musk-of-tweets-may-30-june-6_*.json")
    if not json_files:
        print("❌ No market data JSON files found!")
        print("Run 'python get_market_data.py' first to get market data.")
        return
    
    # Get the most recent file
    latest_file = max(json_files, key=os.path.getctime)
    print(f"📁 Reading data from: {latest_file}")
    
    try:
        with open(latest_file, 'r') as f:
            data = json.load(f)
    except Exception as e:
        print(f"❌ Error reading JSON file: {e}")
        return
    
    print(f"📊 Event: {data.get('event_title', 'Unknown')}")
    print(f"⏰ Data Time: {data.get('timestamp', 'Unknown')}")
    print()
    
    # Check order_frames instead of questions
    order_frames = data.get('order_frames', {})
    if not order_frames:
        print("❌ No order frame data found in JSON file!")
        print("Available keys:", list(data.keys()))
        return
    
    print(f"Found {len(order_frames)} markets with order book data")
    print()
    
    # Collect probabilities for each market
    market_probabilities = []
    
    for question, market_data in order_frames.items():
        print(f"📈 MARKET: {question}")
        tweet_range = extract_tweet_range(question)
        print(f"   Range: {tweet_range}")
        print(f"   " + "-" * 60)
        
        # The data structure has direct buy_orders and sell_orders
        if isinstance(market_data, dict) and 'buy_orders' in market_data:
            buy_orders = market_data.get('buy_orders', [])
            sell_orders = market_data.get('sell_orders', [])
            market_id = market_data.get('market_id', 'Unknown')
            is_synthetic = market_data.get('is_synthetic', False)
            
            prob, bid, ask, spread, bid_liq, ask_liq = calculate_probability_from_order_book(
                buy_orders, sell_orders
            )
            
            if prob is not None and prob > 0:
                print(f"   🎯 PROBABILITY: {prob:.1f}%")
                print(f"   💵 Best Bid: ${bid:.2f}")
                print(f"   💰 Best Ask: ${ask:.2f}")
                print(f"   📊 Spread: ${spread:.2f}")
                print(f"   💎 Liquidity: ${bid_liq + ask_liq:,.0f}")
                print(f"   📦 Orders: {len(buy_orders)} buy, {len(sell_orders)} sell")
                print(f"   🏭 Market ID: {market_id}")
                if is_synthetic:
                    print(f"   ⚙️  Synthetic market")
                
                # Show top 3 orders
                if buy_orders:
                    print(f"   📈 Top Buy Orders:")
                    for i, order in enumerate(buy_orders[:3], 1):
                        print(f"      {i}. ${order['price']:.1f} × {order['size']:.0f} = ${order['total']:.0f}")
                
                if sell_orders:
                    print(f"   📉 Top Sell Orders:")
                    for i, order in enumerate(sell_orders[:3], 1):
                        print(f"      {i}. ${order['price']:.1f} × {order['size']:.0f} = ${order['total']:.0f}")
                
                market_probabilities.append({
                    'range': tweet_range,
                    'question': question,
                    'probability': prob,
                    'bid': bid,
                    'ask': ask,
                    'spread': spread,
                    'liquidity': bid_liq + ask_liq,
                    'market_id': market_id
                })
            else:
                print(f"   ⚠️  No active trading (probability = 0)")
                print(f"   📦 Orders: {len(buy_orders)} buy, {len(sell_orders)} sell")
        else:
            print(f"   ❌ Invalid market data structure")
        
        print()
    
    # Display summary table
    if market_probabilities:
        print("=" * 80)
        print("🏆 LIVE PROBABILITY SUMMARY")
        print("=" * 80)
        print(f"{'Tweet Range':<15} {'Probability':<12} {'Best Bid':<10} {'Best Ask':<10} {'Spread':<8} {'Liquidity':<12}")
        print("-" * 80)
        
        # Sort by probability (highest first)
        market_probabilities.sort(key=lambda x: x['probability'], reverse=True)
        
        for market in market_probabilities:
            print(f"{market['range']:<15} {market['probability']:<12.1f}% ${market['bid']:<9.2f} ${market['ask']:<9.2f} ${market['spread']:<7.2f} ${market['liquidity']:<11,.0f}")
        
        print("\n" + "=" * 80)
        
        # Most likely outcome
        if market_probabilities:
            most_likely = market_probabilities[0]
            print(f"🎯 HIGHEST PROBABILITY: {most_likely['range']} tweets ({most_likely['probability']:.1f}%)")
            
            # Calculate market expectation
            total_prob = sum([m['probability'] for m in market_probabilities if m['probability'] > 0])
            if total_prob > 0:
                expected_tweets = 0
                for market in market_probabilities:
                    if market['probability'] > 0:
                        range_str = market['range']
                        if '–' in range_str:
                            parts = range_str.split('–')
                            midpoint = (float(parts[0]) + float(parts[1])) / 2
                        elif '<' in range_str:
                            midpoint = 40
                        elif '+' in range_str:
                            midpoint = 250
                        else:
                            try:
                                midpoint = float(range_str)
                            except:
                                midpoint = 0
                        
                        weight = market['probability'] / total_prob
                        expected_tweets += midpoint * weight
                
                print(f"📊 MARKET EXPECTS: ~{expected_tweets:.0f} tweets")
                print(f"📈 Total Active Probability: {total_prob:.1f}%")
                
                # Top 3 most likely ranges
                print(f"\n🥇 TOP 3 MOST LIKELY:")
                for i, market in enumerate(market_probabilities[:3], 1):
                    print(f"   {i}. {market['range']} tweets: {market['probability']:.1f}%")
        
        print(f"\n✅ Found live probabilities for {len(market_probabilities)} active markets!")
    else:
        print("❌ No active markets with probabilities found")
        print("This might be because the market is too new or has no trading activity yet.")

if __name__ == "__main__":
    main() 