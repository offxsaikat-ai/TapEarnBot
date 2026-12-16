
import os

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo
)

from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

TOKEN = os.environ["BOT_TOKEN"]
WEBAPP_URL = os.environ["WEBAPP_URL"]


async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    keyboard = [[
        InlineKeyboardButton(
            "🚀 PLAY & EARN",
            web_app=WebAppInfo(url=WEBAPP_URL)
        )
    ]]

    await update.message.reply_text(
        "🎮 Welcome to Tap Earn!\n\n"
        "🪙 Tap and collect coins.\n"
        "👥 Invite friends and earn rewards.\n"
        "🎁 Claim daily rewards.\n\n"
        "Click below to start!",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def help_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    await update.message.reply_text(
        "Welcome to Tap Earn!\n"
        "Use /start to open the Mini App."
    )


def main():

    application = (
        Application.builder()
        .token(TOKEN)
        .build()
    )

    application.add_handler(
        CommandHandler("start", start)
    )

    application.add_handler(
        CommandHandler("help", help_command)
    )

    print("Tap Earn Bot Started!")

    application.run_polling()


if __name__ == "__main__":
    main()
  
