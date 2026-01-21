from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    print("Chat ID:", chat_id)
    await update.message.reply_text(f"Сіздің Chat ID: {chat_id}")

app = ApplicationBuilder().token("8341748213:AAE7d54BB96byY8WrS8ZHkj65JW7YtUV5DY").build()
app.add_handler(CommandHandler("start", start))
app.run_polling()
