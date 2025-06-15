#!/usr/bin/env python3
"""
Script to check recent transactions to find the missing dollar
"""

import requests
import sys
import os
from dotenv import load_dotenv

# Add the parent directory to the path so we can import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def check_recent_transactions(wallet_address):
    """Check recent transactions on Polygon network"""
    
    # Polygon API endpoint
    api_url = f"https://api.polygonscan.com/api"
    
    params = {
        "module": "account",
        "action": "txlist",
        "address": wallet_address,
        "startblock": 0,
        "endblock": 99999999,
        "page": 1,
        "offset": 10,  # Last 10 transactions
        "sort": "desc",
        "apikey": "YourApiKeyToken"  # You can get a free API key from polygonscan.com
    }
    
    try:
        response = requests.get(api_url, params=params, timeout=10)
        if response.status_code == 200:
            data = response.json()
            transactions = data.get("result", [])
            
            print(f"Recent transactions for {wallet_address}:")
            print("=" * 80)
            
            for i, tx in enumerate(transactions, 1):
                print(f"\n{i}. Transaction Hash: {tx.get('hash', 'Unknown')}")
                print(f"   Block: {tx.get('blockNumber', 'Unknown')}")
                print(f"   From: {tx.get('from', 'Unknown')}")
                print(f"   To: {tx.get('to', 'Unknown')}")
                print(f"   Value: {float(tx.get('value', 0)) / 1e18:.6f} MATIC")
                print(f"   Gas Used: {tx.get('gasUsed', 'Unknown')}")
                print(f"   Status: {'Success' if tx.get('txreceipt_status') == '1' else 'Failed'}")
                print(f"   Timestamp: {tx.get('timeStamp', 'Unknown')}")
        else:
            print(f"Error fetching transactions: {response.status_code}")
            
    except Exception as e:
        print(f"Error: {e}")

def main():
    load_dotenv()
    wallet_address = "0xaE534c7579Eb9E1392bec11aF6642A43AC40f681"
    
    print("Checking recent transactions to find your missing $1...")
    check_recent_transactions(wallet_address)
    
    print("\n" + "=" * 80)
    print("RECOMMENDATIONS:")
    print("=" * 80)
    print("1. Check https://polygonscan.com/address/" + wallet_address)
    print("2. Look for any failed transactions in the last hour")
    print("3. If you see a failed transaction, the gas fee was charged but trade didn't execute")
    print("4. Your $1 USDC might be in a pending state - wait 10-15 minutes")
    print("5. If still missing, check your Polymarket account directly")

if __name__ == "__main__":
    main() 