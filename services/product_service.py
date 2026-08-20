import requests
from bs4 import BeautifulSoup
import time
import random
from utils.logger import logger

class ProductService:
    def __init__(self):
        self.cache = {}
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0'
        ]

    def search_products(self, query: str, budget: float = None):
        # Простая эмуляция поиска (заглушка для примера, можно расширить)
        # В реальном проекте здесь будет логика парсинга DNS/Ozon и т.д.
        logger.info(f"Searching for: {query}, budget: {budget}")
        
        # Эмуляция задержки и ответа
        time.sleep(1) 
        
        results = [
            {"name": f"{query} Model X", "price": 15000, "url": "https://example.com/1", "shop": "DNS"},
            {"name": f"{query} Pro Version", "price": 25000, "url": "https://example.com/2", "shop": "Ozon"},
            {"name": f"{query} Lite", "price": 9900, "url": "https://example.com/3", "shop": "M.Video"}
        ]
        
        if budget:
            results = [r for r in results if r["price"] <= budget]
            
        return results

product_service = ProductService()
