import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

FRIENDS = {
    "sharkawy": "محمد منتصر الشرقاوي",
    "friend2": "الصديق 2",
    "friend3": "الصديق 3",
    "friend4": "الصديق 4",
    "friend5": "الصديق 5",
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton(name, callback_data=key)] for key, name in FRIENDS.items()]
    await update.message.reply_text(
        "اهلا بيك في بوت الحصري 🔥\nاختار واحد من الشباب:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    name = FRIENDS.get(query.data, "صديق")
    await query.message.reply_text(f"انت اخترت: {name} ❤️")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    print("Bot is running...")
    app.run_polling()
