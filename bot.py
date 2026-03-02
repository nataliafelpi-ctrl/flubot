import os
import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

TOKEN = os.getenv("TOKEN")

bot = telebot.TeleBot(TOKEN)

def menu_principal():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(
        KeyboardButton("📅 Próximos Jogos"),
        KeyboardButton("🇭🇺 Saudação")
    )
    return markup

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "🇭🇺 FluBot online!",
        reply_markup=menu_principal()
    )

@bot.message_handler(func=lambda m: m.text == "🇭🇺 Saudação")
def saudacao(message):
    bot.send_message(message.chat.id, "NENSE! 🇭🇺🔥")

print("Bot rodando...")
bot.infinity_polling()