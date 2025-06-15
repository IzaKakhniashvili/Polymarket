#!/usr/bin/env python3
"""
Script to set up .env file with wallet information
"""

def main():
    # Your wallet information
    private_key = "72d2767667ec0671eb0f6d007d5ddead815ad4c9763d59a7b653eaabb93ca159"
    wallet_address = "0xaE534c7579Eb9E1392bec11aF6642A43AC40f681"
    
    # Create .env file content
    env_content = f"""WALLET_PRIVATE_KEY=0x{private_key}
WALLET_ADDRESS={wallet_address}"""
    
    # Write to .env file
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("✅ Created .env file with your wallet information:")
    print(f"Wallet Address: {wallet_address}")
    print(f"Private Key: 0x{private_key}")
    print("\nYou can now run the automated trading script!")

if __name__ == "__main__":
    main() 