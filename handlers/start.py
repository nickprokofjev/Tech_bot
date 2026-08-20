from telegram import Update
from telegram.ext import ContextTypes
from keyboards.main_kb import get_main_keyboard

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Привет! Я TechBot. Чем могу помочь?",
        reply_markup=get_main_keyboard()
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Я умею искать товары по названию и фильтровать их по цене.\n"
        "Используйте кнопки меню для начала работы."
    )
