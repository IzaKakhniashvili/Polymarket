# 🚀 QUICK START - Polymarket Data Extraction

Get started with Polymarket data extraction in 3 minutes!

## ⚡ Installation

```bash
cd PolymarketToolkit
pip install -r requirements.txt
```

## 🎯 Basic Usage

### 1. Find Market from URL
```bash
python market_finder.py --url "https://polymarket.com/event/your-event-name"
```

### 2. Search for Markets
```bash
python market_finder.py --search "bitcoin"
```

### 3. Get Real-time Market Data
```bash
python market_finder.py --market-data --export market_data.json
```

### 4. Monitor Markets Live
```bash
python market_finder.py --monitor --interval 30
```

## 📊 Python Code Examples

### Find Any Market
```python
from src.polymarket.api_client import PolymarketAPIClient

# From URL
client = PolymarketAPIClient()
slug = client.extract_slug_from_url("https://polymarket.com/event/bitcoin-2024")
markets, title = client.get_market_details_from_gamma(slug)

print(f"Event: {title}")
for market in markets:
    print(f"- {market['question']} (Token: {market['token_id']})")
```

### Get Market Data JSON
```python
from src.polymarket.order_book.show_market_status import get_market_data_json

# Get live data
data = get_market_data_json(refresh=True)
print(f"Event: {data['event_title']}")

for name, info in data['markets'].items():
    print(f"{name}: {info['probability']:.1f}% probability")
```

## 🔧 Core Functions

| Function | Purpose | Usage |
|----------|---------|--------|
| `extract_slug_from_url()` | Get slug from URL | `client.extract_slug_from_url(url)` |
| `get_market_details_from_gamma()` | Get market info | `client.get_market_details_from_gamma(slug)` |
| `get_market_data_json()` | Get complete data | `get_market_data_json(refresh=True)` |
| `get_order_frames()` | Get order books | `client.get_order_frames(slug)` |

## 📁 What You Get

✅ **Market Discovery**: Find any Polymarket event  
✅ **Token IDs**: For trading and API access  
✅ **Order Books**: Buy/sell orders with prices  
✅ **Probabilities**: Current market percentages  
✅ **Liquidity**: Market depth and spreads  
✅ **Real-time**: Live market monitoring  

## 🎛️ Command Line Quick Reference

```bash
# Basic market info
python market_finder.py --url "YOUR_URL"

# Search markets  
python market_finder.py --search "TERM"

# Live monitoring
python market_finder.py --monitor

# Export data
python market_finder.py --market-data --export data.json

# Help
python market_finder.py --help
```

## 🐛 Troubleshooting

**Import errors?**
```bash
pip install -r requirements.txt
```

**No data found?**
- Check URL format
- Verify internet connection
- Try different event slug

**API errors?**
- Polymarket APIs might be rate-limited
- Try again in a few minutes

---

**You're ready to extract Polymarket data!** 🎯📊 