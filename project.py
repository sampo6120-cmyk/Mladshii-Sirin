import telebot
from bot_logic import gen_pass, flip_coin

bot = telebot.TeleBot("8343423279:AAEbKEoJMdwj7b6I2bq96AwFgkHgzGqmnIo")


@bot.message_handler(commands=['start', 'hello'])
def send_welcome(message):
    username = message.from_user.username
    bot.reply_to(message, f'Привет, {username}! Я бот {bot.get_me().first_name} - бот Сирина. Напиши что-нибудь :3')

@bot.message_handler(commands=['heh'])
def send_heh(message):
    count_heh = int(message.text.split()[1]) if len(message.text.split()) > 1 else 5
    bot.reply_to(message, "he" * count_heh)

@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")

@bot.message_handler(commands=['password'])
def new_password(message):
    bot.reply_to(message, 'Длина пароля: ')
    bot.register_next_step_handler(message, send_password)
def send_password(message):
    len_password = int(message.text)
    bot.reply_to(message, f'Ваш пароль: {gen_pass(len_password)}')

@bot.message_handler(commands=['coin'])
def flip_coin1(message):
    bot.reply_to(message, f'Результат: {flip_coin()}')


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)


bot.polling()