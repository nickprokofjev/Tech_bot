import logging
import os
import pytz
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, ConversationHandler
from marketplace_api import get_all_marketplace_results, find_best_deals
from config import PRODUCT_CATEGORIES_HIERARCHICAL
from dotenv import load_dotenv
from typing import List, Dict

# Load environment variables
load_dotenv()

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO
)

logger = logging.getLogger(__name__)

# States for conversation
CHOOSING_CATEGORY, CHOOSING_SUBCATEGORY, TYPING_REPLY, SELECTING_BUDGET, SELECTING_BRAND, SELECTING_ACTION = range(6)

# Generate reply keyboard options from hierarchical categories
category_keyboard = []
for category in PRODUCT_CATEGORIES_HIERARCHICAL.keys():
    category_keyboard.append([category])
category_keyboard.append(['Другое'])
category_keyboard.append(['Готово'])

category_markup = ReplyKeyboardMarkup(category_keyboard, one_time_keyboard=True)

# Reply keyboard for follow-up actions
follow_up_keyboard = [
    ['Поискать что-то еще'],
    ['Уточнить параметры поиска'],
    ['Завершить']
]
follow_up_markup = ReplyKeyboardMarkup(follow_up_keyboard, one_time_keyboard=True)

# Reply keyboard for budget selection
def get_budget_keyboard(category: str) -> ReplyKeyboardMarkup:
    """Generate budget keyboard based on category"""
    # Define budget ranges for different categories (in RUB)
    budget_ranges = {
        "Кухонная техника": [
            "0 - 5 000 ₽",
            "5 000 - 10 000 ₽",
            "10 000 - 20 000 ₽",
            "20 000 - 40 000 ₽",
            "40 000+ ₽"
        ],
        "Компьютеры и оргтехника": [
            "0 - 10 000 ₽",
            "10 000 - 25 000 ₽",
            "25 000 - 50 000 ₽",
            "50 000 - 100 000 ₽",
            "100 000+ ₽"
        ],
        "Телефоны и связь": [
            "0 - 5 000 ₽",
            "5 000 - 15 000 ₽",
            "15 000 - 30 000 ₽",
            "30 000 - 60 000 ₽",
            "60 000+ ₽"
        ],
        "Бытовая техника": [
            "0 - 10 000 ₽",
            "10 000 - 20 000 ₽",
            "20 000 - 40 000 ₽",
            "40 000 - 80 000 ₽",
            "80 000+ ₽"
        ],
        "ТВ и видео": [
            "0 - 10 000 ₽",
            "10 000 - 25 000 ₽",
            "25 000 - 50 000 ₽",
            "50 000 - 100 000 ₽",
            "100 000+ ₽"
        ],
        "Аудио": [
            "0 - 3 000 ₽",
            "3 000 - 7 000 ₽",
            "7 000 - 15 000 ₽",
            "15 000 - 30 000 ₽",
            "30 000+ ₽"
        ]
    }
    
    # Default budget ranges if category not found
    default_ranges = [
        "0 - 5 000 ₽",
        "5 000 - 15 000 ₽",
        "15 000 - 30 000 ₽",
        "30 000 - 60 000 ₽",
        "60 000+ ₽"
    ]
    
    ranges = budget_ranges.get(category, default_ranges)
    keyboard = [[range_option] for range_option in ranges]
    keyboard.append(['Без ограничений'])
    return ReplyKeyboardMarkup(keyboard, one_time_keyboard=True)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Send a message when the command /start is issued."""
    if update.message is not None and update.message.from_user is not None:
        logger.info("User started the bot: %s", update.message.from_user.first_name)
        await update.message.reply_text(
            'Привет! 👋 Я помогу вам найти лучшие предложения на технику!\n\n'
            'Выберите категорию товара или нажмите "Другое", если ищете что-то другое:',
            reply_markup=category_markup,
        )
    return CHOOSING_CATEGORY


async def category_selected(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle category selection."""
    if update.message is None or update.message.from_user is None or update.message.text is None:
        return CHOOSING_CATEGORY
        
    user = update.message.from_user
    category = update.message.text
    logger.info("User %s selected category: %s", user.first_name, category)
    
    # Ensure context.user_data is not None before accessing it
    if context.user_data is not None:
        context.user_data['category'] = category
    else:
        # Fallback if user_data is None
        context.user_data = {'category': category}
    
    # If "Другое" or "Готово" selected, handle accordingly
    if category == 'Другое':
        await update.message.reply_text(
            'Пожалуйста, опишите, что вы хотите приобрести?'
        )
        return TYPING_REPLY
    elif category == 'Готово':
        return await done(update, context)
    
    # Show subcategories for the selected category
    subcategories = PRODUCT_CATEGORIES_HIERARCHICAL.get(category, [])
    if subcategories:
        subcategory_keyboard = []
        for i in range(0, len(subcategories), 2):
            row = subcategories[i:i+2]
            subcategory_keyboard.append(row)
        subcategory_keyboard.append(['Назад'])
        
        subcategory_markup = ReplyKeyboardMarkup(subcategory_keyboard, one_time_keyboard=True)
        
        await update.message.reply_text(
            f'Вы выбрали категорию "{category}".\n\n'
            'Теперь выберите подкатегорию товара:',
            reply_markup=subcategory_markup,
        )
        return CHOOSING_SUBCATEGORY
    else:
        # Instead of asking for detailed description, show 5 product options immediately
        return await show_product_options(update, context, category)


async def subcategory_selected(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle subcategory selection."""
    if update.message is None or update.message.from_user is None or update.message.text is None:
        return CHOOSING_SUBCATEGORY
        
    user = update.message.from_user
    subcategory = update.message.text
    
    # Handle "Назад" button
    if subcategory == 'Назад':
        await update.message.reply_text(
            'Выберите категорию товара или нажмите "Другое", если ищете что-то другое:',
            reply_markup=category_markup,
        )
        return CHOOSING_CATEGORY
    
    logger.info("User %s selected subcategory: %s", user.first_name, subcategory)
    
    # Store subcategory in user data
    if context.user_data is not None:
        context.user_data['subcategory'] = subcategory
    else:
        context.user_data = {'subcategory': subcategory}
    
    # Ask for budget constraints immediately after subcategory selection
    category = context.user_data.get('category', 'Не указано')
    budget_keyboard = get_budget_keyboard(category)
    await update.message.reply_text(
        f'Вы выбрали "{subcategory}".\n\n'
        'Уточните, пожалуйста, ваш бюджет:',
        reply_markup=budget_keyboard
    )
    
    return SELECTING_BUDGET


async def custom_product(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle custom product request."""
    if update.message is None or update.message.from_user is None:
        return CHOOSING_CATEGORY
        
    user = update.message.from_user
    logger.info("User %s wants to specify custom product", user.first_name)
    
    await update.message.reply_text(
        'Пожалуйста, опишите, что вы хотите приобрести?'
    )
    
    return TYPING_REPLY


async def budget_selected(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle budget selection."""
    if update.message is None or update.message.from_user is None or update.message.text is None:
        return CHOOSING_CATEGORY
        
    user = update.message.from_user
    budget = update.message.text
    
    # Store budget in user data
    if context.user_data is not None:
        context.user_data['budget'] = budget
    else:
        context.user_data = {'budget': budget}
    
    # Safely access context.user_data
    category = context.user_data.get('category', 'Не указано')
    subcategory = context.user_data.get('subcategory', 'Не указано')
    budget = context.user_data.get('budget', 'Без ограничений')
    
    logger.info("User %s selected budget: %s", user.first_name, budget)
    
    # Instead of asking for detailed description, show 5 product options immediately
    return await show_product_options(update, context, subcategory, budget)


async def show_product_options(update: Update, context: ContextTypes.DEFAULT_TYPE, category: str, budget: str = 'Без ограничений') -> int:
    """Show 5 product options for the selected category/budget."""
    # Search for products
    search_query = category
    search_results = get_all_marketplace_results(search_query, category)
    
    # Filter by budget if specified
    if budget != 'Без ограничений':
        search_results = filter_by_budget(search_results, budget)
    
    if search_results:
        # Show top 5 products in the budget range
        top_products = search_results[:5]
        
        # Store top products for brand selection
        if context.user_data is not None:
            context.user_data['top_products'] = top_products
            context.user_data['search_results'] = search_results
        else:
            context.user_data = {
                'top_products': top_products,
                'search_results': search_results
            }
        
        response = "Вот несколько вариантов:\n\n"
        brands = set()
        
        for i, product in enumerate(top_products, 1):
            name = product.get('name', 'Название не указано')
            brand = product.get('brand', 'Бренд не указан')
            price = product.get('price', 'Цена не указана')
            store = product.get('store', 'Магазин не указан')
            link = product.get('link', '#')
            
            # Add brand to the set of brands
            if brand != 'Бренд не указан':
                brands.add(brand)
            
            response += f"{i}. {brand} {name}\n"
            response += f"   Цена: {price}\n"
            response += f"   Магазин: {store}\n"
            response += f"   Ссылка: {link}\n\n"
        
        # Store brands for selection
        if context.user_data is not None:
            context.user_data['brands'] = list(brands)
        else:
            context.user_data = {'brands': list(brands)}
        
        response += "Какая марка вас интересует?"
        
        # Create brand keyboard
        brand_keyboard = []
        for i in range(0, len(list(brands)), 2):
            row = list(brands)[i:i+2]
            brand_keyboard.append(row)
        brand_keyboard.append(['Любая марка'])
        
        brand_markup = ReplyKeyboardMarkup(brand_keyboard, one_time_keyboard=True)
        
        if update.message is not None:
            await update.message.reply_text(response, reply_markup=brand_markup)
        return SELECTING_ACTION
    else:
        if update.message is not None:
            await update.message.reply_text(
                'К сожалению, я не нашел подходящих предложений. '
                'Попробуйте изменить параметры поиска или обратитесь позже.\n\n'
                'Чтобы начать заново, отправьте команду /start'
            )
            
            await update.message.reply_text(
                'Что дальше?',
                reply_markup=follow_up_markup
            )
        
        return CHOOSING_CATEGORY


async def received_product_details(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle received product details."""
    if update.message is None or update.message.from_user is None or update.message.text is None:
        return CHOOSING_CATEGORY
        
    user = update.message.from_user
    details = update.message.text
    
    # Safely access context.user_data
    category = 'Не указано'
    subcategory = 'Не указано'
    budget = 'Без ограничений'
    if context.user_data is not None:
        category = context.user_data.get('category', 'Не указано')
        subcategory = context.user_data.get('subcategory', 'Не указано')
        budget = context.user_data.get('budget', 'Без ограничений')
    
    logger.info("User %s provided details for %s -> %s: %s", user.first_name, category, subcategory, details)
    
    # Store details in user data
    if context.user_data is not None:
        context.user_data['details'] = details
    else:
        context.user_data = {'details': details}
    
    # Combine product and details for search
    search_query = f"{subcategory if subcategory != 'Не указано' else category} {details}".strip()
    
    if update.message is not None:
        await update.message.reply_text(
            f'Спасибо за информацию!\n\n'
            f'Категория: {category}\n'
            f'Подкатегория: {subcategory}\n'
            f'Описание: {details}\n'
            f'Бюджет: {budget}\n\n'
            'Ищу лучшие предложения для вас... 🔍'
        )
    
    # Search for products
    search_results = get_all_marketplace_results(search_query, subcategory if subcategory != 'Не указано' else category)
    
    # Filter by budget if specified
    if budget != 'Без ограничений':
        search_results = filter_by_budget(search_results, budget)
    
    if search_results:
        # Show top 5 products in the budget range
        top_products = search_results[:5]
        
        # Store top products for brand selection
        if context.user_data is not None:
            context.user_data['top_products'] = top_products
            context.user_data['search_results'] = search_results
        else:
            context.user_data = {
                'top_products': top_products,
                'search_results': search_results
            }
        
        response = "Вот несколько вариантов в выбранном бюджете:\n\n"
        brands = set()
        
        for i, product in enumerate(top_products, 1):
            name = product.get('name', 'Название не указано')
            brand = product.get('brand', 'Бренд не указан')
            price = product.get('price', 'Цена не указана')
            store = product.get('store', 'Магазин не указан')
            link = product.get('link', '#')
            
            # Add brand to the set of brands
            if brand != 'Бренд не указан':
                brands.add(brand)
            
            response += f"{i}. {brand} {name}\n"
            response += f"   Цена: {price}\n"
            response += f"   Магазин: {store}\n"
            response += f"   Ссылка: {link}\n\n"
        
        # Store brands for selection
        if context.user_data is not None:
            context.user_data['brands'] = list(brands)
        else:
            context.user_data = {'brands': list(brands)}
        
        response += "Какая марка вас интересует?"
        
        # Create brand keyboard
        brand_keyboard = []
        for i in range(0, len(list(brands)), 2):
            row = list(brands)[i:i+2]
            brand_keyboard.append(row)
        brand_keyboard.append(['Любая марка'])
        
        brand_markup = ReplyKeyboardMarkup(brand_keyboard, one_time_keyboard=True)
        
        if update.message is not None:
            await update.message.reply_text(response, reply_markup=brand_markup)
        return SELECTING_BRAND
    else:
        if update.message is not None:
            await update.message.reply_text(
                'К сожалению, я не нашел подходящих предложений. '
                'Попробуйте изменить параметры поиска или обратитесь позже.\n\n'
                'Чтобы начать заново, отправьте команду /start'
            )
            
            await update.message.reply_text(
                'Что дальше?',
                reply_markup=follow_up_markup
            )
        
        return CHOOSING_CATEGORY


async def brand_selected(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle brand selection."""
    if update.message is None or update.message.from_user is None or update.message.text is None:
        return CHOOSING_CATEGORY
        
    user = update.message.from_user
    brand = update.message.text
    
    # Store brand in user data
    if context.user_data is not None:
        context.user_data['selected_brand'] = brand
    else:
        context.user_data = {'selected_brand': brand}
    
    logger.info("User %s selected brand: %s", user.first_name, brand)
    
    # Get the search results
    search_results = context.user_data.get('search_results', [])
    
    # Filter products by selected brand if not "Любая марка"
    if brand != 'Любая марка':
        filtered_results = [
            product for product in search_results 
            if product.get('brand', '').lower() == brand.lower()
        ]
    else:
        filtered_results = search_results
    
    if filtered_results:
        # Find best deals
        best_deals = find_best_deals(filtered_results)
        response = format_search_results(best_deals)
        await update.message.reply_text(response)
    else:
        await update.message.reply_text(
            'К сожалению, я не нашел подходящих предложений для выбранной марки. '
            'Показываю все доступные варианты.'
        )
        
        # Show all results if brand filtering yielded no results
        best_deals = find_best_deals(search_results)
        response = format_search_results(best_deals)
        await update.message.reply_text(response)
    
    await update.message.reply_text(
        'Что дальше?',
        reply_markup=follow_up_markup
    )
    
    return CHOOSING_CATEGORY

async def brand_selected_after_options(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle brand selection after showing product options."""
    if update.message is None or update.message.from_user is None or update.message.text is None:
        return CHOOSING_CATEGORY
        
    user = update.message.from_user
    brand = update.message.text
    
    # Store brand in user data
    if context.user_data is not None:
        context.user_data['selected_brand'] = brand
    else:
        context.user_data = {'selected_brand': brand}
    
    logger.info("User %s selected brand: %s", user.first_name, brand)
    
    # Get the search results
    search_results = context.user_data.get('search_results', [])
    
    # Filter products by selected brand if not "Любая марка"
    if brand != 'Любая марка':
        filtered_results = [
            product for product in search_results 
            if product.get('brand', '').lower() == brand.lower()
        ]
    else:
        filtered_results = search_results
    
    if filtered_results:
        # Find best deals
        best_deals = find_best_deals(filtered_results)
        response = format_search_results(best_deals)
        await update.message.reply_text(response)
    else:
        await update.message.reply_text(
            'К сожалению, я не нашел подходящих предложений для выбранной марки. '
            'Показываю все доступные варианты.'
        )
        
        # Show all results if brand filtering yielded no results
        best_deals = find_best_deals(search_results)
        response = format_search_results(best_deals)
        await update.message.reply_text(response)
    
    await update.message.reply_text(
        'Что дальше?',
        reply_markup=follow_up_markup
    )
    
    return CHOOSING_CATEGORY


def filter_by_budget(products: List[Dict], budget_range: str) -> List[Dict]:
    """Filter products by budget range."""
    if not products or budget_range == 'Без ограничений':
        return products
    
    # Parse budget range
    try:
        # Remove currency symbol and spaces
        budget_text = budget_range.replace('₽', '').replace(' ', '')
        
        if '+' in budget_text:
            # Handle "X+" ranges like "40 000+ ₽"
            min_price = float(budget_text.replace('+', ''))
            filtered_products = []
            for product in products:
                try:
                    price_text = product.get('price', '0').replace('₽', '').replace(' ', '')
                    price = float(price_text)
                    if price >= min_price:
                        filtered_products.append(product)
                except ValueError:
                    # If we can't parse the price, include the product
                    filtered_products.append(product)
            return filtered_products
        else:
            # Handle "X - Y" ranges
            parts = budget_text.split('-')
            if len(parts) == 2:
                min_price = float(parts[0])
                max_price = float(parts[1])
                filtered_products = []
                for product in products:
                    try:
                        price_text = product.get('price', '0').replace('₽', '').replace(' ', '')
                        price = float(price_text)
                        if min_price <= price <= max_price:
                            filtered_products.append(product)
                    except ValueError:
                        # If we can't parse the price, include the product
                        filtered_products.append(product)
                return filtered_products
    except Exception as e:
        logger.error(f"Error filtering by budget: {e}")
    
    # If parsing fails, return all products
    return products


def format_search_results(results: list) -> str:
    """Format search results for display."""
    if not results:
        return "Не найдено подходящих товаров."
    
    response = "Вот лучшие предложения, которые я нашел:\n\n"
    
    # Filter out any None values that might be in the results
    valid_results = [item for item in results if item is not None]
    
    for i, item in enumerate(valid_results[:5], 1):  # Show top 5 results
        # Add a safety check to ensure item is a dictionary
        if not isinstance(item, dict):
            continue
            
        # Ensure required keys exist before accessing them
        name = item.get('name', 'Название не указано')
        brand = item.get('brand', 'Бренд не указан')
        price = item.get('price', 'Цена не указана')
        store = item.get('store', 'Магазин не указан')
        availability = item.get('availability', 'Наличие не указано')
        link = item.get('link', '#')
        
        # Include brand in the product name
        full_name = f"{brand} {name}" if brand != 'Бренд не указан' else name
        
        response += f"{i}. {full_name}\n"
        response += f"   Цена: {price}"
        
        # Show original price and discount if available
        original_price = item.get('original_price')
        discount = item.get('discount')
        if original_price and discount:
            response += f" (обычная: {original_price}, скидка: {discount})"
        
        response += f"\n   Магазин: {store}\n"
        response += f"   Наличие: {availability}\n"
        
        # Show rating if available
        rating = item.get('rating')
        if rating:
            reviews = item.get('reviews', 0)
            response += f"   Рейтинг: {rating}⭐ ({reviews} отзывов)\n"
        
        # Always show the link
        response += f"   Ссылка: {link}\n\n"
    
    if not valid_results:
        response += "Не найдено подходящих товаров.\n"
    
    response += "Выберите понравившийся вариант или уточните параметры поиска!"
    return response


async def done(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """End the conversation."""
    if update.message is None or update.message.from_user is None:
        return ConversationHandler.END
        
    user = update.message.from_user
    logger.info("User %s ended the conversation.", user.first_name)
    
    # Send a message with clear instructions on how to restart the bot
    if update.message is not None:
        await update.message.reply_text(
            'Спасибо за использование бота! До скорой встречи! 👋\n\n'
            'Чтобы начать заново, отправьте команду /start'
        )
    
    return ConversationHandler.END


def main() -> None:
    """Run the bot."""
    # Get bot token from environment variables
    bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
    
    if not bot_token or bot_token == 'your_telegram_bot_token_here':
        logger.error("TELEGRAM_BOT_TOKEN is not set in environment variables")
        print("Please set your TELEGRAM_BOT_TOKEN in the .env file")
        return
    
    # Create the Application and pass it your bot's token.
    # Disable job queue to avoid timezone issues
    application = (
        Application.builder()
        .token(bot_token)
        .job_queue(None)
        .build()
    )
    
    # Add conversation handler with the states CHOOSING_CATEGORY, CHOOSING_SUBCATEGORY, TYPING_REPLY, SELECTING_BUDGET, SELECTING_BRAND and SELECTING_ACTION
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler('start', start)],
        states={
            CHOOSING_CATEGORY: [
                MessageHandler(
                    filters.Regex('^(Поискать что-то еще)$'),
                    start
                ),
                MessageHandler(
                    filters.Regex('^(Уточнить параметры поиска)$'),
                    custom_product
                ),
                MessageHandler(
                    filters.Regex('^(Завершить)$'),
                    done
                ),
                MessageHandler(
                    filters.TEXT & ~filters.COMMAND,
                    category_selected
                ),
            ],
            CHOOSING_SUBCATEGORY: [
                MessageHandler(
                    filters.TEXT & ~filters.COMMAND,
                    subcategory_selected
                ),
            ],
            TYPING_REPLY: [
                MessageHandler(
                    filters.TEXT & ~(filters.COMMAND | filters.Regex('^Готово$')),
                    received_product_details
                ),
            ],
            SELECTING_BUDGET: [
                MessageHandler(
                    filters.TEXT & ~filters.COMMAND,
                    budget_selected
                ),
            ],
            SELECTING_BRAND: [
                MessageHandler(
                    filters.TEXT & ~filters.COMMAND,
                    brand_selected
                ),
            ],
            SELECTING_ACTION: [
                MessageHandler(
                    filters.TEXT & ~filters.COMMAND,
                    brand_selected_after_options
                ),
            ],
        },
        fallbacks=[MessageHandler(filters.Regex('^Готово$'), done)],
    )
    
    # Add handler to application
    application.add_handler(conv_handler)
    
    # Run the bot until the user presses Ctrl-C
    print("Bot is starting...")
    application.run_polling()


if __name__ == '__main__':
    main()