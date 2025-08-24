import telebot
from environs import Env
from google.cloud import dialogflow
from environs import Env


env = Env()
env.read_env()
session_id ="12345"
project_id =env.str("PROJECT_ID")
env = Env()
env.read_env()
API_TOKEN =env.str("TG_BOT_TOKEN")

bot = telebot.TeleBot(API_TOKEN)


@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):

    bot.send_message(message.chat.id, "Здравствуйте!")

@bot.message_handler(func=lambda message: True)
def detect_intent_texts(message, language_code="ru"):
    """Returns the result of detect intent with texts as inputs.

    Using the same `session_id` between requests allows continuation
    of the conversation."""


    session_client = dialogflow.SessionsClient()

    session = session_client.session_path(project_id, session_id)

    text_input = dialogflow.TextInput(text=message.text, language_code=language_code)

    query_input = dialogflow.QueryInput(text=text_input)
    response = session_client.detect_intent(
        request={"session": session, "query_input": query_input}
    )
    bot.send_message(message.chat.id,format(response.query_result.fulfillment_text))


bot.infinity_polling()