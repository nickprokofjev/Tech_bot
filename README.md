# HiTech Bot - Telegram Bot for Electronics Price Comparison

A Telegram bot that helps Russian users find the best deals on electronics by comparing prices across major Russian marketplaces.

## Features

- Search for electronics across major Russian marketplaces
- Price comparison and best deal recommendations
- Russian language interface
- Interactive conversation flow with hierarchical category selection
- Discount and rating information
- Support for multiple product categories organized hierarchically

## Installation

1. Clone this repository
2. Install required packages:

   ```
   pip install -r requirements.txt
   ```

3. Create a Telegram bot using [@BotFather](https://t.me/BotFather) and get your token
4. Add your Telegram bot token to the `.env` file:
   ```
   TELEGRAM_BOT_TOKEN=your_actual_bot_token_here
   ```

## Usage

Run the bot:

```
python bot.py
```

Then find your bot in Telegram and start a conversation with it.

## How It Works

1. User starts the bot and selects a product category from hierarchical options
2. User selects a subcategory or provides custom product details
3. User provides specific details about what they're looking for
4. Bot searches across multiple Russian marketplaces
5. Bot analyzes prices, discounts, and ratings
6. Bot presents the best deals to the user

## Supported Marketplaces

- Ozon
- Wildberries
- Yandex.Market
- M.Video
- Eldorado
- DNS
- Citilink
- Svyaznoy
- Technopark
- Holodilnik.ru

## Supported Product Categories

### Kitchen Appliances (Кухонная техника)

- Microwave (Микроволновка)
- Refrigerator (Холодильник)
- Dishwasher (Посудомоечная машина)
- Kettle (Чайник)
- Coffee machine (Кофеварка)
- Blender (Блендер)
- Multicooker (Мультиварка)
- Toaster (Тостер)
- Electric kettle (Электрочайник)
- Stove (Кухонная плита)

### Computers and Office Equipment (Компьютеры и оргтехника)

- Laptop (Ноутбук)
- Computer (Компьютер)
- Monitor (Монитор)
- Printer (Принтер)
- Scanner (Сканер)
- MFP (МФУ)
- Plotter (Плоттер)

### Phones and Communication (Телефоны и связь)

- Phone (Телефон)
- Smartphone (Смартфон)
- Tablet (Планшет)
- Radio phone (Радиотелефон)
- Intercom (Домофон)

### Home Appliances (Бытовая техника)

- Washing machine (Стиральная машина)
- Vacuum cleaner (Пылесос)
- Iron (Утюг)
- Sewing machine (Швейная машинка)
- Hair dryer (Фен)
- Hair straightener (Плойка)
- Epilator (Эпилятор)
- Scales (Весы)
- Fan (Вентилятор)

### TV and Video (ТВ и видео)

- TV (Телевизор)
- Projector (Проектор)
- Set-top box (ТВ-приставка)
- DVD player (DVD-проигрыватель)
- Camcorder (Видеокамера)

### Audio (Аудио)

- Headphones (Наушники)
- Speakers (Колонки)
- Amplifier (Усилитель)
- Receiver (Ресивер)
- Microphone (Микрофон)
- Player (Плеер)

## Architecture

The bot consists of:

- `bot.py`: Main Telegram bot implementation with hierarchical category navigation
- `marketplace_api.py`: Marketplace integration modules for 10+ Russian retailers
- `config.py`: Configuration with hierarchical product categories
- `requirements.txt`: Python dependencies

## Future Improvements

- Real API integrations with marketplaces
- Database for storing search history
- Advanced filtering options
- Price tracking and notifications
- More detailed product specifications
- User preferences and favorites

## License

This project is licensed under the MIT License.
