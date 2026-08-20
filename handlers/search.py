from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler
from services.product_service import product_service
from utils.logger import logger

async def start_search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Введите название товара для поиска:")
    return "WAITING_FOR_QUERY"

async def process_query(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.message.text
    budget = context.user_data.get("budget")
    
    await update.message.reply_text(f"🔍 Ищу '{query}'...")
    
    results = product_service.search_products(query, budget)
    
    if not results:
        await update.message.reply_text("Ничего не найдено 😔")
        return ConversationHandler.END
    
    response = f"Найдено товаров: {len(results)}\n\n"
    for item in results:
        response += f"📦 {item['name']}\n💰 {item['price']} ₽ ({item['shop']})\n🔗 {item['url']}\n\n"
    
    await update.message.reply_text(response)
    return ConversationHandler.END

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Поиск отменен.")
    return ConversationHandler.END
