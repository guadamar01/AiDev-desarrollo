import telebot

bot = telebot.TeleBot("8076502602:AAGre8rxf4zE56Wk1oCMfALcRCSL_Pk2eVs")

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_chat_action(message.chat.id, "typing")
    bot.send_message(message.chat.id, "Hola, bienvenido al bot de Maia")
    bot.send_chat_action(message.chat.id, "upload_photo") 
    bot.send_photo(message.chat.id, "https://www.google.com/images/branding/googlelogo/1x/googlelogo_color_272x92dp.png")



print("Bot iniciado")
bot.infinity_polling()


