# 🛠️ Setup Guide

This guide will walk you through setting up the Polymarket Automated Trading Bot from scratch.

## Prerequisites

- Python 3.8 or higher
- MetaMask wallet with Polygon network configured
- Some MATIC tokens for gas fees
- USDC tokens for trading

## Step-by-Step Setup

### 1. Install Python Dependencies

```bash
cd polymarket_algo
pip install -r requirements.txt
```

### 2. Configure Your Wallet

#### Option A: Use the Setup Tool (Recommended)
```bash
python tools/setup_wallet.py
```

#### Option B: Manual Setup
Create a `.env` file in the project root:

```env
WALLET_PRIVATE_KEY=0x72d2767667ec0671eb0f6d007d5ddead815ad4c9763d59a7b653eaabb93ca159
WALLET_ADDRESS=0xaE534c7579Eb9E1392bec11aF6642A43AC40f681
```

### 3. Get Your MetaMask Information

#### Export Private Key:
1. Open MetaMask extension
2. Click on your account name
3. Go to "Account Details"
4. Click "Export Private Key"
5. Enter your MetaMask password
6. Copy the private key (starts with 0x)

#### Get Wallet Address:
1. Your wallet address is shown at the top of MetaMask
2. Click to copy it (starts with 0x)

### 4. Configure Polygon Network

Make sure MetaMask is connected to Polygon:

1. **Network Name**: Polygon Mainnet
2. **RPC URL**: https://polygon-rpc.com
3. **Chain ID**: 137
4. **Currency Symbol**: MATIC
5. **Block Explorer**: https://polygonscan.com

### 5. Fund Your Wallet

You need two types of tokens:

#### MATIC (for gas fees):
- Get MATIC from exchanges like Binance, Coinbase
- Bridge from Ethereum using Polygon Bridge
- Minimum recommended: 5 MATIC

#### USDC (for trading):
- Get USDC on Polygon network
- Bridge from Ethereum or other chains
- Start with small amounts for testing

### 6. Test Your Setup

#### Check Wallet Balance:
```bash
python -m src.polymarket.balance.wallet
```

Expected output:
```
Wallet: 0xaE534c7579Eb9E1392bec11aF6642A43AC40f681
MATIC Balance: 2.4808 MATIC
USDC Balance: 4.49 USDC
```

#### Test Market Analysis:
```bash
python scripts/fetch_custom_market.py "https://polymarket.com/event/elon-musk-of-tweets-june-6-13"
```

### 7. Run Your First Trade

```bash
python scripts/automated_trading.py
```

Follow the prompts to:
1. Enter a Polymarket event URL
2. Choose a market option
3. Select buy or sell
4. Enter the amount
5. Confirm the trade

## Troubleshooting Setup Issues

### "Module not found" errors
```bash
# Make sure you're in the right directory
cd polymarket_algo

# Reinstall dependencies
pip install -r requirements.txt
```

### "Private key not found" errors
```bash
# Check your .env file exists
ls -la .env

# Verify the content
cat .env
```

### "Connection failed" errors
```bash
# Test your internet connection
ping google.com

# Check Polymarket status
curl -I https://polymarket.com
```

### "Insufficient funds" errors
- Check your MATIC balance for gas fees
- Ensure you have USDC for trading
- Verify you're on Polygon network

## Security Checklist

- [ ] `.env` file is in `.gitignore`
- [ ] Private key is never shared
- [ ] Using a dedicated trading wallet
- [ ] Regular backup of wallet seed phrase
- [ ] Monitoring for suspicious activity

## Next Steps

Once setup is complete:

1. **Start Small**: Begin with small trade amounts
2. **Monitor Positions**: Use `python scripts/check_positions.py`
3. **Track Performance**: Review your trades regularly
4. **Learn Markets**: Study different Polymarket events
5. **Risk Management**: Never trade more than you can afford to lose

## Getting Help

If you encounter issues:

1. Check the main README troubleshooting section
2. Verify your wallet configuration
3. Test with small amounts first
4. Check Polymarket's official documentation 