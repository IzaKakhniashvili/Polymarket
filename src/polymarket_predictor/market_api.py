"""
Market API utilities for Polymarket prediction markets.
"""

import requests
from typing import Dict, Any, Optional, List, Tuple

def get_market_details(event_slug: str) -> Tuple[Optional[List[Dict[str, Any]]], Optional[str]]:
    """
    Get market details from event slug using Gamma API.
    
    Args:
        event_slug: The event slug from the URL
        
    Returns:
        Tuple of (market_details_list, event_title)
    """
    try:
        from src.polymarket.api_client import PolymarketAPIClient
        return PolymarketAPIClient.get_market_details_from_gamma(event_slug)
    except Exception as e:
        print(f"Error getting market details: {e}")
        return None, None 