import requests

telegram_bot_token = '8055489504:AAEO4L2b03w2XJL8EAp0BECsGic7GzejQsc'
telegram_channel_id = '-1002784358881'

def test_telegram_bot():
    url = f"https://api.telegram.org/bot{telegram_bot_token}/sendMessage"
    data = {
        "chat_id": telegram_channel_id,
        "text": "Test message from bot",
        "parse_mode": "HTML"
    }
    response = requests.post(url, data=data)
    print(response.text)

test_telegram_bot()
