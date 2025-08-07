from telegram.ext import ApplicationBuilder, CommandHandler
from telegram import Update
import os

async def start(update: Update, context):
    await update.message.reply_text("سلام! من ربات تستی هستم.")

async def help_command(update: Update, context):
    await update.message.reply_text("دستور کمکی فعال شد.")

TOKEN = os.environ["BOT_TOKEN"]

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))

app.run_polling()
