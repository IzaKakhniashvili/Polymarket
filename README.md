# Polymarket Data Extraction Toolkit 📊

A complete toolkit for **finding markets** and **extracting data** from Polymarket. No predictions, just pure market data extraction.

## 🎯 What This Toolkit Does

✅ **Find Markets**: Search and discover Polymarket events  
✅ **Extract Market Data**: Get order books, probabilities, liquidity  
✅ **Monitor Markets**: Real-time market status monitoring  
✅ **Export Data**: Save market data in JSON/CSV formats  

## 📁 Directory Structure

```
PolymarketToolkit/
├── src/
│   ├── constants.py                    # API endpoints and configuration
│   ├── polymarket/
│   │   ├── api_client.py              # CORE API CLIENT (main interface)
│   │   └── order_book/
│   │       ├── fetch_elon_market.py   # Market fetching script
│   │       ├── show_market_status.py  # Real-time market monitoring
│   │       └── visualize_order_book.py # Market data visualization
│   └── polymarket_predictor/
│       └── market_api.py              # Market discovery utilities
├── requirements.txt                    # Python dependencies
├── README.md                          # This file
└── market_finder.py                   # EASY-TO-USE MAIN SCRIPT
```

## 🚀 Quick Start

### 1. Install Dependencies
```bash
cd PolymarketToolkit
pip install -r requirements.txt
```

### 2. Use the Main Script (Easiest Way)
```python
python market_finder.py --url "https://polymarket.com/event/your-event"
```

### 3. Or Use Individual Components

#### Find Market from URL
```python
from src.polymarket.api_client import PolymarketAPIClient

# Extract market info from URL
url = "https://polymarket.com/event/elon-musk-tweets-2024"
slug = PolymarketAPIClient.extract_slug_from_url(url)
markets, title = PolymarketAPIClient.get_market_details_from_gamma(slug)

print(f"Event: {title}")
for market in markets:
    print(f"Question: {market['question']}")
    print(f"Token ID: {market['token_id']}")
```

#### Get Market Data in JSON Format
```python
from src.polymarket.order_book.show_market_status import get_market_data_json

# Get complete market data
market_data = get_market_data_json(refresh=True)
print(market_data)
```

#### Monitor Market Status
```bash
python -m src.polymarket.order_book.show_market_status --refresh --quick
```

## 🔧 Core Functions

### **🎯 Market Discovery**
- `extract_slug_from_url(url)` - Extract event slug from Polymarket URLs
- `get_market_details_from_gamma(slug)` - Get market details from event slug
- `extract_tid_from_url(url)` - Extract thread ID from URLs

### **📊 Data Extraction**
- `get_market_data_json(refresh=True)` - **MAIN FUNCTION** - Get complete market data
- `get_order_frames(event_slug)` - Get order book data
- `fetch_order_book_from_clob(token_id)` - Get order book from CLOB API
- `calculate_market_stats(data)` - Calculate probabilities and spreads

### **📈 Real-time Monitoring**
- `show_market_status()` - Display market status in terminal
- `find_latest_order_book_file()` - Find cached market data
- `save_order_book(data, title)` - Save market data to JSON

## 🛠️ API Endpoints

```python
GAMMA_API_HOST = "https://gamma-api.polymarket.com"          # Market discovery
CLOB_API_HOST = "https://clob.polymarket.com"               # Order books  
POLYMARKET_API_HOST = "https://polymarket.com/api"          # General API
POLYMARKET_ORDER_BOOK_API = "https://polymarket.com/api/order-books"  # Order books
```

## 📊 Data You Can Extract

### **Market Information**
- ✅ Market questions and descriptions
- ✅ Token IDs for trading
- ✅ Market IDs and hashes
- ✅ Event titles and metadata
- ✅ Outcome options (YES/NO, multiple choice)

### **Trading Data**
- ✅ Order books (buy/sell orders)
- ✅ Current market probabilities (%)
- ✅ Best bid/ask prices
- ✅ Market spreads
- ✅ Total liquidity
- ✅ Order sizes and volumes

### **Real-time Updates**
- ✅ Live market monitoring
- ✅ Price changes
- ✅ Liquidity updates
- ✅ New orders tracking

## 🎮 Usage Examples

### Example 1: Find Any Market
```python
from src.polymarket.api_client import PolymarketAPIClient

# From any Polymarket URL
url = "https://polymarket.com/event/bitcoin-price-2024?tid=123"
slug = PolymarketAPIClient.extract_slug_from_url(url)
markets, title = PolymarketAPIClient.get_market_details_from_gamma(slug)

for market in markets:
    print(f"{market['question']} - Token: {market['token_id']}")
```

### Example 2: Get Live Market Data
```python
from src.polymarket.order_book.show_market_status import get_market_data_json

# Get real-time market data
data = get_market_data_json(refresh=True)

for range_name, market_info in data['markets'].items():
    print(f"{range_name}: {market_info['probability']:.1f}%")
```

### Example 3: Monitor Market Real-time
```bash
# Terminal monitoring with auto-refresh
python -m src.polymarket.order_book.show_market_status --refresh --interval 30
```

### Example 4: Save Market Data
```python
from src.polymarket.order_book.fetch_elon_market import fetch_elon_order_book

# Fetch and save to JSON
output_path = fetch_elon_order_book(output_file="my_market.json")
print(f"Data saved to: {output_path}")
```

## 🔍 Finding Markets

### Method 1: From URL
```python
# If you have a Polymarket URL
url = "https://polymarket.com/event/your-event-name"
slug = PolymarketAPIClient.extract_slug_from_url(url)
```

### Method 2: Direct API Search  
```python
import requests

# Search for events
response = requests.get("https://gamma-api.polymarket.com/events?slug=search-term")
events = response.json()
```

### Method 3: Browse Recent Events
```python
# Get recent events (you'll need to implement this)
response = requests.get("https://gamma-api.polymarket.com/events")
recent_events = response.json()
```

## 🎛️ Command Line Tools

```bash
# Fetch specific market data
python -m src.polymarket.order_book.fetch_elon_market --output my_data.json

# Monitor market status  
python -m src.polymarket.order_book.show_market_status --refresh --quick

# Visualize order book
python -m src.polymarket.order_book.visualize_order_book data.json
```

## 📈 Output Formats

### JSON Format (Main Output)
```json
{
  "timestamp": "2024-06-02T12:00:00",
  "event_title": "Event Name",
  "markets": {
    "Range 1": {
      "probability": 25.5,
      "bid": 24.0,
      "ask": 27.0,
      "spread": 3.0,
      "liquidity": 15000,
      "token_id": "0x123..."
    }
  }
}
```

### Terminal Output
```
Market Status - Event Name
==========================
Range 1      │ 25.5% │ $15K liquidity
Range 2      │ 30.2% │ $22K liquidity  
Range 3      │ 44.3% │ $18K liquidity
```

## 🐛 Troubleshooting

### Common Issues
1. **Import Errors**: Ensure you're in the PolymarketToolkit directory
2. **API Connection**: Check internet connection and API endpoints
3. **Invalid URLs**: Verify Polymarket URL format
4. **Missing Data**: Some markets might not have order book data

### Debug Mode
```python
# Enable debug output
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 🔗 Dependencies

- `requests` - HTTP requests to Polymarket APIs
- `py-clob-client` - Polymarket CLOB client
- `pandas` - Data manipulation
- `matplotlib` - Visualization (optional)

## 📝 Notes

- **No Predictions**: This toolkit only extracts data, doesn't make predictions
- **Read-Only**: No trading functionality, only data extraction
- **Rate Limits**: Be respectful of API rate limits
- **Real-time**: Data is as real-time as Polymarket APIs allow

---

**Ready to extract all the Polymarket data you need!** 🚀📊 