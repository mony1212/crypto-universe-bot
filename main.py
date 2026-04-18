import time
import random
import json
import urllib.request
from datetime import datetime

BOT_TOKEN = "8444617457:AAHTm7j3Rcd6zDGETHTi_s35bdhvKFGi6HM"
CHANNEL_ID = "-1003906123374"

POSTS = [
    "💡 *Crypto Fact:* Bitcoin sirf 21 million tak hi ban sakta hai!\n\n👉 @cryptouniverselive",
    "📊 *Trading Tip:* Kabhi bhi poori savings crypto mein mat lagao!\n\n👉 @cryptouniverselive",
    "🌍 *Market Watch:* Crypto market 24/7 open rehta hai!\n\n👉 @cryptouniverselive",
    "🚀 *Crypto Mindset:* Patience sabse bada weapon hai crypto mein!\n\n👉 @cryptouniverselive",
    "📚 *Education:* Blockchain ek baar record ho jaaye to change nahi hota!\n\n👉 @cryptouniverselive",
]

def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = json.dumps({"chat_id": CHANNEL_ID, "text": text, "parse_mode": "Markdown"}).encode()
    try:
        req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=10) as r:
            return json.loads(r.read().decode()).get("ok", False)
    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    print("Bot Started!")
    send_message("🌌 *CRYPTO UNIVERSE LIVE!* 🌌\n\nNamaste! Free crypto knowledge hub!\n\n👉 @cryptouniverselive")
    i = 0
    while True:
        time.sleep(10800)
        send_message(POSTS[i % len(POSTS)])
        print(f"Posted: {datetime.now()}")
        i += 1

if __name__ == "__main__":
    main()
