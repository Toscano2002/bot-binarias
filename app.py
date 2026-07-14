
from flask import Flask, request
import requests
import os

app = Flask(__name__)

TOKEN = os.environ.get("TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

def enviar_telegram(mensaje):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": mensaje
    })

@app.route("/")
def home():
    return "Bot funcionando"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    mensaje = (
        f"🟡 {data['activo']}\n"
        f"📈 Señal: {data['senal']}\n"
        f"⏱ Expiración: {data['tiempo']}"
    )

    enviar_telegram(mensaje)
    return {"status": "ok"}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)