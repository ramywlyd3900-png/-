from telegram.ext import Application, CommandHandler

async def start(update, context):
    await update.message.reply_text('بوتك شغال!')

if __name__ == '__main__':
    app = Application.builder().token("8908568234:AAFcCX_ACZLT6AbM6lZvci03SulPjhA5h2s").build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

