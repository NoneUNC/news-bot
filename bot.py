import os
import feedparser
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

BOT_TOKEN = os.getenv("8307513638:AAEuuJ48YYLZgV6ZnUObI5-slvJCNxVF42M")

def get_news(query):
    url = f"https://news.google.com/rss/search?q={query}&hl=fa&gl=IR&ceid=IR:fa"
    feed = feedparser.parse(url)
    return feed.entries[:5]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام 👋\nموضوع خبر رو بفرست")

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.message.text
    news = get_news(query)

    if not news:
        await update.message.reply_text("خبری پیدا نشد ❌")
        return

    for n in news:
        await update.message.reply_text("📰 " + n.title)
        await update.message.reply_text("🔗 " + n.link)
        await update.message.reply_text("────────────")

app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))

print("Bot is running...")
app.run_polling()