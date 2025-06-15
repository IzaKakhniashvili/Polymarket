#!/usr/bin/env python3
"""
Market Analysis Example

This example shows how to analyze multiple Polymarket events
and compare their trading opportunities.
"""

import sys
import os
import json

# Add the parent directory to the path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.fetch_custom_market import fetch_market_data

def analyze_market_opportunities(urls):
    """Analyze multiple markets and rank by trading opportunities"""
    
    opportunities = []
    
    for url in urls:
        print(f"\n🔍 Analyzing: {url}")
        
        try:
            market_data = fetch_market_data(url)
            
            if not market_data:
                print("   ❌ Failed to fetch data")
                continue
            
            # Analyze each market in the event
            for question, data in market_data['markets'].items():
                if 'best_bid' in data and 'best_ask' in data:
                    spread = data['best_ask'] - data['best_bid']
                    midpoint = (data['best_bid'] + data['best_ask']) / 2
                    
                    opportunity = {
                        'event': market_data['event_title'],
                        'question': question,
                        'probability': midpoint,
                        'spread': spread,
                        'spread_pct': (spread / midpoint) * 100 if midpoint > 0 else 0,
                        'liquidity_score': data.get('buy_orders_count', 0) + data.get('sell_orders_count', 0),
                        'url': url
                    }
                    
                    opportunities.append(opportunity)
                    
        except Exception as e:
            print(f"   ❌ Error analyzing {url}: {e}")
    
    return opportunities

def rank_opportunities(opportunities):
    """Rank opportunities by various criteria"""
    
    print("\n" + "=" * 80)
    print("📊 MARKET ANALYSIS RESULTS")
    print("=" * 80)
    
    # Sort by spread percentage (higher spread = more opportunity)
    by_spread = sorted(opportunities, key=lambda x: x['spread_pct'], reverse=True)
    
    print("\n🎯 TOP 5 HIGHEST SPREAD OPPORTUNITIES:")
    for i, opp in enumerate(by_spread[:5], 1):
        print(f"\n{i}. {opp['question']}")
        print(f"   Event: {opp['event']}")
        print(f"   Probability: {opp['probability']:.2f}%")
        print(f"   Spread: {opp['spread']:.2f}% ({opp['spread_pct']:.1f}% of price)")
        print(f"   Liquidity: {opp['liquidity_score']} orders")
    
    # Sort by liquidity
    by_liquidity = sorted(opportunities, key=lambda x: x['liquidity_score'], reverse=True)
    
    print("\n💧 TOP 5 MOST LIQUID MARKETS:")
    for i, opp in enumerate(by_liquidity[:5], 1):
        print(f"\n{i}. {opp['question']}")
        print(f"   Event: {opp['event']}")
        print(f"   Liquidity: {opp['liquidity_score']} orders")
        print(f"   Spread: {opp['spread']:.2f}%")
    
    # Find extreme probabilities
    extreme_probs = [opp for opp in opportunities if opp['probability'] < 10 or opp['probability'] > 90]
    extreme_probs.sort(key=lambda x: min(x['probability'], 100 - x['probability']))
    
    print("\n⚡ EXTREME PROBABILITY MARKETS:")
    for i, opp in enumerate(extreme_probs[:5], 1):
        print(f"\n{i}. {opp['question']}")
        print(f"   Event: {opp['event']}")
        print(f"   Probability: {opp['probability']:.2f}%")
        print(f"   Spread: {opp['spread']:.2f}%")

def main():
    print("📈 Polymarket Market Analysis Tool")
    print("=" * 50)
    
    # Example URLs to analyze
    example_urls = [
        "https://polymarket.com/event/elon-musk-of-tweets-june-6-13?tid=1749399484377",
        # Add more URLs here to compare multiple markets
    ]
    
    print(f"Analyzing {len(example_urls)} market(s)...")
    
    # Analyze all markets
    opportunities = analyze_market_opportunities(example_urls)
    
    if not opportunities:
        print("❌ No opportunities found. Check your URLs and connection.")
        return
    
    # Rank and display results
    rank_opportunities(opportunities)
    
    # Save results to file
    output_file = "market_analysis_results.json"
    with open(output_file, 'w') as f:
        json.dump(opportunities, f, indent=2)
    
    print(f"\n💾 Results saved to: {output_file}")
    print(f"📊 Total opportunities analyzed: {len(opportunities)}")
    
    print("\n🎯 TRADING RECOMMENDATIONS:")
    print("1. Focus on markets with high spreads for market making")
    print("2. High liquidity markets are safer for larger trades")
    print("3. Extreme probability markets may offer arbitrage opportunities")
    print("4. Always verify market fundamentals before trading")

if __name__ == "__main__":
    main() 