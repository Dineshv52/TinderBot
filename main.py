import logging
import os

from dotenv import load_dotenv
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

from rate_limiter import RateLimiter

# Load environment variables
load_dotenv()

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# Rate limiter
rate_limiter = RateLimiter(max_requests=10, period_seconds=60)

# Dummy match data
MATCHES = [
    {"name": "Alice", "age": 25, "bio": "I love hiking and dogs."},
    {"name": "Bob", "age": 28, "bio": "Software engineer and foodie."},
    {"name": "Charlie", "age": 22, "bio": "Musician and artist."},
]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Sends a message with a sample match and three inline buttons."""
    keyboard = [
        [
            InlineKeyboardButton("❤️ Like", callback_data="like"),
            InlineKeyboardButton("❌ Skip", callback_data="skip"),
        ],
        [InlineKeyboardButton("🚫 Report", callback_data="report")],
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    # For now, just show the first match
    match = MATCHES[0]
    await update.message.reply_text(
        f"Name: {match['name']}\nAge: {match['age']}\nBio: {match['bio']}",
        reply_markup=reply_markup,
    )


async def button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Parses the CallbackQuery and updates the message text."""
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id
    if not rate_limiter.is_allowed(user_id):
        await query.edit_message_text(text="Rate limit exceeded. Please try again later.")
        return

    if query.data == "like":
        await query.edit_message_text(text="You liked this match!")
    elif query.data == "skip":
        await query.edit_message_text(text="You skipped this match.")
    elif query.data == "report":
        admin_chat_id = os.getenv("ADMIN_CHAT_ID")
        if admin_chat_id:
            await context.bot.send_message(
                chat_id=admin_chat_id, text=f"Report from user {user_id}"
            )
        await query.edit_message_text(text="This match has been reported.")


def main() -> None:
    """Run the bot."""
    # Create the Application and pass it your bot's token.
    application = (
        Application.builder().token(os.getenv("TELEGRAM_BOT_TOKEN")).build()
    )

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button))

    # Run the bot until the user presses Ctrl-C
    application.run_polling()


if __name__ == "__main__":
    main()
