import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from config import BOT_TOKEN
from enhancer import enhance_image


async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):

    photo = update.message.photo[-1]

    file = await photo.get_file()

    input_path = "input.jpg"
    output_path = "output.png"

    await file.download_to_drive(input_path)

    await update.message.reply_text("🔍 Enhancing image...")

    enhance_image(input_path, output_path)

    await update.message.reply_photo(photo=open(output_path, "rb"),
                                     caption="✨ AI Enhanced Image")


def main():

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))

    print("Bot running...")

    app.run_polling()


if __name__ == "__main__":
    main()