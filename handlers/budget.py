from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler

async def set_budget_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Введите максимальный бюджет (в рублях):")
    return "WAITING_FOR_BUDGET"

async def save_budget(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        budget = float(update.message.text)
        context.user_data["budget"] = budget
        await update.message.reply_text(f"✅ Бюджет установлен: {budget} ₽")
        return ConversationHandler.END
    except ValueError:
        await update.message.reply_text("❌ Пожалуйста, введите число.")
        return "WAITING_FOR_BUDGET"

async def cancel_budget(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Установка бюджета отменена.")
    return ConversationHandler.END
