"""
Configuration file for the HiTech Bot
"""

# Bot settings
BOT_NAME = "HiTech Bot"
BOT_DESCRIPTION = "Telegram bot for finding the best deals on electronics in Russian marketplaces"

# Marketplace settings - expanded to include more Russian electronics retailers
MARKETPLACES = [
    "Ozon",
    "Wildberries",
    "Yandex.Market",
    "M.Video",
    "Eldorado",
    "DNS",
    "Citilink",
    "Svyaznoy",
    "Technopark",
    "Holodilnik.ru"
]

# Supported product categories - restructured hierarchically
PRODUCT_CATEGORIES_HIERARCHICAL = {
    "Кухонная техника": [
        "Микроволновка",
        "Холодильник",
        "Посудомоечная машина",
        "Чайник",
        "Кофеварка",
        "Блендер",
        "Мультиварка",
        "Тостер",
        "Электрочайник",
        "Кухонная плита"
    ],
    "Компьютеры и оргтехника": [
        "Ноутбук",
        "Компьютер",
        "Монитор",
        "Принтер",
        "Сканер",
        "МФУ",
        "Плоттер"
    ],
    "Телефоны и связь": [
        "Телефон",
        "Смартфон",
        "Планшет",
        "Радиотелефон",
        "Домофон"
    ],
    "Бытовая техника": [
        "Стиральная машина",
        "Пылесос",
        "Утюг",
        "Швейная машинка",
        "Фен",
        "Плойка",
        "Эпилятор",
        "Весы",
        "Вентилятор"
    ],
    "ТВ и видео": [
        "Телевизор",
        "Проектор",
        "ТВ-приставка",
        "DVD-проигрыватель",
        "Видеокамера"
    ],
    "Аудио": [
        "Наушники",
        "Колонки",
        "Усилитель",
        "Ресивер",
        "Микрофон",
        "Плеер"
    ]
}

# Flattened list of all product categories for backward compatibility
PRODUCT_CATEGORIES = [
    "Микроволновка", "Холодильник", "Посудомоечная машина", "Чайник", "Кофеварка",
    "Блендер", "Мультиварка", "Тостер", "Электрочайник", "Кухонная плита",
    "Ноутбук", "Компьютер", "Монитор", "Принтер", "Сканер", "МФУ", "Плоттер",
    "Телефон", "Смартфон", "Планшет", "Радиотелефон", "Домофон",
    "Стиральная машина", "Пылесос", "Утюг", "Швейная машинка", "Фен",
    "Плойка", "Эпилятор", "Весы", "Вентилятор",
    "Телевизор", "Проектор", "ТВ-приставка", "DVD-проигрыватель", "Видеокамера",
    "Наушники", "Колонки", "Усилитель", "Ресивер", "Микрофон", "Плеер"
]

# Search settings
DEFAULT_SEARCH_LIMIT = 10
MAX_SEARCH_RESULTS = 50

# Response formatting
MAX_RESULTS_TO_SHOW = 5
PRICE_CURRENCY = "₽"

# Logging settings
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"