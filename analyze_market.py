#!/usr/bin/env python3
"""
One-Command Market Analysis
This script runs both data collection and comprehensive analysis in one go
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and handle output"""
    print(f"\n🔄 {description}...")
    print("=" * 80)
    
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=False)
        print(f"✅ {description} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error in {description}: {e}")
        return False

def main():
    """Main function to run complete analysis"""
    
    print("🚀 POLYMARKET COMPLETE ANALYSIS")
    print("=" * 80)
    print("This script will:")
    print("1. 📊 Fetch fresh market data from Polymarket")
    print("2. 🎯 Calculate live probabilities")
    print("3. 📈 Display comprehensive analysis dashboard")
    print("=" * 80)
    
    # Step 1: Get market data
    if not run_command("python get_market_data.py", "Fetching Market Data"):
        print("❌ Failed to get market data. Exiting.")
        return
    
    # Step 2: Display comprehensive analysis
    if not run_command("python display_market_analysis.py", "Generating Analysis Dashboard"):
        print("❌ Failed to generate analysis. Exiting.")
        return
    
    print("\n" + "=" * 80)
    print("🎉 COMPLETE ANALYSIS FINISHED!")
    print("=" * 80)
    print("💡 TIP: Run this script anytime to get fresh market analysis!")
    print("📁 Market data is saved as JSON files for later reference.")
    print("=" * 80)

if __name__ == "__main__":
    main() 