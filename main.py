import telebot
import os

TOKEN = os.getenv("8542971726:AAERRxVLTL1w_0CjwilPJmSOEI9UkQNGhdQ")  # токен возьмём из переменной окружения

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет! Бот работает 👋")

bot.infinity_polling()