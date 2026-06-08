import telebot
from telebot import types
from python_aternos import Client

# Твой токен от BotFather
TG_TOKEN = '8840116625:AAFsmNnYa72rugr6d-e0ibq1FDNIKJbGrpc'

# ⚠️ ВПИШИ СВОИ ДАННЫЕ ОТ АТЕРНОСА В КАВЫЧКАХ:
ATERNOS_USER = 'Aaarrry'
ATERNOS_PASS = 'An2225'

bot = telebot.TeleBot(TG_TOKEN)

def main_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_start = types.KeyboardButton("🚀 Запустить сервер")
    btn_status = types.KeyboardButton("📊 Статус сервера")
    markup.add(btn_start, btn_status)
    return markup

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id, "Привет! Я твой бот.\nНажми кнопку ниже, чтобы запустить сервер.", reply_markup=main_keyboard())

@bot.message_handler(func=lambda message: message.text == "🚀 Запустить сервер")
def start_server(message):
    bot.send_message(message.chat.id, "⏳ Подключаюсь к Aternos...")
    try:
        aternos = Client.from_credentials(ATERNOS_USER, ATERNOS_PASS)
        server = aternos.list_servers()[0]
        
        if server.status == 'online':
            bot.send_message(message.chat.id, "🟢 Сервер уже работает!")
        elif server.status in ['loading', 'preparing']:
            bot.send_message(message.chat.id, "🟡 Сервер уже запускается...")
        else:
            server.start()
            bot.send_message(message.chat.id, "✅ Сигнал отправлен! Сервер с Create запускается.")
    except Exception as e:
        bot.send_message(message.chat.id, f"❌ Ошибка: {str(e)}")

@bot.message_handler(func=lambda message: message.text == "📊 Статус сервера")
def check_status(message):
    try:
        aternos = Client.from_credentials(ATERNOS_USER, ATERNOS_PASS)
        server = aternos.list_servers()[0]
        bot.send_message(message.chat.id, f"Статус: {server.status}\nИгроков: {server.players_count}/{server.slots}")
    except Exception as e:
        bot.send_message(message.chat.id, "❌ Не удалось получить статус.")

bot.polling(none_stop=True)
