"""
Script to initialize and test the HiTech Bot
"""

import os
import sys
import logging

# Load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("python-dotenv not installed, will use system environment variables")

def check_dependencies():
    """Check if all required dependencies are installed"""
    required_packages = [
        'telegram',
        'requests',
        'bs4',
        'lxml'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"Missing packages: {', '.join(missing_packages)}")
        print("Please install them using: pip install -r requirements.txt")
        return False
    
    return True

def check_environment():
    """Check if required environment variables are set"""
    bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
    
    if not bot_token or bot_token == 'your_telegram_bot_token_here':
        print("TELEGRAM_BOT_TOKEN is not set in .env file")
        print("Please create a bot with @BotFather and add your token to .env")
        return False
    
    return True

def test_marketplace_apis():
    """Test marketplace API integrations"""
    try:
        from marketplace_api import get_all_marketplace_results, find_best_deals
        
        # Test with a simple query
        print("Testing marketplace APIs...")
        results = get_all_marketplace_results("микроволновка")
        print(f"Found {len(results)} results")
        
        if results:
            best_deals = find_best_deals(results)
            print(f"Found {len(best_deals)} best deals")
            print("Marketplace APIs are working correctly!")
            return True
        else:
            print("No results found, but APIs are accessible")
            return True
            
    except Exception as e:
        print(f"Error testing marketplace APIs: {e}")
        return False

def main():
    """Main initialization function"""
    print("Initializing HiTech Bot...")
    
    # Set up logging
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
    
    # Check dependencies
    print("Checking dependencies...")
    if not check_dependencies():
        sys.exit(1)
    
    # Check environment
    print("Checking environment...")
    if not check_environment():
        sys.exit(1)
    
    # Test marketplace APIs
    print("Testing marketplace integrations...")
    if not test_marketplace_apis():
        sys.exit(1)
    
    print("\n✅ Initialization successful!")
    print("\nTo start the bot, run:")
    print("  python bot.py")
    
    print("\nMake sure you have:")
    print("  1. Set your TELEGRAM_BOT_TOKEN in .env")
    print("  2. Installed all dependencies with: pip install -r requirements.txt")

if __name__ == "__main__":
    main()