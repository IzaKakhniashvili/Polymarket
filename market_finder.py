#!/usr/bin/env python3
"""
Polymarket Market Finder - Easy-to-use script for finding markets and extracting data

This script provides a simple interface to:
1. Find markets from Polymarket URLs
2. Extract comprehensive market data
3. Monitor markets in real-time
4. Export data in various formats

Usage:
    python market_finder.py --url "https://polymarket.com/event/your-event"
    python market_finder.py --search "bitcoin price"
    python market_finder.py --monitor --refresh
"""

import argparse
import json
import sys
import os
from typing import Dict, Any, Optional

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    from src.polymarket.api_client import PolymarketAPIClient
    from src.polymarket.order_book.show_market_status import get_market_data_json, show_market_status
    from src.polymarket.order_book.fetch_elon_market import fetch_elon_order_book
    from src.polymarket_predictor.market_api import get_market_details
    import requests
except ImportError as e:
    print(f"Import error: {e}")
    print("Please ensure you're in the PolymarketToolkit directory and have installed dependencies:")
    print("pip install -r requirements.txt")
    sys.exit(1)

class PolymarketFinder:
    """Main class for finding and extracting Polymarket data"""
    
    def __init__(self):
        self.api_client = PolymarketAPIClient()
    
    def find_market_from_url(self, url: str) -> Dict[str, Any]:
        """
        Find market data from a Polymarket URL
        
        Args:
            url: Polymarket event URL
            
        Returns:
            Dictionary with market information
        """
        print(f"🔍 Analyzing URL: {url}")
        
        # Extract slug from URL
        slug = self.api_client.extract_slug_from_url(url)
        if not slug:
            return {"error": "Could not extract event slug from URL"}
        
        print(f"📍 Event slug: {slug}")
        
        # Get market details
        market_details, event_title = self.api_client.get_market_details_from_gamma(slug)
        if not market_details:
            return {"error": f"No market data found for event: {slug}"}
        
        print(f"🎯 Event: {event_title}")
        print(f"📊 Found {len(market_details)} markets")
        
        # Get order book data
        try:
            order_frames = self.api_client.get_order_frames(event_slug=slug)
            has_order_data = bool(order_frames)
        except Exception as e:
            print(f"⚠️  Could not fetch order book data: {e}")
            has_order_data = False
        
        return {
            "event_title": event_title,
            "event_slug": slug,
            "market_count": len(market_details),
            "markets": market_details,
            "has_order_data": has_order_data,
            "url": url
        }
    
    def search_markets(self, search_term: str) -> Dict[str, Any]:
        """
        Search for markets using a search term
        
        Args:
            search_term: Term to search for
            
        Returns:
            Dictionary with search results
        """
        print(f"🔎 Searching for: {search_term}")
        
        try:
            # Try searching via Gamma API
            response = requests.get(f"https://gamma-api.polymarket.com/events?slug={search_term}")
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list) and data:
                    return {
                        "search_term": search_term,
                        "results_count": len(data),
                        "events": data[:5]  # Limit to first 5 results
                    }
                elif isinstance(data, dict) and data.get("events"):
                    return {
                        "search_term": search_term,
                        "results_count": len(data["events"]),
                        "events": data["events"][:5]  # Limit to first 5 results
                    }
            
            return {"error": f"No results found for: {search_term}"}
            
        except Exception as e:
            return {"error": f"Search failed: {str(e)}"}
    
    def get_market_data(self, event_slug: str = None, refresh: bool = True) -> Dict[str, Any]:
        """
        Get comprehensive market data
        
        Args:
            event_slug: Specific event slug (optional)
            refresh: Whether to fetch fresh data
            
        Returns:
            Dictionary with market data
        """
        print(f"📊 Getting market data (refresh={refresh})...")
        
        try:
            # Use the existing market data function
            market_data = get_market_data_json(refresh=refresh)
            return market_data
        except Exception as e:
            return {"error": f"Failed to get market data: {str(e)}"}
    
    def monitor_markets(self, interval: int = 30, quick: bool = True):
        """
        Monitor markets in real-time
        
        Args:
            interval: Refresh interval in seconds
            quick: Whether to show quick view
        """
        print(f"📈 Starting market monitor (refresh every {interval}s)...")
        print("Press Ctrl+C to stop")
        
        try:
            show_market_status(refresh=True, interval=interval, quick=quick)
        except KeyboardInterrupt:
            print("\n👋 Market monitoring stopped")
        except Exception as e:
            print(f"❌ Monitor error: {e}")
    
    def export_data(self, data: Dict[str, Any], filename: str, format: str = "json"):
        """
        Export data to file
        
        Args:
            data: Data to export
            filename: Output filename
            format: Export format (json, csv)
        """
        try:
            if format.lower() == "json":
                with open(filename, 'w') as f:
                    json.dump(data, f, indent=2, default=str)
                print(f"✅ Data exported to: {filename}")
            else:
                print(f"❌ Unsupported format: {format}")
        except Exception as e:
            print(f"❌ Export failed: {e}")

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Polymarket Market Finder - Find markets and extract data",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python market_finder.py --url "https://polymarket.com/event/bitcoin-2024"
  python market_finder.py --search "election"
  python market_finder.py --monitor --interval 60
  python market_finder.py --market-data --export data.json
        """
    )
    
    # Main action arguments
    parser.add_argument('--url', type=str, help='Polymarket event URL to analyze')
    parser.add_argument('--search', type=str, help='Search term to find markets')
    parser.add_argument('--monitor', action='store_true', help='Monitor markets in real-time')
    parser.add_argument('--market-data', action='store_true', help='Get comprehensive market data')
    
    # Options
    parser.add_argument('--refresh', action='store_true', default=True, help='Fetch fresh data (default: True)')
    parser.add_argument('--interval', type=int, default=30, help='Monitor refresh interval in seconds (default: 30)')
    parser.add_argument('--quick', action='store_true', default=True, help='Show quick view (default: True)')
    parser.add_argument('--export', type=str, help='Export data to file (e.g., data.json)')
    parser.add_argument('--format', type=str, default='json', choices=['json', 'csv'], help='Export format (default: json)')
    
    args = parser.parse_args()
    
    # Create finder instance
    finder = PolymarketFinder()
    
    print("🚀 Polymarket Market Finder")
    print("=" * 50)
    
    try:
        # Main actions
        if args.url:
            # Find market from URL
            result = finder.find_market_from_url(args.url)
            
            if "error" in result:
                print(f"❌ Error: {result['error']}")
                return
            
            print(f"\n📋 Market Summary:")
            print(f"Event: {result['event_title']}")
            print(f"Markets: {result['market_count']}")
            print(f"Order Data: {'✅' if result['has_order_data'] else '❌'}")
            
            print(f"\n📊 Markets:")
            for i, market in enumerate(result['markets'][:5], 1):  # Show first 5
                print(f"{i}. {market.get('question', 'Unknown')}")
                print(f"   Token ID: {market.get('token_id', 'N/A')}")
                print(f"   Outcome: {market.get('outcome', 'N/A')}")
            
            if len(result['markets']) > 5:
                print(f"   ... and {len(result['markets']) - 5} more markets")
            
            # Export if requested
            if args.export:
                finder.export_data(result, args.export, args.format)
        
        elif args.search:
            # Search for markets
            result = finder.search_markets(args.search)
            
            if "error" in result:
                print(f"❌ Error: {result['error']}")
                return
            
            print(f"\n🎯 Search Results for '{result['search_term']}':")
            print(f"Found: {result['results_count']} events")
            
            for i, event in enumerate(result.get('events', []), 1):
                title = event.get('title', 'Unknown Event')
                slug = event.get('slug', 'N/A')
                print(f"{i}. {title}")
                print(f"   Slug: {slug}")
                if event.get('markets'):
                    print(f"   Markets: {len(event['markets'])}")
            
            # Export if requested
            if args.export:
                finder.export_data(result, args.export, args.format)
        
        elif args.monitor:
            # Monitor markets
            finder.monitor_markets(interval=args.interval, quick=args.quick)
        
        elif args.market_data:
            # Get market data
            result = finder.get_market_data(refresh=args.refresh)
            
            if "error" in result:
                print(f"❌ Error: {result['error']}")
                return
            
            print(f"\n📊 Market Data:")
            print(f"Event: {result.get('event_title', 'Unknown')}")
            print(f"Timestamp: {result.get('timestamp', 'N/A')}")
            
            markets = result.get('markets', {})
            print(f"Markets: {len(markets)}")
            
            for name, data in list(markets.items())[:5]:  # Show first 5
                prob = data.get('probability', 0)
                liquidity = data.get('liquidity', 0)
                print(f"  {name}: {prob:.1f}% (${liquidity:,.0f} liquidity)")
            
            if len(markets) > 5:
                print(f"  ... and {len(markets) - 5} more markets")
            
            # Export if requested
            if args.export:
                finder.export_data(result, args.export, args.format)
        
        else:
            # No action specified, show help
            parser.print_help()
            print("\n💡 Quick start:")
            print("  python market_finder.py --url 'https://polymarket.com/event/your-event'")
            print("  python market_finder.py --search 'bitcoin'")
            print("  python market_finder.py --monitor")
    
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main() 