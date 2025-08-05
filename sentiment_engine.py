
import requests
import time
import logging

TELEGRAM_BOT_TOKEN = '7627268522:AAELM458iULJDUQ8suPlqUy8bTQOgoOL4P0'
CHAT_ID = '7519268312'
API_URL = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"

def fetch_mock_data():
    # Simulated market data (replace with real API calls)
    return {
        'DXY': 103.22,
        'VIX': 17.85,
        'US10Y': 4.21,
        'GOLD': 3382.10,
        'bias': 'BULLISH GOLD'
    }

def generate_message(data):
    return f"""🧠 GOLD SENTIMENT UPDATE
📉 DXY: {data['DXY']}
📈 VIX: {data['VIX']}
📉 US10Y: {data['US10Y']}%
📈 XAUUSD: ${data['GOLD']}
✅ Bias: {data['bias']}
🎯 Watch Zone: 3380 → 3395"""

def send_telegram_message(text):
    requests.post(API_URL, data={'chat_id': CHAT_ID, 'text': text})

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    while True:
        try:
            data = fetch_mock_data()
            message = generate_message(data)
            send_telegram_message(message)
            time.sleep(600)  # send every 10 minutes
        except Exception as e:
            logging.error(f"Error: {e}")
            time.sleep(60)
