from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import csv
import os

QUESTIONS = [
    "What is your vip status?",
    "How much is your total losses in your account?",
    "What is your email address/telegram id/discord where we can contact you,if telegram/discord please mention your username for communication?",
    "Which country are you from?"
]

user_states = {}
CSV_FILE = "responses.csv"


def init_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["user_id", "vip", "loss", "username", "country"])


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    user_states[user_id] = {"step": 0, "answers": []}

    await update.message.reply_text("Welcome to Selling your Cloudbet account we would like to buy your cloudbet account! Please answer the following questions:")
    await update.message.reply_text(QUESTIONS[0])


async def handle_response(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text

    if user_id not in user_states:
        await update.message.reply_text("Please type /start to begin.")
        return

    state = user_states[user_id]
    step = state["step"]

    state["answers"].append(text)
    state["step"] += 1

    if state["step"] < len(QUESTIONS):
        await update.message.reply_text(QUESTIONS[state["step"]])
    else:
        with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([user_id] + state["answers"])

        await update.message.reply_text("Thank you! Your responses have been saved.We will reach you soon keep checking your messages :)")

        del user_states[user_id]


def main():
    init_csv()

    app = ApplicationBuilder().token("8190060833:AAEuqXtcyzDytFnXmSAs-rdhQ2ExXb4teO8").build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_response))

    print("Bot is running... Press CTRL + C to stop")
    app.run_polling()


if __name__ == "__main__":
    main()
