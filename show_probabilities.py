#!/usr/bin/env python3
"""
Show Market Probabilities and Percentages
This script focuses on displaying clear probabilities for each market option
"""

import sys
import os
import json
from datetime import datetime

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    from src.polymarket.api_client import PolymarketAPIClient
    from py_clob_client.client import ClobClient
    from py_clob_client.clob_types import BookParams
except ImportError as e:
    print(f"Import error: {e}")
    sys.exit(1)

def get_token_order_book(token_id, clob_client):
    """Get order book for a specific token"""
    try:
        book_params = BookParams(token_id=token_id)
        order_book = clob_client.get_order_book(book_params)
        return order_book
    except Exception as e:
        print(f"  [Debug] Error getting order book for token {token_id}: {e}")
        return None

def calculate_probability_from_orders(order_book):
    """Calculate probability from order book data"""
    if not order_book or 'bids' not in order_book or 'asks' not in order_book:
        return None, None, None, None
    
    bids = order_book.get('bids', [])
    asks = order_book.get('asks', [])
    
    if not bids and not asks:
        return None, None, None, None
    
    # Get best bid and ask
    best_bid = float(bids[0]['price']) if bids else 0
    best_ask = float(asks[0]['price']) if asks else 0
    
    # Calculate mid-price (probability)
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
    bid_liquidity = sum([float(bid['size']) * float(bid['price']) for bid in bids[:5]]) if bids else 0
    ask_liquidity = sum([float(ask['size']) * float(ask['price']) for ask in asks[:5]]) if asks else 0
    
    return probability, best_bid, best_ask, spread, bid_liquidity, ask_liquidity

def main():
    """Main function to show probabilities"""
    
    market_url = "https://polymarket.com/event/elon-musk-of-tweets-may-30-june-6?tid=1748852311796"
    
    print("🎯 POLYMARKET PROBABILITIES & PERCENTAGES")
    print("=" * 80)
    print(f"Market: Elon Musk Tweet Count (May 30 - June 6)")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80)
    
    # Initialize clients
    client = PolymarketAPIClient()
    clob_client = ClobClient(host="https://clob.polymarket.com", chain_id=137)
    
    # Get market details
    slug = client.extract_slug_from_url(market_url)
    markets, title = client.get_market_details_from_gamma(slug)
    
    if not markets:
        print("❌ No market data found")
        return
    
    print(f"Event: {title}")
    print()
    
    # Group markets by question (to pair YES/NO)
    questions_map = {}
    for market in markets:
        question = market.get('question', '')
        outcome = market.get('outcome', '')
        token_id = market.get('token_id', '')
        
        if question not in questions_map:
            questions_map[question] = {}
        
        questions_map[question][outcome] = {
            'token_id': token_id,
            'market': market
        }
    
    # Process each question and get probabilities
    market_probabilities = []
    
    for i, (question, outcomes) in enumerate(questions_map.items(), 1):
        print(f"📊 MARKET {i}: {question}")
        print("-" * 60)
        
        # Extract tweet range from question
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
        
        # Get YES token data
        if 'Yes' in outcomes:
            yes_token_id = outcomes['Yes']['token_id']
            print(f"  Getting order book for YES token: {yes_token_id}")
            
            # Get order book data
            order_book = get_token_order_book(yes_token_id, clob_client)
            
            if order_book:
                prob, bid, ask, spread, bid_liq, ask_liq = calculate_probability_from_orders(order_book)
                
                if prob is not None:
                    print(f"  ✅ SUCCESS!")
                    print(f"  🎯 PROBABILITY: {prob:.1f}%")
                    print(f"  💵 Best Bid: ${bid:.3f}")
                    print(f"  💰 Best Ask: ${ask:.3f}")
                    print(f"  📊 Spread: ${spread:.3f}")
                    print(f"  💎 Liquidity: Bid ${bid_liq:,.0f} | Ask ${ask_liq:,.0f}")
                    
                    # Show top orders
                    if order_book.get('bids'):
                        print(f"  📈 Top 3 Buy Orders:")
                        for j, bid_order in enumerate(order_book['bids'][:3], 1):
                            price = float(bid_order['price'])
                            size = float(bid_order['size'])
                            print(f"      {j}. ${price:.3f} × {size:.0f} shares = ${price * size:,.0f}")
                    
                    if order_book.get('asks'):
                        print(f"  📉 Top 3 Sell Orders:")
                        for j, ask_order in enumerate(order_book['asks'][:3], 1):
                            price = float(ask_order['price'])
                            size = float(ask_order['size'])
                            print(f"      {j}. ${price:.3f} × {size:.0f} shares = ${price * size:,.0f}")
                    
                    market_probabilities.append({
                        'range': range_text,
                        'question': question,
                        'probability': prob,
                        'bid': bid,
                        'ask': ask,
                        'spread': spread,
                        'liquidity': bid_liq + ask_liq
                    })
                else:
                    print(f"  ⚠️  No active orders found")
            else:
                print(f"  ❌ Could not get order book data")
        else:
            print(f"  ⚠️  No YES token found for this market")
        
        print()
    
    # Summary table
    if market_probabilities:
        print("=" * 80)
        print("📊 PROBABILITY SUMMARY TABLE")
        print("=" * 80)
        print(f"{'Tweet Range':<15} {'Probability':<12} {'Best Bid':<10} {'Best Ask':<10} {'Spread':<10} {'Liquidity':<12}")
        print("-" * 80)
        
        # Sort by probability (highest first)
        market_probabilities.sort(key=lambda x: x['probability'], reverse=True)
        
        for market in market_probabilities:
            print(f"{market['range']:<15} {market['probability']:<12.1f}% ${market['bid']:<9.3f} ${market['ask']:<9.3f} ${market['spread']:<9.3f} ${market['liquidity']:<11,.0f}")
        
        # Most likely outcome
        most_likely = market_probabilities[0]
        print(f"\n🎯 HIGHEST PROBABILITY: {most_likely['range']} tweets ({most_likely['probability']:.1f}%)")
        
        # Calculate expected tweet count
        total_prob = sum([m['probability'] for m in market_probabilities])
        if total_prob > 0:
            expected_tweets = 0
            for market in market_probabilities:
                # Calculate range midpoint
                range_str = market['range']
                if '–' in range_str:
                    parts = range_str.split('–')
                    midpoint = (float(parts[0]) + float(parts[1])) / 2
                elif '<' in range_str:
                    midpoint = 40  # Assume midpoint for < 80
                elif '+' in range_str:
                    midpoint = 250  # Assume 250 for 230+
                else:
                    try:
                        midpoint = float(range_str)
                    except:
                        midpoint = 0
                
                # Weight by normalized probability
                weight = market['probability'] / total_prob
                expected_tweets += midpoint * weight
            
            print(f"📈 MARKET EXPECTS: {expected_tweets:.1f} tweets")
            print(f"📊 Total Market Probability: {total_prob:.1f}%")
    
    print(f"\n✅ Probability analysis completed!")

if __name__ == "__main__":
    main() 