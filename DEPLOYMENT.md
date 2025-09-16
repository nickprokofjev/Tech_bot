# HiTech Bot Deployment Guide

## Project Overview

This is a Telegram bot that helps Russian users find the best deals on electronics by comparing prices across major Russian marketplaces like Ozon, Wildberries, and Yandex.Market.

## Project Structure

```
HiTech_bot/
├── bot.py              # Main Telegram bot implementation
├── marketplace_api.py  # Marketplace integration modules
├── config.py           # Configuration settings
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (contains your Telegram bot token)
├── README.md          # Project documentation
├── init_bot.py        # Initialization script
├── simple_test.py     # Simple test script
├── test_bot.py        # Unit tests
└── DEPLOYMENT.md      # This file
```

## How to Deploy the Bot

### 1. Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### 2. Installation Steps

1. **Clone or download the project files** to your local machine

2. **Install required dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Create a Telegram bot**:

   - Open Telegram and search for [@BotFather](https://t.me/BotFather)
   - Start a chat with BotFather
   - Send `/newbot` command
   - Follow the instructions to create a new bot
   - Copy the provided token

4. **Configure your bot token**:
   - Open the `.env` file
   - Replace `your_telegram_bot_token_here` with your actual bot token
   - Save the file

### 3. Running the Bot

```bash
python bot.py
```

### 4. Using the Bot

1. Open Telegram
2. Search for your bot by its username
3. Start a conversation with the bot
4. Follow the prompts to search for electronics

## Features

- Russian language interface
- Product search across multiple categories
- Price comparison from major Russian marketplaces
- Best deal recommendations based on discounts and ratings
- Interactive conversation flow

## Supported Product Categories

- Микроволновка (Microwave)
- Стиральная машина (Washing machine)
- Телефон (Phone)
- Посудомоечная машина (Dishwasher)
- Другое (Other)

## Technical Implementation

The bot uses:

- python-telegram-bot library for Telegram integration
- Custom modules for marketplace API integrations
- Conversation handlers for interactive user experience
- Environment variables for configuration

## Future Improvements

1. **Real API integrations**: Connect to actual marketplace APIs instead of mock data
2. **Database integration**: Store user preferences and search history
3. **Advanced filtering**: Add more detailed search filters
4. **Price tracking**: Implement price change notifications
5. **Enhanced recommendations**: Add machine learning for better product recommendations

## Troubleshooting

### Common Issues

1. **Module not found errors**:

   - Make sure you've installed all dependencies with `pip install -r requirements.txt`
   - Check that you're using the correct Python environment

2. **Bot not responding**:

   - Verify your bot token is correct in the `.env` file
   - Check that the bot is running without errors
   - Ensure your bot has been started in Telegram with the `/start` command

3. **Import errors**:
   - Make sure all Python files are in the same directory
   - Check that you have read permissions for all files

### Testing Components

You can test individual components using the provided test scripts:

```bash
python simple_test.py
python test_bot.py
```

## License

This project is licensed under the MIT License.

## Support

For issues with deployment or customization, please refer to the documentation or contact the developer.
