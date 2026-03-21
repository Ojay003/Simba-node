import os
import requests
from dotenv import load_dotenv
from numba.core.cgutils import false_bit

#load the variables from .env file
load_dotenv()

def send_telegram_alert(message):
    bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
    chat_id = os.getenv('telegram_chat_id')

    if not bot_token or not chat_id:
        print("Error: Telegram credential missing")
        return False

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "Markdown"
    }

    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        print(f"Failed to send Telegram alert: {e}")
        return False

