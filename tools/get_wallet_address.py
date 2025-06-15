#!/usr/bin/env python3
"""
Script to derive wallet address from private key
"""

from web3 import Web3
from eth_account import Account

def get_wallet_address_from_private_key(private_key):
    """
    Derive wallet address from private key
    
    Args:
        private_key (str): Private key (with or without 0x prefix)
        
    Returns:
        str: Wallet address
    """
    # Ensure private key has 0x prefix
    if not private_key.startswith('0x'):
        private_key = f"0x{private_key}"
    
    # Create account from private key
    account = Account.from_key(private_key)
    
    return account.address

def main():
    # Your private key
    private_key = "72d2767667ec0671eb0f6d007d5ddead815ad4c9763d59a7b653eaabb93ca159"
    
    # Get wallet address
    wallet_address = get_wallet_address_from_private_key(private_key)
    
    print(f"Private Key: 0x{private_key}")
    print(f"Wallet Address: {wallet_address}")
    
    # Create .env file
    env_content = f"""WALLET_PRIVATE_KEY=0x{private_key}
WALLET_ADDRESS={wallet_address}"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print(f"\n✅ Created .env file with your wallet information")
    print("You can now run the automated trading script!")

if __name__ == "__main__":
    main() 