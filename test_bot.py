"""
Test script for the HiTech Bot components
"""

import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from marketplace_api import find_best_deals


class TestMarketplaceAPI(unittest.TestCase):
    """Test cases for marketplace API functions"""
    
    def test_find_best_deals_with_discounts(self):
        """Test finding best deals when products have discounts"""
        products = [
            {
                'name': 'Product A',
                'price': '10000 ₽',
                'discount': '15%',
                'rating': '4.5',
                'reviews': '100'
            },
            {
                'name': 'Product B',
                'price': '12000 ₽',
                'discount': '20%',
                'rating': '4.2',
                'reviews': '150'
            },
            {
                'name': 'Product C',
                'price': '8000 ₽',
                'discount': '5%',
                'rating': '4.8',
                'reviews': '200'
            }
        ]
        
        best_deals = find_best_deals(products, limit=3)
        
        # Product B should be first because it has the highest discount
        self.assertEqual(best_deals[0]['name'], 'Product B')
        self.assertEqual(len(best_deals), 3)
    
    def test_find_best_deals_without_discounts(self):
        """Test finding best deals when products don't have discounts"""
        products = [
            {
                'name': 'Product A',
                'price': '10000 ₽',
                'rating': '4.5',
                'reviews': '100'
            },
            {
                'name': 'Product B',
                'price': '12000 ₽',
                'rating': '4.2',
                'reviews': '150'
            },
            {
                'name': 'Product C',
                'price': '8000 ₽',
                'rating': '4.8',
                'reviews': '200'
            }
        ]
        
        best_deals = find_best_deals(products, limit=3)
        
        # Product C should be first because it has the highest rating
        self.assertEqual(best_deals[0]['name'], 'Product C')
        self.assertEqual(len(best_deals), 3)


if __name__ == '__main__':
    unittest.main()