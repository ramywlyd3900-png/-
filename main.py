from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

async def delete_msg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message and update.message.reply_to_message:
        await update.message.reply_to_message.delete()
        await update.message.delete()

async def kick_user(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message and update.message.reply_to_message:
        user_id = update.message.reply_to_message.from_user.id
        chat_id = update.message.chat.id
        await context.bot.ban_chat_member(chat_id=chat_id, user_id=user_id)
        await context.bot.unban_chat_member(chat_id=chat_id, user_id=user_id)
        await update.message.reply_text("تم طرد العضو.")

if __name__ == '__main__':
    app = ApplicationBuilder().token("8908568234:AAFcCX_ACZLT6AbM6lZvci03SulPjhA5h2s").build()—
