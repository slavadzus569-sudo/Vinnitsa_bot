import os
import asyncio
import time
import threading
from aiogram import Bot, Dispatcher, types
from flask import Flask, jsonify, send_file
from flask_cors import CORS

BOT_TOKEN = "8727452572:AAFYWOq03s2P75OLVd05VVqWSTxxfJvboMU"

CITIES = {
    "вінниц": {"name": "Вінниця", "lat": 49.2331, "lon": 28.4682},
    "жмерин": {"name": "Жмеринка", "lat": 49.0370, "lon": 28.1120},
    "гайсин": {"name": "Гайсин", "lat": 48.8103, "lon": 29.3841},
    "могилів": {"name": "Могилів-Подільський", "lat": 48.4500, "lon": 27.7833},
    "козятин": {"name": "Козятин", "lat": 49.7167, "lon": 28.8333},
    "ладижин": {"name": "Ладижин", "lat": 48.6897, "lon": 29.2417},
    "хмільник": {"name": "Хмільник", "lat": 49.5569, "lon": 27.9572},
    "немир": {"name": "Немирів", "lat": 48.9722, "lon": 28.8431},
    "тульчин": {"name": "Тульчин", "lat": 48.6744, "lon": 28.8464},
    "бершад": {"name": "Бершадь", "lat": 48.3728, "lon": 29.5325},
    "калинів": {"name": "Калинівка", "lat": 49.4472, "lon": 28.5231},
    "бар": {"name": "Бар", "lat": 49.0778, "lon": 27.6828},
    "іллінц": {"name": "Іллінці", "lat": 49.1061, "lon": 29.2089},
    "погребищ": {"name": "Погребище", "lat": 49.4867, "lon": 29.2733},
    "крижоп": {"name": "Крижопіль", "lat": 48.3833, "lon": 28.8667},
    "липовец": {"name": "Липовець", "lat": 49.2167, "lon": 29.0500},
    "ямп": {"name": "Ямпіль", "lat": 48.2450, "lon": 28.2781},
    "шаргород": {"name": "Шаргород", "lat": 48.7553, "lon": 28.0789},
    "тростян": {"name": "Тростянець", "lat": 48.5131, "lon": 29.2256},
    "чечельн": {"name": "Чечельник", "lat": 48.2167, "lon": 29.3500},
    "тивр": {"name": "Тиврів", "lat": 49.0114, "lon": 28.5025},
    "літин": {"name": "Літин", "lat": 49.3256, "lon": 28.0811},
    "орат": {"name": "Оратів", "lat": 49.1886, "lon": 29.5289},
    "теплик": {"name": "Теплик", "lat": 48.6656, "lon": 29.7478},
    "піщан": {"name": "Піщанка", "lat": 48.2044, "lon": 28.8883},
    "мурован": {"name": "Муровані Курилівці", "lat": 48.7222, "lon": 27.5153},
    "томашп": {"name": "Томашпіль", "lat": 48.5450, "lon": 28.5150},
    "чернівц": {"name": "Чернівці (Вінн. обл.)", "lat": 48.5439, "lon": 28.1086}
}

active_targets = []
app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    return send_file('index.html')

@app.route('/targets', methods=['GET'])
def get_targets():
    now = time.time()
    global active_targets
    active_targets = [t for t in active_targets if now - t['timestamp'] < 900]
    return jsonify(active_targets)

def run_flask():
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.channel_post()
async def handle_channel_post(message: types.Message):
    if not message.text:
        return
    text = message.text.lower()
    target_type = None
    if any(word in text for word in ["шахед", "бпла", "дрон", "мопед"]):
        target_type = "shahed"
    elif any(word in text for word in ["ракет", "калібр", "кинджал", "балістик", "х-101"]):
        target_type = "rocket"
    if not target_type:
        return

    for key, data in CITIES.items():
        if key in text:
            active_targets.append({
                "type": target_type,
                "city": data["name"],
                "lat": data["lat"],
                "lon": data["lon"],
                "text": message.text,
                "timestamp": time.time()
            })

async def main():
    threading.Thread(target=run_flask, daemon=True).start()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
