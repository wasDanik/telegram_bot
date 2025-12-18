from datetime import time
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    ContextTypes,
    MessageHandler,
    filters,
)

BOT_TOKEN = "8295298900:AAFYji4dklQib1u8obpPtulHxLsV7i-DeSY"
CHAT_ID = -1002044709726

DAILY_MESSAGE = "Доброе утро, Петушары!"
SEND_HOUR = 10
SEND_MINUTE = 15

KEYWORDS_RESPONSES = {
    "дота": "Какая тебе Дота, иди работай уебан!",
    "дока": "Нюхай сраку, чертила",
    "в зале": "Ну хоть этот не сдохнет пидором"
}

# ===== ответы на ключевые слова =====
async def keyword_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    text = update.message.text.lower()
    for key, response in KEYWORDS_RESPONSES.items():
        if key in text:
            await update.message.reply_text(response)
            break


# ===== ежедневное сообщение =====
async def daily_job(context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(
        chat_id=CHAT_ID,
        text=DAILY_MESSAGE
    )


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, keyword_reply)
    )

    app.job_queue.run_daily(
        daily_job,
        time=time(hour=SEND_HOUR, minute=SEND_MINUTE),
    )

    print("Бот запущен")
    app.run_polling()


if __name__ == "__main__":
    main()
