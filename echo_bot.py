import telebot
from environs import Env

env = Env()
env.read_env()
API_TOKEN =env.str("TG_BOT_TOKEN")

bot = telebot.TeleBot(API_TOKEN)


@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):

    bot.send_message(message.chat.id, "Здравствуйте!")

@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.send_message(message.chat.id, message.text)


bot.infinity_polling()