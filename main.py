from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

# وظيفة لحذف الرسالة
async def delete_msg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message and update.message.reply_to_message:
        await update.message.reply_to_message.delete()
        await update.message.delete()

# وظيفة لطرد العضو
async def kick_user(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message and update.message.reply_to_message:
        user_id = update.message.reply_to_message.from_user.id
        chat_id = update.message.chat.id
        await context.bot.ban_chat_member(chat_id=chat_id, user_id=user_id)
        await context.bot.unban_chat_member(chat_id=chat_id, user_id=user_id)
        await update.message.reply_text("تم طرد العضو.")

# وظيفة بسيطة للإحصائيات
async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("البوت يعمل بكفاءة وجاهز للأوامر.")

if __name__ == '__main__':
    app = ApplicationBuilder().token("8908568234:AAFcCX_ACZLT6AbM6lZvci03SulPjhA5h2s").build()
    
    app.add_handler(CommandHandler("del", delete_msg))
    app.add_handler(CommandHandler("kick", kick_user))
    app.add_handler(CommandHandler("stats", stats))
    
    app.run_polling()
