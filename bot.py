from flask import Flask, request
import requests

app = Flask(__name__)

PAGE_ACCESS_TOKEN = "EAATzVVsN6NYBQLCFwvRVqOlifU5evbZCGLQpLnwp6RY5M9C1RcOh5wRGfCNl1sc6tXABxGJBOXZC74GSSr5bCh1MR7UEzkqebTxdNhRaIbnPR4SLeBNnwc1fxWu4yOie7xukBRTSZC0uPuaNKWGW2pnfqFlyyMOVnWWrdUL6wiozOGycFr0uI3vzVplAX5LAP6d8O1bxqsmqFCUFhZC6FhhNkgZDZD"
VERIFY_TOKEN = "666626887"

# Верифікація Webhook
@app.route("/webhook", methods=["GET"])
def verify():
    token_sent = request.args.get("hub.verify_token")
    if token_sent == VERIFY_TOKEN:
        return request.args.get("hub.challenge")
    return "Invalid verification token"

# Обробка повідомлень
@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()
    if "entry" in data:
        for entry in data["entry"]:
            messaging = entry.get("messaging")
            if messaging:
                for message_event in messaging:
                    sender_id = message_event["sender"]["id"]
                    if "message" in message_event:
                        send_message(sender_id, "Hi")
    return "ok", 200

def send_message(recipient_id, text):
    url = f"https://graph.facebook.com/v17.0/me/messages?access_token={PAGE_ACCESS_TOKEN}"
    payload = {
        "recipient": {"id": recipient_id},
        "message": {"text": text}
    }
    requests.post(url, json=payload)

if __name__ == "__main__":
    app.run(port=5000, debug=True)
