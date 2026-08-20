from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ConversationHandler, MessageHandler, filters
from config import BOT_TOKEN
from utils.logger import logger
from handlers.start import start_command, help_command
from handlers.search import start_search, process_query, cancel
from handlers.budget import set_budget_start, save_budget, cancel_budget

# States for ConversationHandler
SEARCH_QUERY, BUDGET_INPUT = range(2)

def main():
    logger.info("Starting bot...")
    application = Application.builder().token(BOT_TOKEN).build()

    # Search Conversation Handler
    search_handler = ConversationHandler(
        entry_points=[CallbackQueryHandler(start_search, pattern="^search$")],
        states={
            SEARCH_QUERY: [MessageHandler(filters.TEXT & ~filters.COMMAND, process_query)]
        },
        fallbacks=[CommandHandler("cancel", cancel)],
        per_message=False
    )

    # Budget Conversation Handler
    budget_handler = ConversationHandler(
        entry_points=[CallbackQueryHandler(set_budget_start, pattern="^budget$")],
        states={
            BUDGET_INPUT: [MessageHandler(filters.TEXT & ~filters.COMMAND, save_budget)]
        },
        fallbacks=[CommandHandler("cancel", cancel_budget)],
        per_message=False
    )

    # Handlers
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(search_handler)
    application.add_handler(budget_handler)
    
    # Menu Button Handler (Simple echo for other buttons)
    async def menu_callback(update: Update, context):
        query = update.callback_query
        await query.answer()
        if query.data == "help":
            await query.edit_message_text("Я умею искать товары и фильтровать по цене. Нажмите /start для меню.")

    application.add_handler(CallbackQueryHandler(menu_callback, pattern="^(help)$"))

    # Start Bot
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
