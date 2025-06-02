#!/usr/bin/env python3
"""
Get Live Probabilities from Polymarket Web API
This script gets the actual live probabilities and percentages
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
except ImportError as e:
    print(f"Import error: {e}")
    sys.exit(1)

def get_market_probabilities_from_gamma(event_slug):
    """Get market probabilities directly from Gamma API"""
    try:
        url = f"https://gamma-api.polymarket.com/events?slug={event_slug}"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        # Handle response format
        if isinstance(data, list) and data:
            event = data[0]
        elif isinstance(data, dict) and data.get("events"):
            event = data["events"][0]
        else:
            return None
        
        return event
    except Exception as e:
        print(f"Error fetching from Gamma API: {e}")
        return None

def get_clob_market_data(token_id):
    """Get market data from CLOB API"""
    try:
        url = f"https://clob.polymarket.com/price?token_id={token_id}"
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            return data
        return None
    except Exception as e:
        return None

def get_polymarket_order_book(market_id):
    """Get order book from Polymarket API"""
    try:
        url = f"https://polymarket.com/api/order-books/{market_id}"
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            return data
        return None
    except Exception as e:
        return None

def main():
    """Main function to get live probabilities"""
    
    market_url = "https://polymarket.com/event/elon-musk-of-tweets-may-30-june-6?tid=1748852311796"
    
    print("🎯 LIVE MARKET PROBABILITIES & PERCENTAGES")
    print("=" * 80)
    print(f"Market: Elon Musk Tweet Count (May 30 - June 6)")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80)
    
    # Get market details
    client = PolymarketAPIClient()
    slug = client.extract_slug_from_url(market_url)
    
    # Try to get detailed event data from Gamma API
    event_data = get_market_probabilities_from_gamma(slug)
    
    if not event_data:
        print("❌ Could not get event data")
        return
    
    print(f"Event: {event_data.get('title', 'Unknown')}")
    print(f"Description: {event_data.get('description', 'No description')}")
    print()
    
    markets = event_data.get('markets', [])
    
    if not markets:
        print("❌ No markets found in event data")
        return
    
    print(f"Found {len(markets)} markets")
    print()
    
    market_probabilities = []
    
    for i, market in enumerate(markets, 1):
        question = market.get('question', 'Unknown Question')
        market_id = market.get('id', 'Unknown')
        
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
        
        print(f"📊 MARKET {i}: {question}")
        print(f"   Range: {range_text}")
        print(f"   Market ID: {market_id}")
        print("-" * 60)
        
        # Try to get outcomes with prices
        outcomes_str = market.get('outcomes')
        clobTokenIds_str = market.get('clobTokenIds')
        
        if outcomes_str and clobTokenIds_str:
            try:
                outcomes = json.loads(outcomes_str)
                token_ids = json.loads(clobTokenIds_str)
                
                print(f"   Outcomes: {outcomes}")
                print(f"   Token IDs: {token_ids}")
                
                # For each outcome, try to get price data
                for j, (outcome, token_id) in enumerate(zip(outcomes, token_ids)):
                    print(f"   {outcome} (Token: {token_id})")
                    
                    # Try CLOB API for price
                    clob_data = get_clob_market_data(token_id)
                    if clob_data:
                        price = clob_data.get('price')
                        if price:
                            print(f"      💰 Current Price: ${float(price):.3f}")
                            print(f"      🎯 Probability: {float(price) * 100:.1f}%")
                            
                            if outcome.lower() == 'yes':
                                market_probabilities.append({
                                    'range': range_text,
                                    'question': question,
                                    'probability': float(price) * 100,
                                    'price': float(price),
                                    'token_id': token_id
                                })
                        else:
                            print(f"      ⚠️  No price data available")
                    else:
                        print(f"      ❌ Could not get CLOB data")
                
            except json.JSONDecodeError as e:
                print(f"   ❌ Error parsing outcomes: {e}")
        
        # Try to get order book data
        order_book = get_polymarket_order_book(market_id)
        if order_book:
            print(f"   ✅ Order book data available")
            # Process order book if needed
        else:
            print(f"   ⚠️  No order book data")
        
        print()
    
    # Summary table
    if market_probabilities:
        print("=" * 80)
        print("📊 LIVE PROBABILITY SUMMARY")
        print("=" * 80)
        print(f"{'Tweet Range':<15} {'Probability':<12} {'Price':<10} {'Token ID':<20}")
        print("-" * 80)
        
        # Sort by probability (highest first)
        market_probabilities.sort(key=lambda x: x['probability'], reverse=True)
        
        for market in market_probabilities:
            token_display = market['token_id'][:20] + "..." if len(market['token_id']) > 20 else market['token_id']
            print(f"{market['range']:<15} {market['probability']:<12.1f}% ${market['price']:<9.3f} {token_display:<20}")
        
        # Most likely outcome
        if market_probabilities:
            most_likely = market_probabilities[0]
            print(f"\n🎯 HIGHEST PROBABILITY: {most_likely['range']} tweets ({most_likely['probability']:.1f}%)")
            
            # Calculate expected tweet count
            total_prob = sum([m['probability'] for m in market_probabilities])
            if total_prob > 0:
                expected_tweets = 0
                for market in market_probabilities:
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
                
                print(f"📈 MARKET EXPECTS: {expected_tweets:.1f} tweets")
                print(f"📊 Total Probability: {total_prob:.1f}%")
    else:
        print("❌ No probability data found")
    
    print(f"\n✅ Live probability analysis completed!")

if __name__ == "__main__":
    main() 