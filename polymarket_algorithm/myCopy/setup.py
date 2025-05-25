#!/usr/bin/env python3
"""
Setup script for the Elon Musk Tweet Prediction System
"""

import os
import sys
import subprocess

def install_requirements():
    """Install required packages"""
    print("📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing requirements: {e}")
        return False

def check_constants():
    """Check if constants.py has been configured"""
    print("\n🔧 Checking configuration...")
    
    constants_path = os.path.join("src", "constants.py")
    if not os.path.exists(constants_path):
        print("❌ constants.py not found!")
        return False
    
    with open(constants_path, 'r') as f:
        content = f.read()
    
    if 'your_apify_token_here' in content or 'APIFY_TOKEN = ""' in content:
        print("⚠️  WARNING: Please configure your Apify API token in src/constants.py")
        print("   Edit the APIFY_TOKEN variable with your actual token")
        return False
    
    print("✅ Configuration looks good!")
    return True

def create_data_directory():
    """Create data directory if it doesn't exist"""
    print("\n📁 Setting up data directory...")
    
    data_dir = os.path.join("src", "data")
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        print(f"✅ Created data directory: {data_dir}")
    else:
        print(f"✅ Data directory already exists: {data_dir}")
    
    return True

def run_test():
    """Run a simple test to verify the system works"""
    print("\n🧪 Running system test...")
    
    try:
        # Test import of main modules
        sys.path.insert(0, os.path.abspath('.'))
        
        from src.algos.elon_tweet_predictor.pattern_analyzer import TweetPatternAnalyzer
        from src.algos.elon_tweet_predictor.data_loader import TweetDataLoader
        from src.apify.models.tweet_getter import TweetGetter
        
        print("✅ All core modules imported successfully!")
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("   Some dependencies might be missing")
        return False

def main():
    """Main setup function"""
    print("🚀 Elon Musk Tweet Prediction System Setup")
    print("=" * 50)
    
    # Change to script directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    success = True
    
    # Install requirements
    if not install_requirements():
        success = False
    
    # Create data directory
    if not create_data_directory():
        success = False
    
    # Check configuration
    config_ok = check_constants()
    
    # Run test
    if success and config_ok:
        if not run_test():
            success = False
    
    print("\n" + "=" * 50)
    
    if success and config_ok:
        print("🎉 Setup completed successfully!")
        print("\n📚 Next steps:")
        print("1. Configure your Apify API token in src/constants.py")
        print("2. Fetch some tweets: python -m src.apify.get_elon_tweets --max-tweets 50")
        print("3. Reformat data: python src/formating_tweet_data/fixDates.py")
        print("4. Make predictions: python -m src.algos.elon_tweet_predictor.main")
        print("\n📖 See README.md for detailed instructions")
        
    elif success and not config_ok:
        print("⚠️  Setup completed but configuration needed!")
        print("\n📚 Next steps:")
        print("1. ⚠️  IMPORTANT: Configure your Apify API token in src/constants.py")
        print("2. Run this setup script again to verify")
        
    else:
        print("❌ Setup encountered errors!")
        print("   Please check the error messages above and try again")
        print("   You may need to install dependencies manually:")
        print("   pip install -r requirements.txt")

if __name__ == "__main__":
    main() 