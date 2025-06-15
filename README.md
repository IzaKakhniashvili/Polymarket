# 🎯 Polymarket Automated Trading Bot

A comprehensive Python-based automated trading system for Polymarket prediction markets. This project provides tools for market analysis, automated trading, position tracking, and portfolio management.

## 📁 Project Structure

```
polymarket_algo/
├── 📁 scripts/           # Main trading and analysis scripts
│   ├── automated_trading.py      # Main automated trading bot
│   ├── fetch_custom_market.py    # Market data fetching
│   └── check_positions.py        # Position monitoring
├── 📁 tools/             # Utility and setup tools
│   ├── setup_wallet.py          # Wallet configuration
│   ├── get_wallet_address.py    # Address derivation
│   └── check_transactions.py    # Transaction monitoring
├── 📁 src/               # Core library modules
│   ├── polymarket/              # Polymarket API clients
│   ├── bidding_decision/        # Trading algorithms
│   └── polymarket_predictor/    # Market prediction models
├── 📁 config/            # Configuration files
│   └── cookies.json            # Session cookies
├── 📁 docs/              # Documentation
├── 📁 examples/          # Example usage scripts
├── 📁 data/              # Data storage
├── .env                  # Environment variables (create this)
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download the project
cd polymarket_algo

# Install dependencies
pip install -r requirements.txt
```

### 2. Setup Wallet

Create a `.env` file in the project root:

```env
WALLET_PRIVATE_KEY=0x72d2767667ec0671eb0f6d007d5ddead815ad4c9763d59a7b653eaabb93ca159
WALLET_ADDRESS=0xaE534c7579Eb9E1392bec11aF6642A43AC40f681
```

**⚠️ Security Warning**: Never share your private key or commit the `.env` file to version control!

### 3. Run Your First Trade

```bash
# Start the automated trading bot
python scripts/automated_trading.py
```

## 📊 Main Features

### 🤖 Automated Trading
- **Market Analysis**: Fetch real-time order book data
- **Smart Trading**: Execute buy/sell orders with proper risk management
- **Position Tracking**: Monitor your current positions and P&L

### 📈 Market Analysis
- **Real-time Data**: Live order book and probability analysis
- **Multiple Markets**: Support for any Polymarket event
- **Price Discovery**: Best bid/ask analysis and spread calculation

### 💰 Portfolio Management
- **Balance Tracking**: Monitor USDC and MATIC balances
- **Position Monitoring**: Track all your market positions
- **Transaction History**: Review your trading activity

## 🛠️ Available Scripts

### Main Scripts (`scripts/`)

#### `automated_trading.py` - Main Trading Bot
```bash
python scripts/automated_trading.py
```
- Interactive trading interface
- Market analysis and selection
- Automated order execution
- Real-time balance monitoring

#### `fetch_custom_market.py` - Market Data Fetcher
```bash
python scripts/fetch_custom_market.py "https://polymarket.com/event/your-event-url"
```
- Fetch comprehensive market data
- Order book analysis
- Probability calculations
- Export to JSON

#### `check_positions.py` - Position Monitor
```bash
python scripts/check_positions.py
```
- View all open positions
- Check pending orders
- Portfolio summary

### Utility Tools (`tools/`)

#### `setup_wallet.py` - Wallet Setup
```bash
python tools/setup_wallet.py
```
- Create `.env` file with wallet credentials
- Verify wallet configuration

#### `check_transactions.py` - Transaction Monitor
```bash
python tools/check_transactions.py
```
- Monitor recent blockchain transactions
- Track failed transactions
- Debug trading issues

## 🔧 Configuration

### Environment Variables

Create a `.env` file with the following variables:

```env
# Wallet Configuration (Required)
WALLET_PRIVATE_KEY=your_private_key_here
WALLET_ADDRESS=your_wallet_address_here

# API Configuration (Optional)
POLYMARKET_API_HOST=https://gamma-api.polymarket.com
CLOB_API_HOST=https://clob.polymarket.com
```

### MetaMask Setup

1. **Export Private Key**:
   - Open MetaMask → Account Details → Export Private Key
   - Enter your MetaMask password
   - Copy the private key (starts with 0x)

2. **Get Wallet Address**:
   - Your wallet address is displayed at the top of MetaMask
   - Copy the address (starts with 0x)

3. **Network Setup**:
   - Ensure you're connected to **Polygon Network**
   - Have some **MATIC** for gas fees
   - Have **USDC** for trading

## 💡 Usage Examples

### Example 1: Analyze a Market
```python
from scripts.fetch_custom_market import fetch_market_data

url = "https://polymarket.com/event/your-event"
data = fetch_market_data(url)
print(f"Found {len(data['markets'])} markets")
```

### Example 2: Check Your Balance
```python
from src.polymarket.balance import check_wallet_balance

balance = check_wallet_balance()
print(f"USDC: {balance['usdc_balance']:.2f}")
print(f"MATIC: {balance['matic_balance']:.4f}")
```

### Example 3: Automated Trading
```python
from scripts.automated_trading import AutomatedTrader

trader = AutomatedTrader()
market_data = trader.analyze_market("https://polymarket.com/event/...")
# Interactive trading follows...
```

## 🔍 Troubleshooting

### Common Issues

#### "Market not found" Error
- **Cause**: Incorrect token ID or expired market
- **Solution**: Use fresh market URLs and verify the market is still active

#### "Insufficient funds" Error
- **Cause**: Not enough USDC or MATIC in wallet
- **Solution**: Add funds to your wallet on Polygon network

#### "Connection failed" Error
- **Cause**: Network issues or incorrect wallet configuration
- **Solution**: Check your `.env` file and internet connection

#### Position Not Showing on Polymarket.com
- **Cause**: Blockchain delay or browser cache
- **Solution**: Wait 5-15 minutes and refresh your browser

### Debug Steps

1. **Check Wallet Balance**:
   ```bash
   python -m src.polymarket.balance.wallet
   ```

2. **Verify Wallet Configuration**:
   ```bash
   python tools/setup_wallet.py
   ```

3. **Check Recent Transactions**:
   ```bash
   python tools/check_transactions.py
   ```

4. **Monitor Positions**:
   ```bash
   python scripts/check_positions.py
   ```

## 📚 API Documentation

### Core Modules

- **`src.polymarket.api_client`**: Market data fetching
- **`src.polymarket.bidding`**: Order execution
- **`src.polymarket.balance`**: Wallet balance management
- **`src.polymarket.my_positions`**: Position tracking

### Trading Functions

- **Market Orders**: Immediate execution at market price
- **Limit Orders**: Execute at specific price levels
- **Position Management**: Track and manage existing positions

## 🛡️ Security Best Practices

1. **Private Key Security**:
   - Never share your private key
   - Use environment variables, not hardcoded keys
   - Consider using a dedicated trading wallet

2. **Risk Management**:
   - Start with small amounts
   - Set stop-loss limits
   - Diversify across multiple markets

3. **Network Security**:
   - Use secure internet connections
   - Keep your software updated
   - Monitor for suspicious activity

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is for educational and personal use. Please comply with Polymarket's Terms of Service.

## 🆘 Support

If you encounter issues:

1. Check the troubleshooting section above
2. Review your wallet configuration
3. Verify your network connection
4. Check Polymarket's status page

## 🔗 Useful Links

- [Polymarket](https://polymarket.com/)
- [Polygon Network](https://polygon.technology/)
- [MetaMask](https://metamask.io/)
- [PolygonScan](https://polygonscan.com/)

---

**⚠️ Disclaimer**: This software is for educational purposes. Trading involves risk. Only trade with funds you can afford to lose.
