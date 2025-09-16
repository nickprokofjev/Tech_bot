"""
Simple test script to verify our bot components
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test that we can import our modules"""
    try:
        import requests
        print("✓ requests imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import requests: {e}")
        return False
    
    try:
        from marketplace_api import find_best_deals
        print("✓ marketplace_api imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import marketplace_api: {e}")
        return False
    
    try:
        import config
        print("✓ config imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import config: {e}")
        return False
    
    return True

def test_functionality():
    """Test basic functionality"""
    try:
        # Test the find_best_deals function
        test_products = [
            {
                'name': 'Test Product 1',
                'price': '10000 ₽',
                'discount': '15%',
                'rating': '4.5',
                'reviews': '100'
            },
            {
                'name': 'Test Product 2',
                'price': '12000 ₽',
                'discount': '20%',
                'rating': '4.2',
                'reviews': '150'
            }
        ]
        
        from marketplace_api import find_best_deals
        best_deals = find_best_deals(test_products)
        print(f"✓ find_best_deals works, found {len(best_deals)} deals")
        return True
        
    except Exception as e:
        print(f"✗ Error testing functionality: {e}")
        return False

if __name__ == "__main__":
    print("Testing HiTech Bot components...")
    print()
    
    if test_imports():
        print()
        if test_functionality():
            print()
            print("🎉 All tests passed! Your bot is ready to go.")
            print()
            print("Next steps:")
            print("1. Set your TELEGRAM_BOT_TOKEN in the .env file")
            print("2. Run the bot with: python bot.py")
        else:
            print("❌ Functionality tests failed")
    else:
        print("❌ Import tests failed")