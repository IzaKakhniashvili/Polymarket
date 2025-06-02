#!/usr/bin/env python3
"""
Comprehensive Market Analysis Display
This script displays all market data in a clear, easy-to-understand format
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
        return "< 80", 0, 79
    elif "or more" in question.lower():
        return "230+", 230, 999
    else:
        # Look for range pattern like "80–94"
        range_match = re.search(r'(\d+)–(\d+)', question)
        if range_match:
            start = int(range_match.group(1))
            end = int(range_match.group(2))
            return f"{start}–{end}", start, end
    
    return "Unknown", 0, 0

def create_probability_bar(probability, width=50):
    """Create a visual probability bar"""
    filled = int((probability / 100) * width)
    bar = "█" * filled + "░" * (width - filled)
    return f"[{bar}] {probability:.1f}%"

def format_currency(amount):
    """Format currency with appropriate precision"""
    if amount >= 1000:
        return f"${amount:,.0f}"
    elif amount >= 1:
        return f"${amount:.2f}"
    else:
        return f"${amount:.3f}"

def get_confidence_level(probability):
    """Get confidence level description"""
    if probability >= 20:
        return "🔥 HIGH"
    elif probability >= 10:
        return "📈 MEDIUM"
    elif probability >= 5:
        return "📊 LOW"
    elif probability >= 1:
        return "⚡ VERY LOW"
    else:
        return "💤 MINIMAL"

def main():
    """Main function to display comprehensive market analysis"""
    
    print("=" * 100)
    print("🎯 COMPREHENSIVE POLYMARKET ANALYSIS DASHBOARD")
    print("=" * 100)
    
    # Find the most recent JSON file
    json_files = glob.glob("market_data_elon-musk-of-tweets-may-30-june-6_*.json")
    if not json_files:
        print("❌ No market data JSON files found!")
        print("Please run 'python get_market_data.py' first to get market data.")
        return
    
    # Get the most recent file
    latest_file = max(json_files, key=os.path.getctime)
    
    try:
        with open(latest_file, 'r') as f:
            data = json.load(f)
    except Exception as e:
        print(f"❌ Error reading JSON file: {e}")
        return
    
    # Header Information
    print(f"📊 EVENT: {data.get('event_title', 'Unknown')}")
    print(f"🔗 URL: {data.get('url', 'Unknown')}")
    print(f"⏰ DATA TIME: {data.get('timestamp', 'Unknown')}")
    print(f"📁 DATA FILE: {latest_file}")
    print()
    
    # Get order frames
    order_frames = data.get('order_frames', {})
    if not order_frames:
        print("❌ No market data available!")
        return
    
    # Collect and process market data
    market_probabilities = []
    
    for question, market_data in order_frames.items():
        if isinstance(market_data, dict) and 'buy_orders' in market_data:
            buy_orders = market_data.get('buy_orders', [])
            sell_orders = market_data.get('sell_orders', [])
            market_id = market_data.get('market_id', 'Unknown')
            
            prob, bid, ask, spread, bid_liq, ask_liq = calculate_probability_from_order_book(
                buy_orders, sell_orders
            )
            
            if prob is not None and prob > 0:
                range_text, start_range, end_range = extract_tweet_range(question)
                
                market_probabilities.append({
                    'range': range_text,
                    'start_range': start_range,
                    'end_range': end_range,
                    'question': question,
                    'probability': prob,
                    'bid': bid,
                    'ask': ask,
                    'spread': spread,
                    'bid_liquidity': bid_liq,
                    'ask_liquidity': ask_liq,
                    'total_liquidity': bid_liq + ask_liq,
                    'buy_orders': len(buy_orders),
                    'sell_orders': len(sell_orders),
                    'market_id': market_id
                })
    
    # Sort by probability (highest first)
    market_probabilities.sort(key=lambda x: x['probability'], reverse=True)
    
    if not market_probabilities:
        print("❌ No active markets with probabilities found!")
        return
    
    # SECTION 1: QUICK OVERVIEW
    print("🏆 QUICK OVERVIEW")
    print("-" * 100)
    most_likely = market_probabilities[0]
    total_prob = sum([m['probability'] for m in market_probabilities])
    total_liquidity = sum([m['total_liquidity'] for m in market_probabilities])
    
    print(f"🎯 MOST LIKELY OUTCOME: {most_likely['range']} tweets ({most_likely['probability']:.1f}%)")
    print(f"📊 TOTAL ACTIVE PROBABILITY: {total_prob:.1f}%")
    print(f"💰 TOTAL MARKET LIQUIDITY: {format_currency(total_liquidity)}")
    print(f"🎪 ACTIVE MARKETS: {len(market_probabilities)}")
    
    # Calculate expected value
    expected_tweets = 0
    for market in market_probabilities:
        if market['end_range'] == 999:  # 230+ case
            midpoint = 250
        else:
            midpoint = (market['start_range'] + market['end_range']) / 2
        weight = market['probability'] / total_prob
        expected_tweets += midpoint * weight
    
    print(f"🎲 MARKET EXPECTS: ~{expected_tweets:.0f} tweets")
    print()
    
    # SECTION 2: PROBABILITY RANKINGS
    print("🏅 PROBABILITY RANKINGS")
    print("-" * 100)
    
    for i, market in enumerate(market_probabilities, 1):
        confidence = get_confidence_level(market['probability'])
        bar = create_probability_bar(market['probability'], 30)
        
        print(f"{i:2d}. {market['range']:<12} {bar} {confidence}")
    print()
    
    # SECTION 3: DETAILED MARKET ANALYSIS
    print("📈 DETAILED MARKET ANALYSIS")
    print("-" * 100)
    print(f"{'Rank':<4} {'Range':<12} {'Prob':<8} {'Bid':<8} {'Ask':<8} {'Spread':<8} {'Liquidity':<12} {'Orders':<10} {'Confidence'}")
    print("-" * 100)
    
    for i, market in enumerate(market_probabilities, 1):
        confidence = get_confidence_level(market['probability'])
        orders_text = f"{market['buy_orders']}B/{market['sell_orders']}S"
        
        print(f"{i:<4} {market['range']:<12} {market['probability']:<8.1f}% "
              f"{format_currency(market['bid']):<8} {format_currency(market['ask']):<8} "
              f"{format_currency(market['spread']):<8} {format_currency(market['total_liquidity']):<12} "
              f"{orders_text:<10} {confidence}")
    print()
    
    # SECTION 4: TOP 3 MARKETS DEEP DIVE
    print("🔍 TOP 3 MARKETS - DEEP DIVE")
    print("-" * 100)
    
    for i, market in enumerate(market_probabilities[:3], 1):
        print(f"#{i} {market['range']} TWEETS - {market['probability']:.1f}% PROBABILITY")
        print(f"    📊 Market ID: {market['market_id']}")
        print(f"    💵 Best Bid: {format_currency(market['bid'])} | Best Ask: {format_currency(market['ask'])}")
        print(f"    📏 Spread: {format_currency(market['spread'])} ({(market['spread']/market['ask']*100 if market['ask'] > 0 else 0):.1f}%)")
        print(f"    💎 Liquidity: {format_currency(market['total_liquidity'])} (Bid: {format_currency(market['bid_liquidity'])} | Ask: {format_currency(market['ask_liquidity'])})")
        print(f"    📦 Order Count: {market['buy_orders']} buy orders, {market['sell_orders']} sell orders")
        print(f"    🎯 Confidence: {get_confidence_level(market['probability'])}")
        print()
    
    # SECTION 5: MARKET INSIGHTS
    print("💡 MARKET INSIGHTS")
    print("-" * 100)
    
    # Most liquid market
    most_liquid = max(market_probabilities, key=lambda x: x['total_liquidity'])
    print(f"🌊 MOST LIQUID MARKET: {most_liquid['range']} tweets ({format_currency(most_liquid['total_liquidity'])})")
    
    # Tightest spread
    tightest_spread = min(market_probabilities, key=lambda x: x['spread'])
    print(f"📏 TIGHTEST SPREAD: {tightest_spread['range']} tweets ({format_currency(tightest_spread['spread'])})")
    
    # Most orders
    most_orders = max(market_probabilities, key=lambda x: x['buy_orders'] + x['sell_orders'])
    total_orders = most_orders['buy_orders'] + most_orders['sell_orders']
    print(f"📦 MOST ACTIVE TRADING: {most_orders['range']} tweets ({total_orders} total orders)")
    
    # Price range analysis
    min_price = min(market_probabilities, key=lambda x: x['bid'])
    max_price = max(market_probabilities, key=lambda x: x['ask'])
    print(f"💰 PRICE RANGE: {format_currency(min_price['bid'])} - {format_currency(max_price['ask'])}")
    
    # Probability distribution
    high_prob_count = len([m for m in market_probabilities if m['probability'] >= 10])
    print(f"📊 HIGH PROBABILITY OUTCOMES (>10%): {high_prob_count}/{len(market_probabilities)}")
    print()
    
    # SECTION 6: TRADING OPPORTUNITIES
    print("💰 POTENTIAL TRADING OPPORTUNITIES")
    print("-" * 100)
    
    # Best value opportunities (high probability, low price)
    value_markets = sorted(market_probabilities, key=lambda x: x['probability'] / x['ask'], reverse=True)[:3]
    print("🎯 BEST VALUE BETS (High Probability vs Low Price):")
    for i, market in enumerate(value_markets, 1):
        ratio = market['probability'] / market['ask'] if market['ask'] > 0 else 0
        print(f"   {i}. {market['range']} tweets - {market['probability']:.1f}% for {format_currency(market['ask'])} (Value Score: {ratio:.2f})")
    
    print()
    
    # Arbitrage opportunities (large spreads)
    large_spreads = sorted(market_probabilities, key=lambda x: x['spread'], reverse=True)[:3]
    print("📈 LARGEST SPREADS (Potential Arbitrage):")
    for i, market in enumerate(large_spreads, 1):
        spread_pct = (market['spread'] / market['ask'] * 100) if market['ask'] > 0 else 0
        print(f"   {i}. {market['range']} tweets - {format_currency(market['spread'])} spread ({spread_pct:.1f}%)")
    
    print()
    
    # SECTION 7: SUMMARY & RECOMMENDATION
    print("📝 SUMMARY & RECOMMENDATION")
    print("-" * 100)
    
    # Market sentiment
    high_range_prob = sum([m['probability'] for m in market_probabilities if m['start_range'] >= 200])
    low_range_prob = sum([m['probability'] for m in market_probabilities if m['end_range'] < 140])
    
    if high_range_prob > 50:
        sentiment = "🚀 BULLISH - Market expects HIGH tweet activity"
    elif low_range_prob > 50:
        sentiment = "📉 BEARISH - Market expects LOW tweet activity"
    else:
        sentiment = "⚖️ NEUTRAL - Market is balanced"
    
    print(f"🎭 MARKET SENTIMENT: {sentiment}")
    print(f"🎯 RECOMMENDED FOCUS: Top 3 markets represent {sum([m['probability'] for m in market_probabilities[:3]]):.1f}% of total probability")
    print(f"⚠️  RISK LEVEL: {'LOW' if most_likely['probability'] > 25 else 'MEDIUM' if most_likely['probability'] > 15 else 'HIGH'} (Most likely outcome: {most_likely['probability']:.1f}%)")
    
    print()
    print("✅ Analysis complete! Use this data to make informed trading decisions.")
    print("=" * 100)

if __name__ == "__main__":
    main() 